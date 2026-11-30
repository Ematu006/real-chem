defmodule Oli.QuestionBank.LearningTypesTest do
  use ExUnit.Case, async: true

  alias Oli.QuestionBank.LearningTypes

  @ids ~w(visual_spatial arrow_mechanism worked_example analogy_intuition error_spotter
          scaffolded_steps pattern_recognition synthesis_strategist rule_theory exam_application)

  describe "ids/0 and all/0" do
    test "are the ten canonical ids, in order" do
      assert LearningTypes.ids() == @ids
      assert Enum.map(LearningTypes.all(), & &1.id) == @ids
    end

    test "every type has the full set of fields" do
      for type <- LearningTypes.all() do
        assert Enum.sort(Map.keys(type)) ==
                 Enum.sort(
                   ~w(id label short_label description question_cue tutoring_guidance default_kinds)a
                 )

        for field <- ~w(label short_label description question_cue tutoring_guidance)a do
          assert is_binary(type[field]) and String.trim(type[field]) != "",
                 "#{type.id} has an empty #{field}"
        end

        assert is_list(type.default_kinds)
        assert Enum.all?(type.default_kinds, &(&1 in ~w(mechanism synthesis exam concept)))
      end
    end

    test "labels and short labels are unique" do
      all = LearningTypes.all()
      assert all |> Enum.map(& &1.label) |> Enum.uniq() |> length() == 10
      assert all |> Enum.map(& &1.short_label) |> Enum.uniq() |> length() == 10
    end

    test "carry the agreed display names" do
      assert LearningTypes.label("visual_spatial") == "Visual & Spatial Mapper"
      assert LearningTypes.label("arrow_mechanism") == "Arrow-Pushing Mechanist"
      assert LearningTypes.label("worked_example") == "Worked-Example Learner"
      assert LearningTypes.label("analogy_intuition") == "Analogy & Intuition Thinker"
      assert LearningTypes.label("error_spotter") == "Error-Spotter & Contrastive"
      assert LearningTypes.label("scaffolded_steps") == "Step-by-Step Scaffolder"
      assert LearningTypes.label("pattern_recognition") == "Pattern & Reagent Matcher"
      assert LearningTypes.label("synthesis_strategist") == "Retrosynthesis Strategist"
      assert LearningTypes.label("rule_theory") == "First-Principles & Rule Analyst"
      assert LearningTypes.label("exam_application") == "Exam-Style Integrator"
    end
  end

  describe "lookups" do
    test "get/1 and valid?/1" do
      assert %{id: "rule_theory", label: "First-Principles & Rule Analyst"} =
               LearningTypes.get("rule_theory")

      assert LearningTypes.get("nope") == nil
      assert LearningTypes.get(nil) == nil
      assert LearningTypes.get(:rule_theory) == nil

      for id <- @ids, do: assert(LearningTypes.valid?(id))
      refute LearningTypes.valid?("mechanism")
      refute LearningTypes.valid?(nil)
      refute LearningTypes.valid?(:visual_spatial)
    end

    test "label/1, description/1 and tutoring_guidance/1" do
      for id <- @ids do
        assert is_binary(LearningTypes.label(id))
        assert is_binary(LearningTypes.description(id))
        assert is_binary(LearningTypes.tutoring_guidance(id))
      end

      assert LearningTypes.label("nope") == nil
      assert LearningTypes.description(nil) == nil
      assert LearningTypes.tutoring_guidance("nope") == nil
    end

    test "tutoring guidance is specific to the type" do
      guidance = Enum.map(@ids, &LearningTypes.tutoring_guidance/1)
      assert guidance |> Enum.uniq() |> length() == 10
      assert LearningTypes.tutoring_guidance("arrow_mechanism") =~ "arrow"
      assert LearningTypes.tutoring_guidance("visual_spatial") =~ "shape"
    end
  end

  describe "infer_from_kind/1" do
    test "maps the legacy kinds to learning types, primary first" do
      assert LearningTypes.infer_from_kind("mechanism") == ["arrow_mechanism", "scaffolded_steps"]

      assert LearningTypes.infer_from_kind("synthesis") ==
               ["synthesis_strategist", "pattern_recognition"]

      assert LearningTypes.infer_from_kind("exam") == ["exam_application", "pattern_recognition"]
      assert LearningTypes.infer_from_kind("concept") == ["rule_theory", "analogy_intuition"]
    end

    test "falls back to rule_theory for unknown or missing kinds" do
      assert LearningTypes.infer_from_kind("other") == ["rule_theory"]
      assert LearningTypes.infer_from_kind(nil) == ["rule_theory"]
      assert LearningTypes.infer_from_kind(:mechanism) == ["rule_theory"]
    end

    test "only returns valid, distinct ids and agrees with default_kinds" do
      for kind <- ~w(mechanism synthesis exam concept) do
        [primary | _] = types = LearningTypes.infer_from_kind(kind)
        assert Enum.all?(types, &LearningTypes.valid?/1)
        assert types == Enum.uniq(types)
        assert kind in LearningTypes.get(primary).default_kinds
        assert LearningTypes.primary_from_kind(kind) == primary
      end
    end

    test "is deterministic" do
      assert LearningTypes.infer_from_kind("exam") == LearningTypes.infer_from_kind("exam")
    end
  end

  describe "normalize/1" do
    test "keeps valid distinct ids in order, at most two" do
      assert LearningTypes.normalize(["rule_theory", "error_spotter"]) ==
               ["rule_theory", "error_spotter"]

      assert LearningTypes.normalize(["rule_theory", "rule_theory"]) == ["rule_theory"]
      assert LearningTypes.normalize(["bogus", "worked_example"]) == ["worked_example"]
      assert LearningTypes.normalize(@ids) == ["visual_spatial", "arrow_mechanism"]
      assert LearningTypes.normalize(nil) == []
      assert LearningTypes.normalize("rule_theory") == []
    end
  end
end
