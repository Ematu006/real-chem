defmodule Oli.QuestionBank.LearningProfileTest do
  use ExUnit.Case, async: true

  alias Oli.QuestionBank.{LearningProfile, Mastery, Profile}

  @now ~U[2026-11-30 12:00:00Z]

  @ids ~w(visual_spatial arrow_mechanism worked_example analogy_intuition error_spotter
          scaffolded_steps pattern_recognition synthesis_strategist rule_theory exam_application)

  defp answer(profile, concept, correct, extra \\ %{}) do
    event = Map.merge(%{concept: concept, correct: correct, kind: "mechanism"}, extra)
    Profile.record_response(profile, event, @now)
  end

  describe "taxonomy" do
    test "has exactly the ten canonical ids, in order" do
      assert LearningProfile.type_ids() == @ids
      assert length(LearningProfile.catalog()) == 10
    end

    test "every type has a name, a short description and tutoring guidance" do
      for type <- LearningProfile.catalog() do
        assert type.id in @ids
        assert is_binary(type.name) and type.name != ""
        assert is_binary(type.short) and type.short != ""
        assert is_binary(type.guidance) and type.guidance != ""
      end

      assert LearningProfile.name("arrow_mechanism") == "Arrow-Pushing Mechanist"
      assert LearningProfile.name("exam_application") == "Exam-Style Integrator"
    end

    test "every type has a complement that is another valid type" do
      for id <- @ids do
        complement = LearningProfile.complement(id)
        assert LearningProfile.valid_type?(complement)
        assert complement != id
      end
    end

    test "question types are read defensively: learning_types, then primary, then kind" do
      assert LearningProfile.question_types(%{learning_types: ["worked_example", "bogus"]}) ==
               ["worked_example"]

      assert LearningProfile.question_types(%{primary_learning_type: "error_spotter"}) ==
               ["error_spotter"]

      assert LearningProfile.question_types(%{kind: "mechanism"}) ==
               ["arrow_mechanism", "visual_spatial"]

      assert LearningProfile.question_types(%{kind: "synthesis"}) ==
               ["synthesis_strategist", "pattern_recognition"]

      assert LearningProfile.question_types(%{kind: "exam"}) == [
               "exam_application",
               "error_spotter"
             ]

      assert LearningProfile.question_types(%{kind: "concept"}) == [
               "rule_theory",
               "analogy_intuition"
             ]

      assert LearningProfile.question_types(%{kind: "unheard-of"}) == ["rule_theory"]
      assert LearningProfile.question_types(%{}) == ["rule_theory"]
      assert LearningProfile.question_types(nil) == []
    end

    test "a struct without learning-type fields still works (Task 1 not merged)" do
      question = %Oli.QuestionBank.Question{id: "q", concept: "c", kind: "synthesis"}

      assert LearningProfile.question_types(question) == [
               "synthesis_strategist",
               "pattern_recognition"
             ]

      assert LearningProfile.primary_question_type(question) == "synthesis_strategist"
    end

    test "primary_question_type prefers the declared primary" do
      assert LearningProfile.primary_question_type(%{
               primary_learning_type: "visual_spatial",
               learning_types: ["worked_example", "visual_spatial"]
             }) == "visual_spatial"
    end
  end

  describe "storage" do
    test "a new profile has all ten neutral affinities" do
      lp = LearningProfile.new()
      assert Map.keys(lp.affinities) |> Enum.sort() == Enum.sort(@ids)

      assert Enum.all?(lp.affinities, fn {_id, e} ->
               e == %{"score" => 0.5, "evidence" => 0, "correct" => 0, "total" => 0}
             end)

      assert lp.primary_type == nil
      assert lp.override == %{"mode" => "auto", "primary" => nil, "secondary" => []}
      assert lp.source_counts == %{"question_bank" => 0, "dot_chat" => 0, "course_graded" => 0}
    end

    test "round-trips through to_map/from_map as JSON" do
      profile =
        Profile.new()
        |> answer("bank_a", true)
        |> answer("bank_a", true)
        |> answer("bank_b", false)
        |> answer("bank_b", true)

      lp = Profile.learning(profile)
      json = lp |> LearningProfile.to_map() |> Jason.encode!() |> Jason.decode!()

      assert LearningProfile.from_map(json) == lp
    end

    test "a stored profile saved before the learning profile existed loads with a fresh one" do
      legacy = Profile.new() |> Profile.to_map() |> Map.delete("learning_profile")
      assert is_nil(legacy["learning_profile"])

      profile = Profile.from_map(legacy)
      assert profile.learning_profile == LearningProfile.new()
      assert profile.concepts == %{}

      assert Profile.from_map(nil).learning_profile == LearningProfile.new()
    end

    test "garbage in the stored map is dropped, not trusted" do
      lp =
        LearningProfile.from_map(%{
          "primary_type" => "not_a_type",
          "secondary_types" => ["rule_theory", "nope", "worked_example", "error_spotter"],
          "confidence" => 7,
          "classification_source" => "magic",
          "override" => %{"mode" => "custom", "primary" => "nope"},
          "source_counts" => %{"question_bank" => "x"}
        })

      assert lp.primary_type == nil
      assert lp.secondary_types == ["rule_theory", "worked_example"]
      assert lp.confidence == 1.0
      assert lp.classification_source == "heuristic"
      assert lp.override["mode"] == "auto"
      assert lp.source_counts["question_bank"] == 0
    end
  end

  describe "folding answers" do
    test "fold_answer counts per type and correctness" do
      lp =
        LearningProfile.new()
        |> LearningProfile.fold_answer(%{correct: true, learning_types: ["worked_example"]})
        |> LearningProfile.fold_answer(%{
          correct: false,
          learning_types: ["worked_example", "visual_spatial"]
        })

      assert %{"total" => 2, "correct" => 1, "evidence" => 2} = lp.affinities["worked_example"]
      assert %{"total" => 1, "correct" => 0} = lp.affinities["visual_spatial"]
      assert lp.affinities["rule_theory"]["total"] == 0
    end

    test "fold_answer falls back to the question kind" do
      lp = LearningProfile.fold_answer(LearningProfile.new(), %{correct: true, kind: "synthesis"})
      assert lp.affinities["synthesis_strategist"]["total"] == 1
      assert lp.affinities["pattern_recognition"]["total"] == 1
    end

    test "Profile.record_response folds the outcome into the learning profile" do
      profile =
        Profile.new()
        |> answer("bank_a", true, %{learning_types: ["visual_spatial"]})
        |> answer("bank_a", true, %{learning_types: ["visual_spatial"]})
        |> answer("bank_a", true, %{learning_types: ["visual_spatial"]})
        |> answer("bank_a", false, %{learning_types: ["visual_spatial"]})

      lp = Profile.learning(profile)

      assert profile.answered == 4
      assert lp.source_counts["question_bank"] == 4
      assert %{"total" => 4, "correct" => 3} = lp.affinities["visual_spatial"]
      # four answers is enough evidence for a primary type
      assert lp.primary_type == "visual_spatial"
      assert is_binary(lp.ai_summary)
      assert lp.tutoring_guidance =~ "Describe structures spatially"
    end

    test "existing concept mastery and style behaviour is unchanged" do
      profile = Profile.new() |> answer("bank_a", true) |> answer("bank_a", false)
      assert profile.answered == 2
      assert profile.concepts["bank_a"].seen == 2
      assert profile.style.samples == 2
    end

    test "record_external updates mastery and the learning profile but not answer style" do
      profile =
        Profile.record_external(
          Profile.new(),
          %{concept: "bank_a", correct: true, kind: "concept"},
          @now
        )

      assert profile.concepts["bank_a"].seen == 1
      assert profile.answered == 0
      assert profile.style.samples == 0
      assert Profile.learning(profile).source_counts["course_graded"] == 1
    end
  end

  describe "folding chat" do
    test "caps the recent signals at 25 and counts every message" do
      lp =
        Enum.reduce(1..30, LearningProfile.new(), fn n, acc ->
          LearningProfile.fold_chat(acc, %{
            "type_cues" => ["visual_spatial"],
            "concepts" => [],
            "n" => n
          })
        end)

      assert length(lp.chat_signals) == 25
      assert hd(lp.chat_signals)["n"] == 6
      assert List.last(lp.chat_signals)["n"] == 30
      assert lp.source_counts["dot_chat"] == 30
    end

    test "type cues accumulate with a gentle decay and ignore unknown ids" do
      lp =
        LearningProfile.new()
        |> LearningProfile.fold_chat(%{"type_cues" => ["worked_example", "bogus"]})
        |> LearningProfile.fold_chat(%{"type_cues" => ["worked_example"]})

      assert_in_delta lp.type_cues["worked_example"], 1.97, 0.001
      refute Map.has_key?(lp.type_cues, "bogus")
    end

    test "struggles are counted per concept and a mastery cue lowers them" do
      lp =
        LearningProfile.new()
        |> LearningProfile.fold_chat(%{"struggle" => true, "concepts" => ["bank_aldol"]})
        |> LearningProfile.fold_chat(%{"struggle" => true, "concepts" => ["bank_aldol"]})

      assert lp.chat_struggles == %{"bank_aldol" => 2}

      lp = LearningProfile.fold_chat(lp, %{"mastery" => true, "concepts" => ["bank_aldol"]})
      assert lp.chat_struggles == %{"bank_aldol" => 1}

      lp = LearningProfile.fold_chat(lp, %{"mastery" => true, "concepts" => ["bank_aldol"]})
      assert lp.chat_struggles == %{}
    end

    test "Profile.record_chat nudges a seen concept gently without erasing real mastery" do
      base =
        Enum.reduce(1..6, Profile.new(), fn _, acc -> answer(acc, "bank_aldol", true) end)

      before = Mastery.mean(base.concepts["bank_aldol"])

      struggled =
        Enum.reduce(1..10, base, fn _, acc ->
          Profile.record_chat(acc, %{"struggle" => true, "concepts" => ["bank_aldol"]})
        end)

      after_mean = Mastery.mean(struggled.concepts["bank_aldol"])

      assert after_mean < before
      # four capped nudges of a quarter answer each: still clearly mastered
      assert after_mean > 0.7
      assert struggled.concepts["bank_aldol"].seen == 6
      assert Profile.learning(struggled).chat_struggles["bank_aldol"] == 10
    end

    test "Profile.record_chat does not invent mastery for a concept never answered" do
      profile =
        Profile.record_chat(Profile.new(), %{"struggle" => true, "concepts" => ["bank_michael"]})

      refute Map.has_key?(profile.concepts, "bank_michael")
      assert Profile.learning(profile).chat_struggles == %{"bank_michael" => 1}
      assert Profile.learning(profile).source_counts["dot_chat"] == 1
    end
  end

  describe "ingested attempts" do
    test "marks keys once, never twice" do
      lp =
        LearningProfile.new()
        |> LearningProfile.mark_ingested(["aa:1", "aa:2"])
        |> LearningProfile.mark_ingested(["aa:2", "aa:3"])

      assert lp.ingested_attempt_ids == ["aa:1", "aa:2", "aa:3"]
      assert LearningProfile.ingested?(lp, "aa:2")
      refute LearningProfile.ingested?(lp, "aa:9")
    end

    test "is capped so the row cannot grow without bound" do
      keys = for n <- 1..2100, do: "aa:#{n}"
      lp = LearningProfile.mark_ingested(LearningProfile.new(), keys)

      assert length(lp.ingested_attempt_ids) == 2000
      assert List.last(lp.ingested_attempt_ids) == "aa:2100"
    end
  end

  describe "override" do
    test "a custom choice takes effect while the AI read keeps updating underneath" do
      profile =
        Enum.reduce(1..4, Profile.new(), fn _, acc ->
          answer(acc, "bank_a", true, %{learning_types: ["visual_spatial"]})
        end)

      lp = Profile.learning(profile)
      assert lp.primary_type == "visual_spatial"
      assert %{primary: "visual_spatial", mode: :auto} = LearningProfile.effective(lp)

      {:ok, lp} =
        LearningProfile.set_override(lp, "worked_example", ["rule_theory", "worked_example"])

      assert lp.classification_source == "override"

      assert %{primary: "worked_example", secondary: ["rule_theory"], mode: :custom} =
               LearningProfile.effective(lp)

      # evidence keeps being collected, and the AI detection under it keeps moving
      profile = %{profile | learning_profile: lp}

      profile =
        Enum.reduce(1..4, profile, fn _, acc ->
          answer(acc, "bank_a", true, %{learning_types: ["error_spotter"]})
        end)

      lp = Profile.learning(profile)

      assert lp.affinities["error_spotter"]["total"] == 4
      assert lp.classification_source == "override"
      assert %{primary: "worked_example", mode: :custom} = LearningProfile.effective(lp)
      assert lp.primary_type in ["visual_spatial", "error_spotter"]
    end

    test "clearing returns to auto-detect and restores the AI source" do
      {:ok, lp} = LearningProfile.set_override(LearningProfile.new(), "rule_theory", [])
      lp = LearningProfile.clear_override(lp)

      assert lp.override["mode"] == "auto"
      assert lp.classification_source == "heuristic"
      refute LearningProfile.custom?(lp)
    end

    test "rejects unknown ids and caps secondary at two without the primary" do
      assert {:error, :invalid_type} =
               LearningProfile.set_override(LearningProfile.new(), "nope", [])

      assert {:error, :invalid_type} =
               LearningProfile.set_override(LearningProfile.new(), "rule_theory", ["nope"])

      {:ok, lp} =
        LearningProfile.set_override(LearningProfile.new(), "rule_theory", [
          "rule_theory",
          "worked_example",
          "visual_spatial",
          "error_spotter"
        ])

      assert lp.override["secondary"] == ["worked_example", "visual_spatial"]
    end

    test "survives a round trip" do
      {:ok, lp} =
        LearningProfile.set_override(LearningProfile.new(), "rule_theory", ["worked_example"])

      assert lp |> LearningProfile.to_map() |> LearningProfile.from_map() == lp
    end
  end
end
