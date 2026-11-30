defmodule Oli.QuestionBank.CourseSync do
  @moduledoc """
  Folds a student's *graded Torus work* into their Question Bank profile, so the
  learning profile reflects lessons and checkpoints as well as Question Bank
  practice.

  `sync_student/2` reads

    * evaluated `ActivityAttempt`s on Question Bank activities (revisions whose
      `legacy.id` is a key of `Oli.QuestionBank.Question.question_map/0`) in the
      section, and
    * graded unit checkpoint pages (a graded section page whose title mentions
      "checkpoint" and "Unit N") with a recorded score,

  and folds anything not yet seen into the `Oli.QuestionBank.Profile`: concept
  mastery, the learning profile, `source_counts["course_graded"]` and the unit's
  checkpoint score. Each attempt is recorded in `ingested_attempt_ids`
  (`"aa:<id>"` for activity attempts, `"ra:<id>:<pct>"` for checkpoints), so running
  it twice, or from several places, never double counts.

  Reading is lock-free; the profile row is only locked and written when something
  new turned up.
  """

  import Ecto.Query, warn: false

  alias Oli.Delivery.Attempts.Core.{ActivityAttempt, ResourceAccess, ResourceAttempt}
  alias Oli.Delivery.Sections.SectionResource
  alias Oli.QuestionBank
  alias Oli.QuestionBank.{LearningProfile, Profile, Question}
  alias Oli.Repo
  alias Oli.Resources.Revision

  require Logger

  @doc """
  Fold unseen graded work into the profile. Returns `{:ok, ingested}` where
  `ingested` is how many new items were added (`0` when nothing was new).
  """
  @spec sync_student(integer, integer) :: {:ok, non_neg_integer}
  def sync_student(user_id, section_id) do
    map = Question.question_map()
    seen = user_id |> QuestionBank.get_profile(section_id) |> Profile.learning() |> seen_set()

    attempts = fresh_attempts(user_id, section_id, map, seen)
    checkpoints = fresh_checkpoints(user_id, section_id, seen)

    case attempts ++ checkpoints do
      [] ->
        {:ok, 0}

      _ ->
        ingested = apply_items(user_id, section_id, map, attempts, checkpoints)
        {:ok, ingested}
    end
  end

  @doc "Like `sync_student/2` but never raises; used from places that must not fail (page open, grading)."
  @spec safe_sync(integer | nil, integer | nil) :: {:ok, non_neg_integer} | :error
  def safe_sync(user_id, section_id) when is_integer(user_id) and is_integer(section_id) do
    sync_student(user_id, section_id)
  rescue
    error ->
      Logger.warning(
        "Question Bank course sync skipped: #{error |> Exception.message() |> String.slice(0, 200)}"
      )

      :error
  catch
    :exit, reason ->
      Logger.warning("Question Bank course sync skipped: #{inspect(reason)}")
      :error
  end

  def safe_sync(_user_id, _section_id), do: :error

  @doc """
  Sync in a separate process a moment later (after a grade is saved). Never blocks or
  fails the caller. Returns `:ok` at once.
  """
  @spec sync_later(integer | nil, integer | nil, non_neg_integer) :: :ok
  def sync_later(user_id, section_id, delay_ms \\ 1_000) do
    case QuestionBank.enabled?() do
      true ->
        Task.Supervisor.start_child(Oli.TaskSupervisor, fn ->
          Process.sleep(delay_ms)
          safe_sync(user_id, section_id)
        end)

        :ok

      false ->
        :ok
    end
  end

  # --- reading --------------------------------------------------------------

  defp seen_set(lp), do: MapSet.new(lp.ingested_attempt_ids)

  defp fresh_attempts(user_id, section_id, map, seen) do
    keys = Map.keys(map["questions"] || %{})

    from(aa in ActivityAttempt,
      join: ra in ResourceAttempt,
      on: ra.id == aa.resource_attempt_id,
      join: acc in ResourceAccess,
      on: acc.id == ra.resource_access_id,
      join: rev in Revision,
      on: rev.id == aa.revision_id,
      where:
        acc.user_id == ^user_id and acc.section_id == ^section_id and
          aa.lifecycle_state == :evaluated and not is_nil(aa.score) and aa.out_of > 0.0 and
          fragment("?->>'id'", rev.legacy) in ^keys,
      order_by: [asc: aa.date_evaluated, asc: aa.id],
      select: %{
        id: aa.id,
        key: fragment("?->>'id'", rev.legacy),
        score: aa.score,
        out_of: aa.out_of,
        at: aa.date_evaluated,
        attempt_number: aa.attempt_number
      }
    )
    |> Repo.all()
    |> Enum.reject(&MapSet.member?(seen, attempt_key(&1)))
  end

  defp fresh_checkpoints(user_id, section_id, seen) do
    from(acc in ResourceAccess,
      join: sr in SectionResource,
      on: sr.section_id == acc.section_id and sr.resource_id == acc.resource_id,
      where:
        acc.user_id == ^user_id and acc.section_id == ^section_id and sr.graded == true and
          not is_nil(acc.score) and acc.out_of > 0.0 and ilike(sr.title, "%checkpoint%"),
      select: %{id: acc.id, title: sr.title, score: acc.score, out_of: acc.out_of}
    )
    |> Repo.all()
    |> Enum.flat_map(fn row ->
      case unit_of(row.title) do
        nil -> []
        unit -> [Map.put(row, :unit, unit)]
      end
    end)
    |> Enum.reject(&MapSet.member?(seen, checkpoint_key(&1)))
  end

  defp unit_of(title) do
    case Regex.run(~r/unit\s*(\d+)/i, title || "") do
      [_, n] -> n
      _ -> nil
    end
  end

  defp attempt_key(%{id: id}), do: "aa:#{id}"
  defp checkpoint_key(%{id: id, score: s, out_of: o}), do: "ra:#{id}:#{round(s / o * 100)}"

  # --- writing --------------------------------------------------------------

  defp apply_items(user_id, section_id, map, attempts, checkpoints) do
    before = user_id |> QuestionBank.get_profile(section_id) |> Profile.learning() |> seen_set()

    profile =
      QuestionBank.update_profile(user_id, section_id, fn profile ->
        seen = profile |> Profile.learning() |> seen_set()

        profile =
          attempts
          |> Enum.reject(&MapSet.member?(seen, attempt_key(&1)))
          |> Enum.reduce(profile, &fold_attempt(&2, &1, map))

        checkpoints
        |> Enum.reject(&MapSet.member?(seen, checkpoint_key(&1)))
        |> Enum.reduce(profile, &fold_checkpoint(&2, &1))
      end)

    profile |> Profile.learning() |> seen_set() |> MapSet.difference(before) |> MapSet.size()
  end

  defp fold_attempt(profile, attempt, map) do
    meta = get_in(map, ["questions", attempt.key]) || %{}
    now = attempt.at || DateTime.utc_now() |> DateTime.truncate(:second)

    event = %{
      concept: meta["concept"] || attempt.key,
      correct: attempt.score >= attempt.out_of,
      kind: meta["kind"],
      learning_types: learning_types(meta),
      attempts: 1,
      hints_used: 0
    }

    profile
    |> Profile.record_external(event, now)
    |> mark(attempt_key(attempt))
  end

  defp learning_types(%{"learning_types" => types}) when is_list(types), do: types
  defp learning_types(_), do: nil

  defp fold_checkpoint(profile, checkpoint) do
    ratio = checkpoint.score / checkpoint.out_of

    profile
    |> Profile.finish_unit(checkpoint.unit, ratio)
    |> mark(checkpoint_key(checkpoint))
  end

  defp mark(profile, key) do
    lp =
      profile
      |> Profile.learning()
      |> LearningProfile.mark_ingested([key])

    %{profile | learning_profile: lp}
  end
end
