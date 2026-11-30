defmodule Oli.QuestionBank.RebalanceSelectorTest do
  use Oli.DataCase, async: true

  import Oli.Factory

  alias Oli.QuestionBank
  alias Oli.QuestionBank.{LearningProfile, Mastery, Profile, Question, Selector}

  @now ~U[2026-11-30 12:00:00Z]
  @total 10

  # Three concepts, eight questions each; odd numbers are visual, even are worked examples.
  defp pool do
    for concept <- ~w(a b c), n <- 1..8 do
      types = if rem(n, 2) == 1, do: ["visual_spatial"], else: ["worked_example"]

      %{
        id: "#{concept}#{n}",
        concept: concept,
        kind: "concept",
        unit: "1",
        learning_types: types,
        primary_learning_type: hd(types)
      }
    end
  end

  defp mastery(correct, wrong) do
    m =
      Enum.reduce(1..correct//1, Mastery.new(), fn _, acc -> Mastery.update(acc, true, @now) end)

    Enum.reduce(1..wrong//1, m, fn _, acc -> Mastery.update(acc, false, @now) end)
  end

  defp opts(extra) do
    [now: @now, rand: fn -> 0.0 end] ++ extra
  end

  defp count(picks, concept), do: Enum.count(picks, &(&1.concept == concept))

  describe "rebalance_remaining/4" do
    test "fills exactly the open slots and never repeats an asked question" do
      asked = ["a1", "b1", "c1"]
      picks = Selector.rebalance_remaining(pool(), asked, 7, opts([]))

      assert length(picks) == 7
      assert length(asked) + length(picks) == @total
      assert picks |> Enum.map(& &1.id) |> Enum.uniq() |> length() == 7
      assert Enum.all?(picks, &(&1.id not in asked))
    end

    test "returns whatever is left when the pool is smaller than the open slots" do
      small = Enum.take(pool(), 4)
      picks = Selector.rebalance_remaining(small, ["a1"], 7, opts([]))
      assert Enum.map(picks, & &1.id) |> Enum.sort() == ["a2", "a3", "a4"]
    end

    test "asking for nothing gives nothing" do
      assert Selector.rebalance_remaining(pool(), [], 0, opts([])) == []
    end

    test "a concept just missed gets more of the open slots than a normal one" do
      concepts = %{"b" => mastery(1, 3)}

      picks =
        Selector.rebalance_remaining(
          pool(),
          ["b1", "a1", "c1"],
          7,
          opts(
            concepts: concepts,
            last: %{concept: "b", correct: false, types: ["visual_spatial"]}
          )
        )

      assert count(picks, "b") >= 4
      assert count(picks, "b") > count(picks, "a")
      assert count(picks, "b") > count(picks, "c")
    end

    test "a mastered concept drops to a single retention check, placed last" do
      concepts = %{"a" => mastery(6, 0)}
      picks = Selector.rebalance_remaining(pool(), ["c1", "b1"], 8, opts(concepts: concepts))

      assert count(picks, "a") <= 1
      assert length(picks) == 8

      case Enum.find_index(picks, &(&1.concept == "a")) do
        nil -> :ok
        index -> assert index == length(picks) - 1
      end
    end

    test "a mastered concept that is due for review is treated like any other" do
      later = DateTime.add(@now, 400 * 86_400, :second)
      concepts = %{"a" => mastery(6, 0)}

      picks =
        Selector.rebalance_remaining(pool(), ["c1"], 6, opts(concepts: concepts, now: later))

      assert count(picks, "a") >= 1
    end

    test "still fills every slot when the non-mastered pool is too small" do
      only_a = for q <- pool(), q.concept == "a", do: q
      one_b = for q <- pool(), q.concept == "b", do: q
      concepts = %{"a" => mastery(6, 0)}

      picks =
        Selector.rebalance_remaining(
          only_a ++ Enum.take(one_b, 2),
          [],
          6,
          opts(concepts: concepts)
        )

      assert length(picks) == 6
      assert count(picks, "b") == 2
      assert count(picks, "a") == 4
    end

    test "prefers questions that match the student's primary and secondary learning types" do
      picks =
        Selector.rebalance_remaining(
          pool(),
          [],
          6,
          opts(primary_type: "visual_spatial", secondary_types: ["worked_example"])
        )

      visual = Enum.count(picks, &("visual_spatial" in &1.learning_types))
      worked = Enum.count(picks, &("worked_example" in &1.learning_types))
      assert visual > worked
      assert hd(picks).learning_types == ["visual_spatial"]
    end

    test "a secondary type matters less than the primary" do
      picks =
        Selector.rebalance_remaining(
          pool(),
          [],
          4,
          opts(primary_type: "worked_example", secondary_types: ["visual_spatial"])
        )

      assert hd(picks).learning_types == ["worked_example"]
    end

    test "after a miss the follow-up on that concept leans toward a complementary type" do
      two = [
        %{id: "b1", concept: "b", kind: "concept", learning_types: ["visual_spatial"]},
        %{id: "b2", concept: "b", kind: "concept", learning_types: ["worked_example"]}
      ]

      # no miss: the tie is broken by id
      assert [%{id: "b1"} | _] = Selector.rebalance_remaining(two, [], 2, opts([]))

      # missed a visual question: see the concept from another angle (worked example)
      last = %{concept: "b", correct: false, types: ["visual_spatial"]}
      assert [%{id: "b2"} | _] = Selector.rebalance_remaining(two, [], 2, opts(last: last))

      # a correct answer does not trigger the complement
      right = %{concept: "b", correct: true, types: ["visual_spatial"]}
      assert [%{id: "b1"} | _] = Selector.rebalance_remaining(two, [], 2, opts(last: right))
    end

    test "concepts the student voiced confusion about in chat get a nudge" do
      picks =
        Selector.rebalance_remaining(pool(), [], 4, opts(chat_struggles: %{"c" => 3}))

      assert hd(picks).concept == "c"
    end

    test "works for plain candidates with no learning types at all" do
      plain = for n <- 1..6, do: %{id: "q#{n}", concept: "x#{rem(n, 3)}", kind: "mechanism"}
      assert length(Selector.rebalance_remaining(plain, ["q1"], 4, opts([]))) == 4
    end
  end

  describe "rebalance_plan/4" do
    test "reports the focus concept, the tailored type and the retired concepts" do
      concepts = %{"a" => mastery(6, 0), "b" => mastery(1, 3)}

      plan =
        Selector.rebalance_plan(
          pool(),
          ["b1"],
          9,
          opts(
            concepts: concepts,
            primary_type: "visual_spatial",
            last: %{concept: "b", correct: false, types: ["visual_spatial"]}
          )
        )

      assert plan.focus == "b"
      assert plan.type == "visual_spatial"
      assert length(plan.picked) == 9
      assert is_list(plan.retired)
    end

    test "has no focus when nothing was missed" do
      plan = Selector.rebalance_plan(pool(), [], 5, opts([]))
      assert plan.focus == nil
      assert plan.type == nil
    end
  end

  describe "two students, one fixed set size" do
    # Student one has mastered concept A and keeps missing B and learns visually.
    # Student two is the mirror image and learns from worked examples.
    defp tailored(strong, weak, primary, secondary) do
      asked = ["#{strong}1", "#{weak}1", "c1"]

      Selector.rebalance_remaining(
        pool(),
        asked,
        @total - length(asked),
        opts(
          concepts: %{strong => mastery(6, 0), weak => mastery(1, 3)},
          primary_type: primary,
          secondary_types: secondary,
          last: %{concept: weak, correct: false, types: ["visual_spatial"]}
        )
      )
      |> then(&{asked, &1})
    end

    test "both get exactly the same number of questions, with different tailoring" do
      {asked1, one} = tailored("a", "b", "visual_spatial", ["arrow_mechanism"])
      {asked2, two} = tailored("b", "a", "worked_example", ["scaffolded_steps"])

      assert length(asked1) + length(one) == @total
      assert length(asked2) + length(two) == @total

      assert MapSet.new(one, & &1.id) != MapSet.new(two, & &1.id)

      # weak concepts get the extra slots; mastered ones at most one retention check
      assert count(one, "b") > count(one, "a")
      assert count(two, "a") > count(two, "b")
      assert count(one, "a") <= 1
      assert count(two, "b") <= 1

      # the questions each student sees on their weak concept match how they learn
      weak_one = Enum.filter(one, &(&1.concept == "b"))
      weak_two = Enum.filter(two, &(&1.concept == "a"))
      assert "visual_spatial" in hd(weak_one).learning_types
      assert "worked_example" in hd(weak_two).learning_types
      assert Enum.count(weak_one, &("visual_spatial" in &1.learning_types)) >= 3
      assert Enum.count(weak_two, &("worked_example" in &1.learning_types)) >= 3
    end
  end

  describe "live rebalancing inside QuestionBank.answer/6" do
    defp questions do
      for c <- ~w(a b c d), i <- 1..4 do
        %Question{
          id: "qb:bank_#{c}:q#{i}",
          resource_id: i,
          concept: "bank_#{c}",
          unit: "1",
          kind: if(rem(i, 2) == 0, do: "mechanism", else: "concept"),
          stem: [],
          choices: [%{id: "right", content: []}, %{id: "wrong", content: []}],
          correct_choice: "right",
          feedback: []
        }
      end
    end

    defp finish_diagnostic(user, section, qs) do
      {_, session} = QuestionBank.start_unit(user.id, section.id, "1", qs)
      answer_all(user, section, session, qs, fn _ -> "right" end)
      {_, set} = QuestionBank.next_set(user.id, section.id, "1", qs)
      set
    end

    defp answer_all(user, section, session, qs, choose) do
      case QuestionBank.current_key(session) do
        nil ->
          :ok

        key ->
          q = Enum.find(qs, &(&1.id == key))

          {:ok, %{session: next}} =
            QuestionBank.answer(user.id, section.id, session["unit"], q, choose.(q),
              questions: qs
            )

          answer_all(user, section, next, qs, choose)
      end
    end

    setup do
      %{user: insert(:user), section: insert(:section), qs: questions()}
    end

    test "practice sets are a fixed 10 questions and record the slots", ctx do
      set = finish_diagnostic(ctx.user, ctx.section, ctx.qs)

      assert set["phase"] == "practice"
      assert length(set["queue"]) == 10
      assert set["total_slots"] == 10
      assert set["asked_ids"] == []
    end

    test "the set size can be set with :n", ctx do
      set = finish_diagnostic(ctx.user, ctx.section, ctx.qs)
      answer_all(ctx.user, ctx.section, set, ctx.qs, fn _ -> "right" end)

      {_, small} = QuestionBank.next_set(ctx.user.id, ctx.section.id, "1", ctx.qs, n: 6)
      assert length(small["queue"]) == 6
      assert small["total_slots"] == 6
    end

    test "after a miss the rest of the set is re-picked but its size and history stay fixed",
         ctx do
      set = finish_diagnostic(ctx.user, ctx.section, ctx.qs)
      [first | _] = set["queue"]
      question = Enum.find(ctx.qs, &(&1.id == first))

      {:ok, %{session: after_miss}} =
        QuestionBank.answer(ctx.user.id, ctx.section.id, "1", question, "wrong",
          questions: ctx.qs
        )

      assert length(after_miss["queue"]) == 10
      assert after_miss["total_slots"] == 10
      assert Enum.take(after_miss["queue"], 1) == [first]
      assert after_miss["asked_ids"] == [first]
      assert Enum.uniq(after_miss["queue"]) == after_miss["queue"]
      assert after_miss["rebalanced_count"] == 1
      assert after_miss["rebalanced_focus"] == question.concept
      assert after_miss["rebalanced_reason"] =~ "Tailored next questions toward"

      # the missed concept now holds more of the remaining slots than before
      rest = Enum.drop(after_miss["queue"], 1)
      missed_after = Enum.count(rest, &String.starts_with?(&1, "qb:#{question.concept}:"))

      missed_before =
        Enum.count(
          Enum.drop(set["queue"], 1),
          &String.starts_with?(&1, "qb:#{question.concept}:")
        )

      assert missed_after >= missed_before
    end

    test "every answer keeps the total at 10 and never repeats a question", ctx do
      set = finish_diagnostic(ctx.user, ctx.section, ctx.qs)

      Enum.reduce(1..10, set, fn n, session ->
        key = QuestionBank.current_key(session)
        question = Enum.find(ctx.qs, &(&1.id == key))
        choice = if rem(n, 3) == 0, do: "wrong", else: "right"

        {:ok, %{session: next}} =
          QuestionBank.answer(ctx.user.id, ctx.section.id, "1", question, choice,
            questions: ctx.qs
          )

        assert length(next["queue"]) == 10
        assert next["total_slots"] == 10
        assert Enum.uniq(next["queue"]) == next["queue"]
        assert next["asked_ids"] == Enum.take(next["queue"], n)
        next
      end)
    end

    test "without the question list there is no rebalancing (backward compatible)", ctx do
      set = finish_diagnostic(ctx.user, ctx.section, ctx.qs)
      [first | _] = set["queue"]
      question = Enum.find(ctx.qs, &(&1.id == first))

      {:ok, %{session: next}} =
        QuestionBank.answer(ctx.user.id, ctx.section.id, "1", question, "wrong")

      assert next["queue"] == set["queue"]
      assert next["rebalanced_reason"] == nil
    end

    test "rebalance_live: false switches it off", ctx do
      set = finish_diagnostic(ctx.user, ctx.section, ctx.qs)
      [first | _] = set["queue"]
      question = Enum.find(ctx.qs, &(&1.id == first))

      {:ok, %{session: next}} =
        QuestionBank.answer(ctx.user.id, ctx.section.id, "1", question, "wrong",
          questions: ctx.qs,
          rebalance_live: false
        )

      assert next["queue"] == set["queue"]
    end

    test "the diagnostic is not re-picked unless asked to", ctx do
      {_, diag} = QuestionBank.start_unit(ctx.user.id, ctx.section.id, "1", ctx.qs)
      first = hd(diag["queue"])
      question = Enum.find(ctx.qs, &(&1.id == first))

      {:ok, %{session: next}} =
        QuestionBank.answer(ctx.user.id, ctx.section.id, "1", question, "wrong",
          questions: ctx.qs
        )

      assert next["queue"] == diag["queue"]
      assert diag["total_slots"] == 10
      assert next["asked_ids"] == [first]

      {:ok, %{session: live}} =
        QuestionBank.answer(
          ctx.user.id,
          ctx.section.id,
          "1",
          Enum.find(ctx.qs, &(&1.id == hd(tl(next["queue"])))),
          "wrong",
          questions: ctx.qs,
          rebalance_live: true
        )

      assert length(live["queue"]) == 10
      assert live["rebalanced_count"] == 1
    end

    test "a saved session without total_slots or asked_ids still works", ctx do
      set = finish_diagnostic(ctx.user, ctx.section, ctx.qs)
      old = Map.drop(set, ["total_slots", "asked_ids", "rebalanced_reason"])

      QuestionBank.update_profile(ctx.user.id, ctx.section.id, & &1)

      record = Oli.Repo.get_by!(Oli.QuestionBank.ProfileRecord, user_id: ctx.user.id)

      record
      |> Ecto.Changeset.change(session: Oli.QuestionBank.Sessions.put(record.session, "1", old))
      |> Oli.Repo.update!()

      question = Enum.find(ctx.qs, &(&1.id == hd(old["queue"])))

      assert {:ok, %{session: next}} =
               QuestionBank.answer(ctx.user.id, ctx.section.id, "1", question, "wrong",
                 questions: ctx.qs
               )

      assert length(next["queue"]) == 10
      assert next["asked_ids"] == [hd(old["queue"])]
    end

    test "a student's custom learning type steers the re-pick", ctx do
      {:ok, _} =
        QuestionBank.set_learning_type_override(
          ctx.user.id,
          ctx.section.id,
          "arrow_mechanism",
          []
        )

      set = finish_diagnostic(ctx.user, ctx.section, ctx.qs)
      [first | _] = set["queue"]
      question = Enum.find(ctx.qs, &(&1.id == first))

      {:ok, %{session: next}} =
        QuestionBank.answer(ctx.user.id, ctx.section.id, "1", question, "right",
          questions: ctx.qs
        )

      # mechanism questions (even numbers) carry the arrow_mechanism type via their kind
      upcoming =
        Enum.map(Enum.drop(next["queue"], 1), fn id -> Enum.find(ctx.qs, &(&1.id == id)) end)

      assert Enum.count(upcoming, &(&1.kind == "mechanism")) >= 4
    end
  end

  describe "override API" do
    setup do
      %{user: insert(:user), section: insert(:section)}
    end

    test "sets, validates and clears the student's own learning types", ctx do
      assert {:ok, profile} =
               QuestionBank.set_learning_type_override(
                 ctx.user.id,
                 ctx.section.id,
                 "rule_theory",
                 [
                   "worked_example",
                   "visual_spatial",
                   "error_spotter"
                 ]
               )

      lp = Profile.learning(profile)
      assert lp.override["mode"] == "custom"
      assert lp.override["secondary"] == ["worked_example", "visual_spatial"]

      persisted = QuestionBank.get_profile(ctx.user.id, ctx.section.id)

      assert %{primary: "rule_theory", mode: :custom} =
               persisted |> Profile.learning() |> LearningProfile.effective()

      assert {:error, :invalid_type} =
               QuestionBank.set_learning_type_override(ctx.user.id, ctx.section.id, "nope", [])

      cleared = QuestionBank.clear_learning_type_override(ctx.user.id, ctx.section.id)
      assert Profile.learning(cleared).override["mode"] == "auto"
    end

    test "get_profile does not create a row for a student who has not started", ctx do
      assert %Profile{answered: 0} = QuestionBank.get_profile(ctx.user.id, ctx.section.id)
      assert Oli.Repo.get_by(Oli.QuestionBank.ProfileRecord, user_id: ctx.user.id) == nil
    end
  end
end
