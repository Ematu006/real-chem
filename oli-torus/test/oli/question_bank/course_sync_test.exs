defmodule Oli.QuestionBank.CourseSyncTest do
  # Not async: one test switches the Question Bank on through application config.
  use Oli.DataCase, async: false

  import Oli.Factory

  alias Oli.QuestionBank
  alias Oli.QuestionBank.{CourseSync, Profile, Question}
  alias Oli.Resources.{Legacy, ResourceType}

  # Real keys from the generated question map, so the activities are recognised.
  defp keys(n) do
    Question.question_map()["questions"]
    |> Enum.filter(fn {_key, meta} -> meta["unit"] == 2 end)
    |> Enum.map(&elem(&1, 0))
    |> Enum.sort()
    |> Enum.take(n)
  end

  setup do
    user = insert(:user)
    section = insert(:section)
    page = insert(:revision, resource_type_id: ResourceType.get_id_by_type("page"), graded: true)

    access = insert(:resource_access, user: user, section: section, resource: page.resource)
    attempt = insert(:resource_attempt, resource_access: access, revision: page)

    %{user: user, section: section, page: page, access: access, attempt: attempt}
  end

  defp activity(key) do
    insert(:revision,
      resource_type_id: ResourceType.get_id_by_type("activity"),
      legacy: %Legacy{id: key}
    )
  end

  defp graded_attempt(ctx, key, opts \\ []) do
    revision = Keyword.get(opts, :revision) || activity(key)

    insert(:activity_attempt,
      revision: revision,
      resource: revision.resource,
      resource_attempt: Keyword.get(opts, :resource_attempt, ctx.attempt),
      lifecycle_state: Keyword.get(opts, :state, :evaluated),
      score: Keyword.get(opts, :score, 1.0),
      out_of: Keyword.get(opts, :out_of, 1.0),
      date_evaluated: Keyword.get(opts, :at, ~U[2026-11-20 10:00:00Z])
    )
  end

  defp learning(ctx),
    do: ctx.user.id |> QuestionBank.get_profile(ctx.section.id) |> Profile.learning()

  test "folds evaluated Question Bank attempts into concept mastery and the learning profile",
       ctx do
    [k1, k2, k3] = keys(3)
    graded_attempt(ctx, k1, score: 1.0)
    graded_attempt(ctx, k2, score: 0.0)
    graded_attempt(ctx, k3, score: 1.0)

    assert {:ok, 3} = CourseSync.sync_student(ctx.user.id, ctx.section.id)

    profile = QuestionBank.get_profile(ctx.user.id, ctx.section.id)
    lp = Profile.learning(profile)
    meta = fn key -> Question.question_map()["questions"][key] end

    assert profile.concepts[meta.(k1)["concept"]].seen >= 1
    assert lp.source_counts["course_graded"] == 3
    assert lp.source_counts["question_bank"] == 0
    assert length(lp.ingested_attempt_ids) == 3
    # graded work is not a Question Bank answer and does not move answer-style signals
    assert profile.answered == 0
    assert profile.style.samples == 0
    assert Enum.sum(for {_id, e} <- lp.affinities, do: e["total"]) > 0
  end

  test "is idempotent: syncing again, or after one new attempt, never double counts", ctx do
    [k1, k2] = keys(2)
    first = graded_attempt(ctx, k1)

    assert {:ok, 1} = CourseSync.sync_student(ctx.user.id, ctx.section.id)
    assert {:ok, 0} = CourseSync.sync_student(ctx.user.id, ctx.section.id)
    assert {:ok, 0} = CourseSync.sync_student(ctx.user.id, ctx.section.id)

    before = learning(ctx)
    assert before.source_counts["course_graded"] == 1
    assert before.ingested_attempt_ids == ["aa:#{first.id}"]

    second = graded_attempt(ctx, k2)
    assert {:ok, 1} = CourseSync.sync_student(ctx.user.id, ctx.section.id)
    assert {:ok, 0} = CourseSync.sync_student(ctx.user.id, ctx.section.id)

    lp = learning(ctx)
    assert lp.source_counts["course_graded"] == 2
    assert lp.ingested_attempt_ids == ["aa:#{first.id}", "aa:#{second.id}"]

    profile = QuestionBank.get_profile(ctx.user.id, ctx.section.id)
    concept = Question.question_map()["questions"][k1]["concept"]
    # the concept was folded exactly once per attempt on it
    expected =
      Enum.count([k1, k2], &(Question.question_map()["questions"][&1]["concept"] == concept))

    assert profile.concepts[concept].seen == expected
  end

  test "ignores attempts that are unevaluated, unscored, other students', or not Question Bank",
       ctx do
    [key] = keys(1)

    graded_attempt(ctx, key, state: :active)
    graded_attempt(ctx, key, state: :submitted)
    graded_attempt(ctx, "not-a-question-bank-key")
    graded_attempt(ctx, key, out_of: 0.0, score: 0.0)

    other = insert(:user)

    other_access =
      insert(:resource_access, user: other, section: ctx.section, resource: ctx.page.resource)

    other_attempt = insert(:resource_attempt, resource_access: other_access, revision: ctx.page)
    graded_attempt(ctx, key, resource_attempt: other_attempt)

    other_section = insert(:section)

    section_access =
      insert(:resource_access,
        user: ctx.user,
        section: other_section,
        resource: ctx.page.resource
      )

    section_attempt =
      insert(:resource_attempt, resource_access: section_access, revision: ctx.page)

    graded_attempt(ctx, key, resource_attempt: section_attempt)

    assert {:ok, 0} = CourseSync.sync_student(ctx.user.id, ctx.section.id)
    assert learning(ctx).source_counts["course_graded"] == 0
    assert Oli.Repo.get_by(Oli.QuestionBank.ProfileRecord, user_id: ctx.user.id) == nil
  end

  test "partial credit is not counted as correct", ctx do
    [key] = keys(1)
    graded_attempt(ctx, key, score: 1.0, out_of: 2.0)
    assert {:ok, 1} = CourseSync.sync_student(ctx.user.id, ctx.section.id)

    concept = Question.question_map()["questions"][key]["concept"]
    mastery = QuestionBank.get_profile(ctx.user.id, ctx.section.id).concepts[concept]
    assert mastery.b > 1.0
    assert mastery.a == 1.0
  end

  test "keeps what the Question Bank already learned", ctx do
    [key] = keys(1)
    concept = Question.question_map()["questions"][key]["concept"]

    QuestionBank.update_profile(ctx.user.id, ctx.section.id, fn profile ->
      Profile.record_response(
        profile,
        %{concept: concept, correct: true, kind: "concept"},
        ~U[2026-11-01 00:00:00Z]
      )
    end)

    graded_attempt(ctx, key)
    assert {:ok, 1} = CourseSync.sync_student(ctx.user.id, ctx.section.id)

    profile = QuestionBank.get_profile(ctx.user.id, ctx.section.id)
    assert profile.answered == 1
    assert profile.concepts[concept].seen == 2

    assert Profile.learning(profile).source_counts == %{
             "question_bank" => 1,
             "dot_chat" => 0,
             "course_graded" => 1
           }
  end

  describe "unit checkpoints" do
    setup ctx do
      checkpoint =
        insert(:revision, resource_type_id: ResourceType.get_id_by_type("page"), graded: true)

      insert(:section_resource,
        section: ctx.section,
        project: insert(:project),
        resource_id: checkpoint.resource_id,
        title: "Unit 2 Checkpoint",
        graded: true
      )

      access =
        insert(:resource_access,
          user: ctx.user,
          section: ctx.section,
          resource: checkpoint.resource,
          score: 8.0,
          out_of: 10.0
        )

      %{checkpoint: checkpoint, checkpoint_access: access}
    end

    test "records a graded checkpoint score for its unit, once", ctx do
      assert {:ok, 1} = CourseSync.sync_student(ctx.user.id, ctx.section.id)

      profile = QuestionBank.get_profile(ctx.user.id, ctx.section.id)
      assert profile.unit_history["2"]["checkpoint"] == 0.8
      assert QuestionBank.unit_state(profile, "2") == :rechecked

      assert Profile.learning(profile).ingested_attempt_ids == [
               "ra:#{ctx.checkpoint_access.id}:80"
             ]

      assert {:ok, 0} = CourseSync.sync_student(ctx.user.id, ctx.section.id)
    end

    test "a better retake updates the checkpoint score", ctx do
      CourseSync.sync_student(ctx.user.id, ctx.section.id)

      ctx.checkpoint_access
      |> Ecto.Changeset.change(score: 10.0)
      |> Oli.Repo.update!()

      assert {:ok, 1} = CourseSync.sync_student(ctx.user.id, ctx.section.id)
      profile = QuestionBank.get_profile(ctx.user.id, ctx.section.id)
      assert profile.unit_history["2"]["checkpoint"] == 1.0
    end

    test "a non-graded page or one that is not a unit checkpoint is ignored", ctx do
      Oli.Repo.get_by!(Oli.Delivery.Sections.SectionResource, title: "Unit 2 Checkpoint")
      |> Ecto.Changeset.change(title: "Unit 2 Reading", graded: false)
      |> Oli.Repo.update!()

      assert {:ok, 0} = CourseSync.sync_student(ctx.user.id, ctx.section.id)
    end
  end

  describe "safe entry points" do
    test "safe_sync never raises and refuses a missing user", ctx do
      assert :error = CourseSync.safe_sync(nil, nil)
      assert :error = CourseSync.safe_sync(ctx.user.id, nil)
      assert {:ok, 0} = CourseSync.safe_sync(ctx.user.id, ctx.section.id)
    end

    test "sync_later does nothing when the Question Bank is off", ctx do
      refute QuestionBank.enabled?()
      assert :ok = CourseSync.sync_later(ctx.user.id, ctx.section.id, 0)
    end

    test "sync_later with the Question Bank on folds graded work in from another process", ctx do
      previous = Application.get_env(:oli, Oli.QuestionBank, [])
      Application.put_env(:oli, Oli.QuestionBank, Keyword.put(previous, :enabled, true))
      on_exit(fn -> Application.put_env(:oli, Oli.QuestionBank, previous) end)

      [key] = keys(1)
      graded_attempt(ctx, key)

      assert :ok = CourseSync.sync_later(ctx.user.id, ctx.section.id, 0)
      assert eventually(fn -> learning(ctx).source_counts["course_graded"] == 1 end)

      # and a bad call is swallowed rather than raised
      assert :ok = CourseSync.sync_later(nil, nil, 0)
    end
  end

  defp eventually(fun, attempts \\ 40) do
    case {fun.(), attempts} do
      {true, _} ->
        true

      {_, 0} ->
        false

      _ ->
        Process.sleep(50)
        eventually(fun, attempts - 1)
    end
  end
end
