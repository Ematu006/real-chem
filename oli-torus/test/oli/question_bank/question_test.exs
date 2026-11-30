defmodule Oli.QuestionBank.QuestionTest do
  use ExUnit.Case, async: true

  alias Oli.QuestionBank.Question
  alias Oli.Resources.{Legacy, Revision}

  # Shape produced by question-banks/toruspack.py `mc_activity`.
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
          "id" => "qbd9321A",
          "content" => [
            %{"type" => "p", "id" => "c1", "children" => [%{"text" => "Methyl benzoate"}]}
          ]
        },
        %{
          "id" => "qbd9321B",
          "content" => [
            %{"type" => "p", "id" => "c2", "children" => [%{"text" => "Benzoic acid"}]}
          ]
        }
      ],
      "authoring" => %{
        "parts" => [
          %{
            "id" => "1",
            "responses" => [
              %{
                "id" => "r1",
                "rule" => "input like {qbd9321A}",
                "score" => 1,
                "correct" => true,
                "feedback" => %{
                  "id" => "f1",
                  "content" => [
                    %{
                      "type" => "p",
                      "id" => "v",
                      "children" => [%{"text" => "Correct.", "strong" => true}]
                    },
                    %{
                      "type" => "p",
                      "id" => "e",
                      "children" => [%{"text" => "By transesterification."}]
                    }
                  ]
                }
              },
              %{
                "id" => "r2",
                "rule" => "input like {.*}",
                "score" => 0,
                "feedback" => %{"id" => "f2", "content" => []}
              }
            ]
          }
        ]
      }
    }
  end

  @map %{
    "units" => %{"1" => "Carboxylic Acids"},
    "questions" => %{"qb:bank_x:q" => %{"unit" => 1, "concept" => "bank_x", "kind" => "concept"}}
  }

  defp revision(key), do: %Revision{resource_id: 42, legacy: %Legacy{id: key}, content: model()}

  test "parses a synced multiple-choice activity" do
    q = Question.from_revision(revision("qb:bank_x:q"), @map)

    assert %Question{
             id: "qb:bank_x:q",
             resource_id: 42,
             concept: "bank_x",
             unit: "1",
             kind: "concept"
           } = q

    assert q.correct_choice == "qbd9321A"
    assert Enum.map(q.choices, & &1.id) == ["qbd9321A", "qbd9321B"]
  end

  test "the shared explanation drops the leading Correct. verdict" do
    q = Question.from_revision(revision("qb:bank_x:q"), @map)
    assert [%{"children" => [%{"text" => "By transesterification."}]}] = q.feedback
  end

  test "scores choices" do
    q = Question.from_revision(revision("qb:bank_x:q"), @map)
    assert Question.correct?(q, "qbd9321A")
    refute Question.correct?(q, "qbd9321B")
  end

  test "ignores activities that are not mapped Question Bank questions" do
    assert Question.from_revision(revision("qb:bank_x:unknown"), @map) == nil

    assert Question.from_revision(%Revision{resource_id: 1, legacy: nil, content: model()}, @map) ==
             nil
  end

  test "ignores a mapped activity whose model has no correct response" do
    bad = put_in(model(), ["authoring", "parts", Access.at(0), "responses"], [])
    rev = %Revision{resource_id: 42, legacy: %Legacy{id: "qb:bank_x:q"}, content: bad}
    assert Question.from_revision(rev, @map) == nil
  end

  @tag :uses_priv
  test "the generated question map is well formed" do
    map = Question.question_map()
    assert map_size(map["questions"]) > 0

    for {key, meta} <- map["questions"] do
      assert String.starts_with?(key, "qb:")
      assert is_integer(meta["unit"]) and meta["unit"] in 1..7
      assert is_binary(meta["concept"])
    end
  end
end
