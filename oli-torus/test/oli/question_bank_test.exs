defmodule Oli.QuestionBankTest do
  use Oli.DataCase

  import Oli.Factory

  alias Oli.QuestionBank
  alias Oli.QuestionBank.{Question, Response}
  alias Oli.Repo

  defp build_questions(unit \\ "1") do
    for c <- ~w(a b c d), i <- 1..3 do
      %Question{
        id: "qb:bank_#{c}:u#{unit}q#{i}",
        resource_id: i,
        concept: "bank_#{c}#{unit}",
        unit: unit,
        kind: "concept",
        stem: [],
        choices: [%{id: "right", content: []}, %{id: "wrong", content: []}],
        correct_choice: "right",
        feedback: []
      }
    end
  end

  # Answer every question left in the session, using `choose.(question)`.
  defp answer_all(user, section, session, questions, choose) do
    case QuestionBank.current_key(session) do
      nil ->
        session

      key ->
        question = Enum.find(questions, &(&1.id == key))

        {:ok, %{session: session}} =
          QuestionBank.answer(user.id, section.id, session["unit"], question, choose.(question))

        answer_all(user, section, session, questions, choose)
    end
  end

  setup do
    {:ok, user: insert(:user), section: insert(:section), questions: build_questions()}
  end

  describe "peek_state/3" do
    test "never inserts a row for a student who has not started", %{user: user, section: section} do
      assert {profile, %{}} = QuestionBank.peek_state(user.id, section.id, "1")
      assert profile.answered == 0
      assert Repo.get_by(Oli.QuestionBank.ProfileRecord, user_id: user.id) == nil
    end

    test "is safe without a user (instructor preview)", %{section: section} do
      assert {%Oli.QuestionBank.Profile{}, %{}} = QuestionBank.peek_state(nil, section.id)
    end

    test "reads the stored profile and the unit's session", ctx do
      %{user: user, section: section, questions: questions} = ctx
      {_profile, session} = QuestionBank.start_unit(user.id, section.id, "1", questions)

      {peeked, peeked_session} = QuestionBank.peek_state(user.id, section.id, "1")
      assert peeked_session == session
      assert Map.has_key?(peeked.unit_history, "1")
      assert QuestionBank.peek_state(user.id, section.id, "2") |> elem(1) == %{}
    end
  end

  test "a new student starts with an empty profile", %{user: user, section: section} do
    {profile, session} = QuestionBank.get_state(user.id, section.id)
    assert profile.answered == 0
    assert session == %{}
  end

  test "starting a unit opens a diagnostic that covers every concept", ctx do
    {_profile, session} = QuestionBank.start_unit(ctx.user.id, ctx.section.id, "1", ctx.questions)

    assert session["phase"] == "diagnostic"
    assert length(session["queue"]) == 10

    concepts =
      session["queue"]
      |> Enum.map(&Enum.find(ctx.questions, fn q -> q.id == &1 end).concept)
      |> Enum.uniq()
      |> Enum.sort()

    assert concepts == ~w(bank_a1 bank_b1 bank_c1 bank_d1)
  end

  test "starting again resumes the same set instead of rebuilding it", ctx do
    {_, first} = QuestionBank.start_unit(ctx.user.id, ctx.section.id, "1", ctx.questions)
    {_, again} = QuestionBank.start_unit(ctx.user.id, ctx.section.id, "1", ctx.questions)
    assert again["queue"] == first["queue"]
  end

  test "finishing the diagnostic stores the score and one response row per answer", ctx do
    {_, session} = QuestionBank.start_unit(ctx.user.id, ctx.section.id, "1", ctx.questions)

    _ =
      answer_all(ctx.user, ctx.section, session, ctx.questions, fn q ->
        if q.concept == "bank_a1", do: "wrong", else: "right"
      end)

    {profile, _session} = QuestionBank.get_state(ctx.user.id, ctx.section.id)

    assert QuestionBank.unit_state(profile, "1") == :diagnostic_done
    assert profile.unit_history["1"]["diagnostic"] < 1.0
    assert profile.answered == 10
    assert Repo.aggregate(Response, :count) == 10
    assert profile.concepts["bank_a1"].seen > 0
  end

  test "practice sets follow the profile after the diagnostic", ctx do
    {_, session} = QuestionBank.start_unit(ctx.user.id, ctx.section.id, "1", ctx.questions)

    _ =
      answer_all(ctx.user, ctx.section, session, ctx.questions, fn q ->
        if q.concept == "bank_a1", do: "wrong", else: "right"
      end)

    {_profile, set} = QuestionBank.next_set(ctx.user.id, ctx.section.id, "1", ctx.questions)

    assert set["phase"] == "practice"
    assert length(set["queue"]) == 10
    assert set["total_slots"] == 10
    assert Enum.any?(set["queue"], &String.starts_with?(&1, "qb:bank_a:"))
  end

  test "answering a question that is not current is rejected", ctx do
    {_, session} = QuestionBank.start_unit(ctx.user.id, ctx.section.id, "1", ctx.questions)
    current = QuestionBank.current_key(session)
    other = Enum.find(ctx.questions, &(&1.id != current))

    assert {:error, :not_current_question} =
             QuestionBank.answer(ctx.user.id, ctx.section.id, "1", other, "right")
  end

  test "a finished re-check closes the loop with a gain for the unit", ctx do
    {_, session} = QuestionBank.start_unit(ctx.user.id, ctx.section.id, "1", ctx.questions)
    _ = answer_all(ctx.user, ctx.section, session, ctx.questions, fn _ -> "wrong" end)

    {_, recheck} = QuestionBank.start_recheck(ctx.user.id, ctx.section.id, "1", ctx.questions)
    assert recheck["phase"] == "recheck"
    _ = answer_all(ctx.user, ctx.section, recheck, ctx.questions, fn _ -> "right" end)

    {profile, _} = QuestionBank.get_state(ctx.user.id, ctx.section.id)
    assert QuestionBank.unit_state(profile, "1") == :rechecked
    assert profile.unit_history["1"]["gain"] > 0
    assert [%{"unit" => "1"}] = profile.strategy.log
  end

  test "profiles are separate per student", ctx do
    other = insert(:user)
    {_, session} = QuestionBank.start_unit(ctx.user.id, ctx.section.id, "1", ctx.questions)
    _ = answer_all(ctx.user, ctx.section, session, ctx.questions, fn _ -> "right" end)

    {theirs, _} = QuestionBank.get_state(other.id, ctx.section.id)
    assert theirs.answered == 0
  end

  test "each unit keeps its own in-progress set", ctx do
    unit_2 = build_questions("2")

    {_, first} = QuestionBank.start_unit(ctx.user.id, ctx.section.id, "1", ctx.questions)
    key = QuestionBank.current_key(first)
    question = Enum.find(ctx.questions, &(&1.id == key))
    {:ok, _} = QuestionBank.answer(ctx.user.id, ctx.section.id, "1", question, "right")

    # Back out mid-diagnostic and open another unit.
    {_, second} = QuestionBank.start_unit(ctx.user.id, ctx.section.id, "2", unit_2)
    assert second["unit"] == "2"

    # Unit 1 is exactly where it was left.
    {_, resumed} = QuestionBank.get_state(ctx.user.id, ctx.section.id, "1")
    assert resumed["pos"] == 1
    assert resumed["queue"] == first["queue"]

    {_, again} = QuestionBank.start_unit(ctx.user.id, ctx.section.id, "1", ctx.questions)
    assert again["queue"] == first["queue"]
    assert again["pos"] == 1
  end

  test "an answer for the wrong unit's set is rejected", ctx do
    unit_2 = build_questions("2")
    {_, _} = QuestionBank.start_unit(ctx.user.id, ctx.section.id, "1", ctx.questions)
    {_, _} = QuestionBank.start_unit(ctx.user.id, ctx.section.id, "2", unit_2)

    other_unit_question = hd(unit_2)

    assert {:error, :not_current_question} =
             QuestionBank.answer(ctx.user.id, ctx.section.id, "1", other_unit_question, "right")
  end

  test "enabled?/0 is false unless switched on" do
    refute QuestionBank.enabled?()
  end
end
