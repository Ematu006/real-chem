defmodule Oli.QuestionBank do
  @moduledoc """
  The adaptive Question Bank.

  Each unit has three phases for a student:

    1. **Diagnostic** - 10 questions covering every concept in the unit.
    2. **Practice** - repeated sets of 10 (`:n` to change), chosen from the student's
       profile: weak concepts first, with a share of re-checks on concepts that are
       due. The set size is fixed, but after every answer the *remaining* questions
       are re-picked (`Oli.QuestionBank.Selector.rebalance_plan/4`): a concept just
       missed gets more of the open slots, a mastered one drops to a retention check,
       and questions matching the student's learning types are preferred.
    3. **Re-check** - 10 questions covering every concept again. The score
       change from the diagnostic is the unit's *gain*, which tunes the
       strategy used for the next unit (see `Oli.QuestionBank.Strategy`).

  The student's `Oli.QuestionBank.Profile` is stored per user and section and
  carries across every unit, so each unit starts from what the last one
  learned. Answers are scored here (they are ungraded practice and do not go
  through Torus attempts) and appended to `question_bank_responses`.

  The algorithm lives in the pure modules `Mastery`, `Style`, `Strategy`,
  `Selector` and `Profile`; this module is the thin database layer around
  them. See `docs/question-bank-algorithm.md`.
  """

  import Ecto.Query, warn: false

  alias Oli.Delivery.Sections.Section
  alias Oli.Publishing.DeliveryResolver

  alias Oli.QuestionBank.{
    Advisor,
    Classifier,
    LearningProfile,
    Profile,
    ProfileRecord,
    Question,
    Response,
    Selector,
    Sessions
  }

  alias Oli.QuestionBank.Advisor.Heuristic

  alias Oli.Repo
  alias Oli.Resources.ResourceType

  @diagnostic_size 10
  @practice_set_size 10
  @recheck_size 10
  @recent_limit 30
  @refine_every 5

  @doc "Whether the Question Bank is switched on (`QUESTION_BANK_ENABLED=true`)."
  @spec enabled?() :: boolean
  def enabled?, do: Application.get_env(:oli, __MODULE__, [])[:enabled] == true

  @doc """
  Every Question Bank question present in the section, grouped by unit
  (`%{"1" => [%Question{}], ...}`).
  """
  @spec questions_by_unit(Section.t()) :: %{String.t() => [Question.t()]}
  def questions_by_unit(%Section{slug: slug}) do
    map = Question.question_map()

    slug
    |> DeliveryResolver.revisions_of_type(ResourceType.id_for_activity())
    |> Enum.map(&Question.from_revision(&1, map))
    |> Enum.reject(&is_nil/1)
    |> Enum.uniq_by(& &1.id)
    |> Question.merge_with_variants()
    |> Enum.group_by(& &1.unit)
  end

  @doc """
  The student's profile and the saved session for `unit` (`%{}` when that unit
  has none; with `nil`, the unit worked on most recently). Creates an empty
  profile on first use. Each unit keeps its own session, see
  `Oli.QuestionBank.Sessions`.
  """
  @spec get_state(integer, integer, String.t() | nil) :: {Profile.t(), map}
  def get_state(user_id, section_id, unit \\ nil) do
    record = fetch_or_create(user_id, section_id)
    {Profile.from_map(record.data), Sessions.get(record.session, unit)}
  end

  @doc """
  Read-only twin of `get_state/3`: the student's profile and the saved session for
  `unit` without ever inserting a row. Returns `{Profile.new(), %{}}` when the student
  has no record yet or `user_id` is `nil` (instructor preview), so it is safe to call
  on every page load.
  """
  @spec peek_state(integer | nil, integer, String.t() | nil) :: {Profile.t(), map}
  def peek_state(user_id, section_id, unit \\ nil)

  def peek_state(nil, _section_id, _unit), do: {Profile.new(), %{}}

  def peek_state(user_id, section_id, unit) do
    case Repo.get_by(ProfileRecord, user_id: user_id, section_id: section_id) do
      nil -> {Profile.new(), %{}}
      record -> {Profile.from_map(record.data), Sessions.get(record.session, unit)}
    end
  end

  @doc """
  Start (or resume) a unit. Chooses the unit's strategy knobs on first start,
  then opens the diagnostic if it has not been taken, otherwise the next
  practice set. Returns `{profile, session}`.
  """
  @spec start_unit(integer, integer, String.t(), [Question.t()], keyword) :: {Profile.t(), map}
  def start_unit(user_id, section_id, unit, questions, opts \\ []) do
    update_state(user_id, section_id, unit, fn profile, session ->
      profile = Profile.begin_unit(profile, unit, opts)

      cond do
        in_progress?(session) ->
          {profile, session}

        diagnostic_done?(profile, unit) ->
          {profile, new_set(profile, unit, questions, session, opts)}

        true ->
          {profile,
           new_session(unit, "diagnostic", diagnostic_queue(profile, questions, opts), session)}
      end
    end)
  end

  @doc """
  Move past a finished set: the next practice set, or after a re-check a new
  practice set in the same unit. No-op while a set is still in progress.
  """
  @spec next_set(integer, integer, String.t(), [Question.t()], keyword) :: {Profile.t(), map}
  def next_set(user_id, section_id, unit, questions, opts \\ []) do
    update_state(user_id, section_id, unit, fn profile, session ->
      if in_progress?(session) or not diagnostic_done?(profile, unit) do
        {profile, session}
      else
        {profile, new_set(profile, unit, questions, session, opts)}
      end
    end)
  end

  @doc "Begin the unit re-check (all concepts again). Needs the diagnostic done."
  @spec start_recheck(integer, integer, String.t(), [Question.t()], keyword) :: {Profile.t(), map}
  def start_recheck(user_id, section_id, unit, questions, opts \\ []) do
    update_state(user_id, section_id, unit, fn profile, session ->
      if diagnostic_done?(profile, unit) and not in_progress?(session) do
        queue =
          questions
          |> Enum.map(&candidate/1)
          |> Selector.diagnostic(
            [n: @recheck_size, concepts: profile.concepts] ++ Keyword.take(opts, [:rand])
          )
          |> Enum.map(& &1.id)

        {profile, new_session(unit, "recheck", queue, session)}
      else
        {profile, session}
      end
    end)
  end

  @doc """
  Score one answer for the question currently at the front of the session and
  fold it into the profile.

  Options: `:seconds` (time taken), `:now`, `:questions` (the unit's questions, needed
  for live rebalancing of the rest of a practice set) and `:rebalance_live` (default on
  for practice sets, off for the diagnostic and re-check; `true` also re-picks the rest of
  a diagnostic, `false` turns it off). Returns
  `{:ok, %{correct, question, profile, session, note}}`, or `{:error, reason}`
  when the question is not the current one.
  """
  @spec answer(integer, integer, String.t(), Question.t(), String.t(), keyword) ::
          {:ok, map} | {:error, atom}
  def answer(user_id, section_id, unit, %Question{} = question, choice, opts \\ []) do
    now = Keyword.get(opts, :now, DateTime.utc_now() |> DateTime.truncate(:second))
    seconds = Keyword.get(opts, :seconds)
    correct = Question.correct?(question, choice)

    result =
      transact(user_id, section_id, fn record ->
        profile = Profile.from_map(record.data)
        session = Sessions.get(record.session, unit)

        if current_key(session) == question.id do
          event = %{
            concept: question.concept,
            correct: correct,
            kind: question.kind,
            learning_types: LearningProfile.question_types(question),
            attempts: 1,
            hints_used: 0,
            seconds: seconds,
            read_first: nil
          }

          profile = Profile.record_response(profile, event, now)
          session = advance(session, question, correct)
          session = rebalance(session, profile, question, correct, opts)
          profile = finish_phase(profile, session, unit)

          insert_response!(
            user_id,
            section_id,
            unit,
            session["phase"],
            question,
            choice,
            correct,
            seconds
          )

          save!(record, profile, Sessions.put(record.session, unit, session))
          {:ok, profile, session}
        else
          {:error, :not_current_question}
        end
      end)

    case result do
      {:ok, {:ok, profile, session}} ->
        refine_async(user_id, section_id)
        note = Advisor.explain(profile, question, %{correct: correct, chosen: choice})

        {:ok,
         %{correct: correct, question: question, profile: profile, session: session, note: note}}

      {:ok, {:error, reason}} ->
        {:error, reason}

      {:error, _} ->
        {:error, :transaction_failed}
    end
  end

  @doc """
  Feed in an outside score for a unit (for example the graded Unit Checkpoint
  from Torus). Closes the loop the same way a finished re-check does. A unit
  whose gain is already recorded is left alone.
  """
  @spec finish_unit(integer, integer, String.t(), number) :: {Profile.t(), map}
  def finish_unit(user_id, section_id, unit, score) do
    update_state(user_id, section_id, unit, fn profile, session ->
      {Profile.finish_unit(profile, unit, score), session}
    end)
  end

  @doc """
  The student's profile without creating a row (a new profile when there is none).
  """
  @spec get_profile(integer, integer) :: Profile.t()
  def get_profile(user_id, section_id) do
    case Repo.get_by(ProfileRecord, user_id: user_id, section_id: section_id) do
      nil -> Profile.new()
      record -> Profile.from_map(record.data)
    end
  end

  @doc """
  Change the student's profile under the row lock and save it, leaving every
  session alone. `fun` receives and returns a `Profile`. Returns the saved profile.
  """
  @spec update_profile(integer, integer, (Profile.t() -> Profile.t())) :: Profile.t()
  def update_profile(user_id, section_id, fun) when is_function(fun, 1) do
    {:ok, profile} =
      transact(user_id, section_id, fn record ->
        profile = record.data |> Profile.from_map() |> fun.()
        save!(record, profile, record.session)
        profile
      end)

    profile
  end

  @doc """
  Use the student's own learning types instead of the AI's: one `primary` and up to
  two `secondary` ids from `Oli.QuestionBank.LearningProfile.type_ids/0`. Evidence
  keeps being collected in the background. Returns `{:ok, profile}` or
  `{:error, :invalid_type}`.
  """
  @spec set_learning_type_override(integer, integer, String.t(), [String.t()]) ::
          {:ok, Profile.t()} | {:error, :invalid_type}
  def set_learning_type_override(user_id, section_id, primary, secondary \\ []) do
    secondary = List.wrap(secondary)

    case LearningProfile.set_override(LearningProfile.new(), primary, secondary) do
      {:error, :invalid_type} ->
        {:error, :invalid_type}

      {:ok, _checked} ->
        {:ok,
         update_profile(user_id, section_id, fn profile ->
           {:ok, lp} = LearningProfile.set_override(Profile.learning(profile), primary, secondary)
           %{profile | learning_profile: lp}
         end)}
    end
  end

  @doc "Go back to AI auto-detect for the student's learning types. Returns the profile."
  @spec clear_learning_type_override(integer, integer) :: Profile.t()
  def clear_learning_type_override(user_id, section_id) do
    update_profile(user_id, section_id, fn profile ->
      lp = profile |> Profile.learning() |> LearningProfile.clear_override()
      %{profile | learning_profile: lp}
    end)
  end

  @doc """
  Ask Claude to refine the learning-type read when one is configured and the read is
  stale (5 more evidence items since the last one, or `force: true`). Safe to call
  anywhere: with no model or on any error the profile is left as it was. Options go
  to `Oli.QuestionBank.Classifier.classify/3` (for example `:client`). Returns
  `:refined` or `:unchanged`.
  """
  @spec refine_learning_profile(integer, integer, keyword) :: :refined | :unchanged
  def refine_learning_profile(user_id, section_id, opts \\ []) do
    profile = get_profile(user_id, section_id)
    lp = Profile.learning(profile)

    with true <- Keyword.get(opts, :force, false) or Classifier.stale?(lp, @refine_every),
         %LearningProfile{ai_source: "claude"} = refined <-
           Classifier.classify(lp, profile.style, opts) do
      update_profile(user_id, section_id, fn fresh ->
        %{fresh | learning_profile: LearningProfile.adopt_ai(Profile.learning(fresh), refined)}
      end)

      :refined
    else
      _ -> :unchanged
    end
  rescue
    _ -> :unchanged
  end

  # Claude is slow and optional: refine in the background, never inside the answer.
  defp refine_async(user_id, section_id) do
    with true <- Classifier.claude_configured?() do
      Task.Supervisor.start_child(Oli.TaskSupervisor, fn ->
        refine_learning_profile(user_id, section_id)
      end)
    end

    :ok
  end

  @doc "Study recommendation text for the unit."
  @spec recommendation(Profile.t(), String.t()) :: String.t()
  def recommendation(profile, unit), do: Advisor.recommend(profile, unit)

  @doc "Where the student is in a unit: `:not_started | :diagnostic_done | :rechecked`."
  @spec unit_state(Profile.t(), String.t()) :: :not_started | :diagnostic_done | :rechecked
  def unit_state(%Profile{unit_history: history}, unit) do
    case Map.get(history, unit, %{}) do
      %{"checkpoint" => _} -> :rechecked
      %{"diagnostic" => _} -> :diagnostic_done
      _ -> :not_started
    end
  end

  @doc "The question the session is waiting on, or `nil` when the set is finished."
  @spec current_key(map) :: String.t() | nil
  def current_key(%{"queue" => queue, "pos" => pos}), do: Enum.at(queue, pos)
  def current_key(_), do: nil

  @doc "True when the session has a set that is not finished."
  @spec in_progress?(map) :: boolean
  def in_progress?(session), do: current_key(session) != nil

  # --- sessions -------------------------------------------------------------

  defp diagnostic_done?(profile, unit),
    do: Map.has_key?(Map.get(profile.unit_history, unit, %{}), "diagnostic")

  # `total_slots` is the fixed size of the set; `asked_ids` the questions answered so far.
  defp new_session(unit, phase, queue, previous) do
    %{
      "unit" => unit,
      "phase" => phase,
      "queue" => queue,
      "pos" => 0,
      "total_slots" => length(queue),
      "asked_ids" => [],
      "rebalanced_reason" => nil,
      "right" => 0,
      "set_no" => Map.get(previous, "set_no", 0) + 1,
      "recent" => Map.get(previous, "recent", []),
      "log" => []
    }
  end

  defp diagnostic_queue(profile, questions, opts) do
    questions
    |> Enum.map(&candidate/1)
    |> Selector.diagnostic(
      [n: @diagnostic_size, concepts: profile.concepts] ++ Keyword.take(opts, [:rand])
    )
    |> Enum.map(& &1.id)
  end

  defp new_set(profile, unit, questions, previous, opts) do
    recent = Map.get(previous, "recent", [])

    queue =
      questions
      |> Enum.map(&candidate/1)
      |> Selector.next_set(
        [
          n: Keyword.get(opts, :n, @practice_set_size),
          concepts: profile.concepts,
          knobs: Oli.QuestionBank.Strategy.knobs(profile.strategy),
          recent_ids: recent
        ] ++ Keyword.take(opts, [:rand, :now])
      )
      |> Enum.map(& &1.id)

    new_session(unit, "practice", queue, previous)
  end

  defp advance(session, %Question{id: key, concept: concept}, correct) do
    session
    |> Map.put("asked_ids", Enum.take(session["queue"], session["pos"] + 1))
    |> Map.update!("pos", &(&1 + 1))
    |> Map.update!("right", &(&1 + if(correct, do: 1, else: 0)))
    |> Map.update!(
      "log",
      &(&1 ++ [%{"key" => key, "correct" => correct, "concept" => concept}])
    )
    |> Map.update("recent", [key], fn recent -> Enum.take([key | recent], @recent_limit) end)
  end

  # Re-pick the open slots of the set after an answer. The total never changes: the
  # new picks go first and any slot the pool cannot fill keeps its old question.
  defp rebalance(session, profile, question, correct, opts) do
    questions = Keyword.get(opts, :questions, [])

    with true <- questions != [] and rebalance_live?(session, opts),
         true <- in_progress?(session) do
      do_rebalance(session, profile, question, correct, questions, opts)
    else
      _ -> session
    end
  end

  defp rebalance_live?(%{"phase" => "practice"}, opts),
    do: Keyword.get(opts, :rebalance_live, true)

  defp rebalance_live?(%{"phase" => "diagnostic"}, opts),
    do: Keyword.get(opts, :rebalance_live) == true

  defp rebalance_live?(_session, _opts), do: false

  defp do_rebalance(session, profile, question, correct, questions, opts) do
    %{"queue" => queue, "pos" => pos} = session
    remaining = length(queue) - pos
    lp = Profile.learning(profile)
    types = LearningProfile.effective(lp)

    missed = for %{"correct" => false, "concept" => concept} <- session["log"], do: concept

    plan =
      questions
      |> Enum.map(&candidate/1)
      |> Selector.rebalance_plan(
        Enum.take(queue, pos),
        remaining,
        [
          concepts: profile.concepts,
          knobs: Oli.QuestionBank.Strategy.knobs(profile.strategy),
          primary_type: types.primary,
          secondary_types: types.secondary,
          last: %{
            concept: question.concept,
            correct: correct,
            types: LearningProfile.question_types(question)
          },
          missed_concepts: missed,
          chat_struggles: lp.chat_struggles
        ] ++ Keyword.take(opts, [:rand, :now])
      )

    picked = Enum.map(plan.picked, & &1.id)
    rest = Enum.take(picked ++ (Enum.drop(queue, pos) -- picked), remaining)

    session
    |> Map.put("queue", Enum.take(queue, pos) ++ rest)
    |> Map.put("rebalanced_reason", reason(plan))
    |> Map.put("rebalanced_focus", plan.focus)
    |> Map.put("rebalanced_type", plan.type)
    |> Map.update("rebalanced_count", 1, &(&1 + 1))
  end

  # A short line the UI can show with the next question, or `nil` when nothing notable changed.
  defp reason(%{focus: focus, type: type, retired: retired}) do
    cond do
      focus && type ->
        "Tailored next questions toward #{label(focus)} (#{LearningProfile.name(type)})"

      focus ->
        "Tailored next questions toward #{label(focus)}"

      retired != [] ->
        "You have #{label(hd(retired))} down, so it gets fewer questions now"

      type ->
        "Tailored next questions to your #{LearningProfile.name(type)} style"

      true ->
        nil
    end
  end

  defp label(concept), do: concept |> Heuristic.label() |> String.capitalize()

  # Selector candidates carry the question's learning types when the question has them.
  defp candidate(%Question{} = question) do
    question
    |> Question.candidate()
    |> Map.put(:learning_types, Map.get(question, :learning_types))
    |> Map.put(:primary_learning_type, Map.get(question, :primary_learning_type))
  end

  # A finished diagnostic fixes the baseline score; a finished re-check closes
  # the loop for the unit.
  defp finish_phase(profile, session, unit) do
    if in_progress?(session) do
      profile
    else
      score = session["right"] / max(length(session["queue"]), 1)

      case session["phase"] do
        "diagnostic" -> Profile.set_diagnostic(profile, unit, score)
        "recheck" -> Profile.finish_unit(profile, unit, score)
        _ -> profile
      end
    end
  end

  # --- persistence ----------------------------------------------------------

  defp fetch_or_create(user_id, section_id) do
    case Repo.get_by(ProfileRecord, user_id: user_id, section_id: section_id) do
      nil ->
        %ProfileRecord{}
        |> ProfileRecord.changeset(%{user_id: user_id, section_id: section_id})
        |> Repo.insert(on_conflict: :nothing, conflict_target: [:user_id, :section_id])

        Repo.get_by!(ProfileRecord, user_id: user_id, section_id: section_id)

      record ->
        record
    end
  end

  # Run `fun` against the student's row, locked so two tabs cannot interleave.
  defp transact(user_id, section_id, fun) do
    fetch_or_create(user_id, section_id)

    Repo.transaction(fn ->
      record =
        Repo.one!(
          from(r in ProfileRecord,
            where: r.user_id == ^user_id and r.section_id == ^section_id,
            lock: "FOR UPDATE"
          )
        )

      fun.(record)
    end)
  end

  # Run `fun` on the profile and the `unit` session, then store both. Other
  # units' sessions are left untouched.
  defp update_state(user_id, section_id, unit, fun) do
    {:ok, result} =
      transact(user_id, section_id, fn record ->
        {profile, session} =
          fun.(Profile.from_map(record.data), Sessions.get(record.session, unit))

        save!(record, profile, Sessions.put(record.session, unit, session))
        {profile, session}
      end)

    result
  end

  # `sessions` is the whole per-unit map from `Oli.QuestionBank.Sessions`.
  defp save!(record, profile, sessions) do
    record
    |> ProfileRecord.changeset(%{data: Profile.to_map(profile), session: sessions})
    |> Repo.update!()
  end

  defp insert_response!(user_id, section_id, unit, phase, question, choice, correct, seconds) do
    %Response{}
    |> Response.changeset(%{
      user_id: user_id,
      section_id: section_id,
      unit: unit,
      phase: phase,
      concept: question.concept,
      question_key: question.id,
      activity_resource_id: question.resource_id,
      choice: choice,
      correct: correct,
      seconds: seconds
    })
    |> Repo.insert!()
  end
end
