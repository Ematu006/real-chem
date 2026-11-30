defmodule Oli.QuestionBank.QuestionVariantsTest do
  use ExUnit.Case, async: true

  alias Oli.QuestionBank.{LearningTypes, Question}
  alias Oli.Resources.{Legacy, Revision}

  @units ~w(1 2 3 4 5 6 7)

  defp variants, do: Question.variant_questions()

  defp canvas_question(id, unit \\ "1") do
    %Question{
      id: id,
      resource_id: 1,
      concept: "bank_x",
      unit: unit,
      kind: "concept",
      stem: [],
      choices: [%{id: "a", content: []}, %{id: "b", content: []}],
      correct_choice: "a",
      feedback: []
    }
  end

  defp model do
    %{
      "stem" => %{
        "id" => "s",
        "content" => [
          %{"type" => "p", "id" => "p1", "children" => [%{"text" => "Major product?"}]}
        ]
      },
      "choices" => [
        %{
          "id" => "c1",
          "content" => [%{"type" => "p", "id" => "x1", "children" => [%{"text" => "A"}]}]
        },
        %{
          "id" => "c2",
          "content" => [%{"type" => "p", "id" => "x2", "children" => [%{"text" => "B"}]}]
        }
      ],
      "authoring" => %{
        "parts" => [
          %{
            "id" => "1",
            "responses" => [
              %{
                "id" => "r1",
                "rule" => "input like {c1}",
                "score" => 1,
                "correct" => true,
                "feedback" => %{
                  "id" => "f1",
                  "content" => [
                    %{"type" => "p", "id" => "v", "children" => [%{"text" => "Correct."}]},
                    %{"type" => "p", "id" => "e", "children" => [%{"text" => "Because."}]}
                  ]
                }
              }
            ]
          }
        ]
      }
    }
  end

  defp revision(key), do: %Revision{resource_id: 7, legacy: %Legacy{id: key}, content: model()}

  describe "the %Question{} struct" do
    test "has learning-type defaults" do
      q = %Question{}
      assert q.learning_types == []
      assert q.primary_learning_type == nil
      assert q.hints == []
      assert q.source == :canvas
    end
  end

  describe "from_revision/2 learning types" do
    test "uses the tags from the question map" do
      map = %{
        "questions" => %{
          "qb:bank_x:q" => %{
            "unit" => 2,
            "concept" => "bank_x",
            "kind" => "concept",
            "primary_learning_type" => "error_spotter",
            "learning_types" => ["error_spotter", "rule_theory"]
          }
        }
      }

      q = Question.from_revision(revision("qb:bank_x:q"), map)
      assert q.primary_learning_type == "error_spotter"
      assert q.learning_types == ["error_spotter", "rule_theory"]
      assert q.source == :canvas
      assert q.hints == []
    end

    test "infers from the kind when the entry has no tags" do
      map = %{
        "questions" => %{"qb:bank_x:q" => %{"unit" => 1, "concept" => "c", "kind" => "mechanism"}}
      }

      q = Question.from_revision(revision("qb:bank_x:q"), map)
      assert q.primary_learning_type == "arrow_mechanism"
      assert q.learning_types == ["arrow_mechanism", "scaffolded_steps"]
    end

    test "ignores invalid tags and falls back to the kind" do
      map = %{
        "questions" => %{
          "qb:bank_x:q" => %{
            "unit" => 1,
            "concept" => "c",
            "kind" => "exam",
            "primary_learning_type" => "bogus",
            "learning_types" => ["bogus", 3]
          }
        }
      }

      q = Question.from_revision(revision("qb:bank_x:q"), map)
      assert q.primary_learning_type == "exam_application"
      assert q.learning_types == ["exam_application", "pattern_recognition"]
    end

    test "keeps the primary type first even if the list omits it" do
      meta = %{"primary_learning_type" => "rule_theory", "learning_types" => ["worked_example"]}

      assert Question.learning_types_for(meta) ==
               {"rule_theory", ["rule_theory", "worked_example"]}

      assert Question.learning_types_for(%{"learning_types" => ["worked_example", "rule_theory"]}) ==
               {"worked_example", ["worked_example", "rule_theory"]}

      assert Question.learning_types_for(%{"kind" => "weird"}) == {"rule_theory", ["rule_theory"]}
    end

    test "candidate/1 carries the learning types" do
      q = %{
        canvas_question("qb:bank_x:q")
        | learning_types: ["rule_theory"],
          primary_learning_type: "rule_theory"
      }

      assert %{
               id: "qb:bank_x:q",
               concept: "bank_x",
               kind: "concept",
               unit: "1",
               learning_types: ["rule_theory"],
               primary_learning_type: "rule_theory"
             } = Question.candidate(q)
    end
  end

  describe "the generated question map" do
    test "tags all 199 Canvas questions with valid learning types" do
      canvas =
        for {key, %{"source" => "canvas"} = meta} <- Question.question_map()["questions"],
            do: {key, meta}

      assert length(canvas) == 199

      for {key, meta} <- canvas do
        assert LearningTypes.valid?(meta["primary_learning_type"]), key
        types = meta["learning_types"]
        assert is_list(types) and length(types) in 1..2, key
        assert Enum.all?(types, &LearningTypes.valid?/1), key
        assert hd(types) == meta["primary_learning_type"], key
        assert is_integer(meta["unit"]) and is_binary(meta["concept"]), key
        assert meta["kind"] in ~w(mechanism synthesis exam concept), key
      end
    end

    test "lists every variant with matching tags" do
      map = Question.question_map()["questions"]

      for v <- variants() do
        meta = map[v.id]
        assert meta, "#{v.id} is missing from the question map"
        assert meta["source"] == "learning_type_variant"
        assert to_string(meta["unit"]) == v.unit
        assert meta["concept"] == v.concept
        assert meta["kind"] == v.kind
        assert meta["primary_learning_type"] == v.primary_learning_type
        assert meta["learning_types"] == v.learning_types
      end
    end
  end

  describe "variant_questions/0" do
    test "loads at least 100 variants, cached" do
      assert length(variants()) >= 100
      assert variants() == variants()
    end

    test "ids are unique and follow qb:lt:u<unit>:<concept>:<type>:<slug>" do
      ids = Enum.map(variants(), & &1.id)
      assert ids == Enum.uniq(ids)

      for v <- variants() do
        assert [_, "lt", "u" <> unit, concept, type, slug] = String.split(v.id, ":", parts: 6)
        assert unit == v.unit
        assert concept == v.concept
        assert type == v.primary_learning_type
        assert slug =~ ~r/^[a-z0-9-]+$/
      end
    end

    test "are well-formed questions" do
      for v <- variants() do
        assert %Question{source: :learning_type_variant, resource_id: nil} = v
        assert v.unit in @units
        assert v.kind in ~w(mechanism synthesis exam concept)
        assert LearningTypes.valid?(v.primary_learning_type)
        assert length(v.learning_types) in 1..2
        assert hd(v.learning_types) == v.primary_learning_type
        assert Enum.all?(v.learning_types, &LearningTypes.valid?/1)

        assert [_ | _] = v.stem
        assert [_ | _] = v.feedback
        assert Enum.map(v.choices, & &1.id) == ["a", "b", "c", "d"]
        assert Enum.all?(v.choices, &(&1.content != []))
        assert v.correct_choice in ["a", "b", "c", "d"]
        assert length(v.hints) in 1..2
        assert Enum.all?(v.hints, &(is_binary(&1) and String.trim(&1) != ""))
      end
    end

    test "every variant concept belongs to its unit in the question map" do
      for v <- variants() do
        assert v.concept in Question.concepts_for_unit(v.unit), v.id
      end
    end

    test "cover every unit and every learning type" do
      cells = variants() |> Enum.map(&{&1.unit, &1.primary_learning_type}) |> MapSet.new()

      for unit <- @units, type <- LearningTypes.ids() do
        assert MapSet.member?(cells, {unit, type}), "no variant for unit #{unit} x #{type}"
      end

      assert MapSet.size(cells) == 70
    end

    test "variants are scored like any question" do
      v = hd(variants())
      assert Question.correct?(v, v.correct_choice)
      refute Question.correct?(v, "z")
    end

    test "choice text is renderable Slate content" do
      for v <- variants(), choice <- v.choices, node <- choice.content do
        assert %{"type" => "p", "id" => id, "children" => [_ | _]} = node
        assert is_binary(id)
      end
    end
  end

  describe "merge_with_variants/1" do
    test "adds the variants after the Canvas questions" do
      canvas = [canvas_question("qb:bank_x:a"), canvas_question("qb:bank_x:b", "2")]
      merged = Question.merge_with_variants(canvas)

      assert Enum.take(merged, 2) == canvas
      assert length(merged) == 2 + length(variants())
      assert merged |> Enum.map(& &1.id) |> Enum.uniq() |> length() == length(merged)
    end

    test "a Canvas question wins when it has a variant's id" do
      v = hd(variants())
      canvas = %{canvas_question(v.id, v.unit) | resource_id: 99}

      merged = Question.merge_with_variants([canvas])
      assert length(merged) == length(variants())
      assert Enum.find(merged, &(&1.id == v.id)).resource_id == 99
    end

    test "is idempotent" do
      once = Question.merge_with_variants([canvas_question("qb:bank_x:a")])
      assert Question.merge_with_variants(once) == once
    end

    test "leaves a section without Canvas questions empty" do
      assert Question.merge_with_variants([]) == []
      assert Question.merge_with_variants(%{}) == %{}
    end

    test "merges a map of unit => questions and regroups by unit" do
      by_unit = %{
        "1" => [canvas_question("qb:bank_x:a")],
        "3" => [canvas_question("qb:bank_x:c", "3")]
      }

      merged = Question.merge_with_variants(by_unit)

      assert Enum.sort(Map.keys(merged)) == @units
      assert hd(merged["1"]).id == "qb:bank_x:a"
      assert Enum.all?(merged["3"], &(&1.unit == "3"))

      for unit <- @units do
        assert Enum.all?(merged[unit], &(&1.unit == unit))
      end

      total = merged |> Map.values() |> List.flatten() |> length()
      assert total == 2 + length(variants())
    end
  end
end
