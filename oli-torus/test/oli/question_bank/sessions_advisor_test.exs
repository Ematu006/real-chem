defmodule Oli.QuestionBank.SessionsAdvisorTest do
  use ExUnit.Case, async: true

  alias Oli.QuestionBank.Advisor.Heuristic
  alias Oli.QuestionBank.{Mastery, Profile, Question, Sessions}

  @now ~U[2026-11-29 12:00:00Z]

  describe "Sessions" do
    defp session(unit, pos, queue \\ ["q1", "q2", "q3"]),
      do: %{"unit" => unit, "phase" => "diagnostic", "queue" => queue, "pos" => pos}

    test "an empty or missing value has no sessions" do
      assert Sessions.get(nil, "1") == %{}
      assert Sessions.get(%{}, nil) == %{}
      assert Sessions.in_progress_units(nil) == []
    end

    test "each unit keeps its own session" do
      raw =
        nil
        |> Sessions.put("1", session("1", 1))
        |> Sessions.put("2", session("2", 0))

      assert Sessions.get(raw, "1")["pos"] == 1
      assert Sessions.get(raw, "2")["pos"] == 0
    end

    test "opening another unit does not wipe the first unit's progress" do
      raw = Sessions.put(nil, "1", session("1", 2))
      raw = Sessions.put(raw, "2", session("2", 0))

      assert Sessions.get(raw, "1") == session("1", 2)
    end

    test "nil means the unit worked on most recently" do
      raw = nil |> Sessions.put("1", session("1", 1)) |> Sessions.put("3", session("3", 0))
      assert Sessions.get(raw, nil)["unit"] == "3"
    end

    test "a unit with no session returns an empty one" do
      assert Sessions.get(Sessions.put(nil, "1", session("1", 1)), "9") == %{}
    end

    test "upgrades the earlier single-session shape" do
      legacy = session("4", 1)
      assert Sessions.get(legacy, "4") == legacy
      assert Sessions.get(legacy, nil) == legacy

      raw = Sessions.put(legacy, "5", session("5", 0))
      assert Sessions.get(raw, "4") == legacy
      assert Sessions.get(raw, "5")["unit"] == "5"
    end

    test "lists only the units with a set in progress" do
      raw =
        nil
        |> Sessions.put("1", session("1", 1))
        |> Sessions.put("2", session("2", 3))

      assert Sessions.in_progress_units(raw) == ["1"]
    end

    test "survives a JSON round trip" do
      raw = Sessions.put(nil, "1", session("1", 1))
      assert raw |> Jason.encode!() |> Jason.decode!() |> Sessions.get("1") == session("1", 1)
    end
  end

  describe "Question.concepts_for_unit/2" do
    @map %{
      "questions" => %{
        "qb:bank_a:q1" => %{"unit" => 1, "concept" => "bank_a"},
        "qb:bank_a:q2" => %{"unit" => 1, "concept" => "bank_a"},
        "qb:bank_b:q1" => %{"unit" => 2, "concept" => "bank_b"}
      }
    }

    test "returns the unit's own concepts" do
      assert Question.concepts_for_unit("1", @map) == MapSet.new(["bank_a"])
      assert Question.concepts_for_unit(2, @map) == MapSet.new(["bank_b"])
      assert Question.concepts_for_unit("9", @map) == MapSet.new()
    end
  end

  describe "Heuristic.recommend/3 is scoped to the unit" do
    defp weak(concept) do
      m = Enum.reduce(1..5, Mastery.new(), fn _, acc -> Mastery.update(acc, false, @now) end)
      {concept, m}
    end

    defp profile_with(concepts), do: %{Profile.new() | concepts: Map.new(concepts)}

    test "names weak concepts from this unit only" do
      profile = profile_with([weak("bank_aldol"), weak("bank_amines")])

      {:ok, text} = Heuristic.recommend(profile, "2", MapSet.new(["bank_aldol"]))

      assert text =~ "aldol"
      refute text =~ "amines"
    end

    test "does not recommend another unit's concepts when none were seen in this one" do
      profile = profile_with([weak("bank_amines")])

      {:ok, text} = Heuristic.recommend(profile, "2", MapSet.new(["bank_aldol"]))

      refute text =~ "amines"
      assert text =~ "Unit 2"
    end

    test "ignores unit concepts the student has not answered yet" do
      profile = profile_with([{"bank_aldol", Mastery.new()}])
      {:ok, text} = Heuristic.recommend(profile, "2", MapSet.new(["bank_aldol"]))
      refute text =~ "Spend the next set"
    end
  end
end
