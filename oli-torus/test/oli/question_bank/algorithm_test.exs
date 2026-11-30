defmodule Oli.QuestionBank.AlgorithmTest do
  use ExUnit.Case, async: true

  alias Oli.QuestionBank.{Mastery, Profile, Selector, Strategy, Style}

  @now ~U[2026-11-29 12:00:00Z]

  defp seeded_rand(seed) do
    :rand.seed(:exsss, {seed, seed, seed})
    &:rand.uniform/0
  end

  describe "Mastery" do
    test "starts at 0.5 and moves with answers" do
      m = Mastery.new()
      assert_in_delta Mastery.mean(m), 0.5, 1.0e-9

      right = Enum.reduce(1..5, m, fn _, acc -> Mastery.update(acc, true, @now) end)
      wrong = Enum.reduce(1..5, m, fn _, acc -> Mastery.update(acc, false, @now) end)

      assert Mastery.mean(right) > 0.7
      assert Mastery.mean(wrong) < 0.3
    end

    test "uncertainty shrinks as evidence accumulates" do
      m = Mastery.new()
      many = Enum.reduce(1..8, m, fn _, acc -> Mastery.update(acc, true, @now) end)
      assert Mastery.uncertainty(many) < Mastery.uncertainty(m)
    end

    test "recent answers outweigh old ones" do
      m = Enum.reduce(1..6, Mastery.new(), fn _, acc -> Mastery.update(acc, false, @now) end)
      recovered = Enum.reduce(1..6, m, fn _, acc -> Mastery.update(acc, true, @now) end)
      assert Mastery.mean(recovered) > 0.6
    end

    test "review interval grows on a streak and resets on a miss" do
      m1 = Mastery.update(Mastery.new(), true, @now)
      m3 = m1 |> Mastery.update(true, @now) |> Mastery.update(true, @now)

      assert DateTime.diff(m3.next_review_at, @now, :day) >
               DateTime.diff(m1.next_review_at, @now, :day)

      missed = Mastery.update(m3, false, @now)
      assert DateTime.diff(missed.next_review_at, @now, :day) == Mastery.interval_days(0)
    end

    test "due?/2 only for seen concepts whose time has come" do
      refute Mastery.due?(Mastery.new(), @now)
      m = Mastery.update(Mastery.new(), true, @now)
      refute Mastery.due?(m, @now)
      assert Mastery.due?(m, DateTime.add(@now, 3 * 86_400))
    end

    test "from_prior seeds an estimate that real answers outweigh" do
      m = Mastery.from_prior(0.9)
      assert Mastery.mean(m) > 0.6
      m = Enum.reduce(1..4, m, fn _, acc -> Mastery.update(acc, false, @now) end)
      assert Mastery.mean(m) < 0.45
    end

    test "round-trips through a map" do
      m = Mastery.update(Mastery.new(), true, @now)
      assert Mastery.from_map(Mastery.to_map(m)) == m
      assert Mastery.from_map(%{}) == Mastery.new()
    end
  end

  describe "Style" do
    test "needs data before it says anything" do
      assert Style.summary(Style.new()) == %{}
    end

    test "detects hint reliance, pace and kind strengths" do
      s =
        Enum.reduce(1..8, Style.new(), fn i, acc ->
          Style.update(acc, %{
            correct: rem(i, 2) == 0,
            hints_used: 1,
            seconds: 20,
            kind: if(rem(i, 2) == 0, do: "mechanism", else: "synthesis")
          })
        end)

      sum = Style.summary(s)
      assert sum.needs_hints
      assert sum.pace == :fast
      assert sum.strongest_kind == "mechanism"
      assert sum.weakest_kind == "synthesis"
    end

    test "reading_helps compares accuracy after reading vs not" do
      s =
        Enum.reduce(1..8, Style.new(), fn i, acc ->
          read? = i <= 4
          Style.update(acc, %{correct: read?, read_first: read?})
        end)

      assert Style.summary(s).reading_helps == true
    end

    test "round-trips through a map" do
      s = Style.update(Style.new(), %{correct: true, kind: "mc", seconds: 30, hints_used: 0})
      assert Style.from_map(Style.to_map(s)) == s
    end
  end

  describe "Strategy" do
    test "untried values are explored before the loop settles" do
      s = Strategy.new()
      assert Strategy.score(s, :review_ratio, 0.4) > 0.0

      # No exploration (rand never below epsilon): every untried arm ties, so
      # the held default stays.
      s2 = Strategy.choose(s, rand: fn -> 0.99 end)
      assert Strategy.knobs(s2) == Strategy.knobs(s)
    end

    test "credits reward to the knobs used and then prefers the winner" do
      s = Strategy.new()
      # Unit 1 used the defaults and went badly.
      s = Strategy.record(s, 1, -0.1)
      # A different review ratio worked well.
      better = %{Strategy.knobs(s) | review_ratio: 0.4}
      s = Strategy.record(s, 2, 0.5, better)

      chosen = Strategy.choose(s, rand: fn -> 0.99 end)
      assert Strategy.knobs(chosen).review_ratio == 0.4
    end

    test "epsilon exploration can pick a different value" do
      s = Strategy.new()
      # rand() < epsilon always explores; index 0.0 picks each knob's first option.
      chosen = Strategy.choose(s, rand: fn -> 0.0 end)
      assert Strategy.knobs(chosen).review_ratio == 0.1
    end

    test "round-trips through a map and keeps the log bounded" do
      s = Enum.reduce(1..60, Strategy.new(), fn u, acc -> Strategy.record(acc, u, 0.1) end)
      assert length(s.log) == 50
      assert Strategy.from_map(Strategy.to_map(s)) |> Strategy.knobs() == Strategy.knobs(s)
    end
  end

  describe "Selector.diagnostic/2" do
    setup do
      cands =
        for c <- ~w(a b c d), i <- 1..3 do
          %{id: "#{c}#{i}", concept: c, kind: Enum.at(~w(mc draw mech), rem(i, 3))}
        end

      {:ok, cands: cands}
    end

    test "covers every concept before repeating one", %{cands: cands} do
      set = Selector.diagnostic(cands, n: 4, rand: seeded_rand(1))
      assert set |> Enum.map(& &1.concept) |> Enum.sort() == ~w(a b c d)
    end

    test "fills to n with distinct questions", %{cands: cands} do
      set = Selector.diagnostic(cands, n: 10, rand: seeded_rand(2))
      assert length(set) == 10
      assert length(Enum.uniq_by(set, & &1.id)) == 10
    end

    test "never returns more than exist", %{cands: cands} do
      assert length(Selector.diagnostic(cands, n: 99, rand: seeded_rand(3))) == 12
    end

    test "starts with concepts that look weak from earlier units", %{cands: cands} do
      weak = Enum.reduce(1..5, Mastery.new(), fn _, m -> Mastery.update(m, false, @now) end)
      set = Selector.diagnostic(cands, n: 2, concepts: %{"c" => weak}, rand: seeded_rand(4))
      assert "c" in Enum.map(set, & &1.concept)
    end
  end

  describe "Selector.next_set/2" do
    setup do
      cands =
        for c <- ~w(weak mid strong), i <- 1..6, do: %{id: "#{c}#{i}", concept: c, kind: "mc"}

      weak = Enum.reduce(1..5, Mastery.new(), fn _, m -> Mastery.update(m, false, @now) end)
      strong = Enum.reduce(1..6, Mastery.new(), fn _, m -> Mastery.update(m, true, @now) end)

      {:ok, cands: cands, concepts: %{"weak" => weak, "strong" => strong}}
    end

    test "serves weak concepts more than strong ones", %{cands: cands, concepts: concepts} do
      counts =
        for seed <- 1..40, reduce: %{} do
          acc ->
            Selector.next_set(cands,
              n: 5,
              concepts: concepts,
              now: @now,
              rand: seeded_rand(seed)
            )
            |> Enum.reduce(acc, fn q, a -> Map.update(a, q.concept, 1, &(&1 + 1)) end)
        end

      assert counts["weak"] > Map.get(counts, "strong", 0)
    end

    test "re-checks strong concepts once they are due, in proportion to review_ratio",
         %{cands: cands, concepts: concepts} do
      later = DateTime.add(@now, 40 * 86_400)

      set =
        Selector.next_set(cands,
          n: 8,
          concepts: concepts,
          now: later,
          knobs: %{review_ratio: 0.4, difficulty_target: 0.7},
          rand: seeded_rand(7)
        )

      assert Enum.count(set, &(&1.concept == "strong")) == round(8 * 0.4)
    end

    test "does not re-check strong concepts before they are due", %{
      cands: cands,
      concepts: concepts
    } do
      set = Selector.next_set(cands, n: 5, concepts: concepts, now: @now, rand: seeded_rand(8))
      refute Enum.any?(set, &(&1.concept == "strong"))
    end

    test "avoids recent questions and never duplicates", %{cands: cands, concepts: concepts} do
      recent = for i <- 1..6, do: "weak#{i}"

      set =
        Selector.next_set(cands,
          n: 5,
          concepts: concepts,
          now: @now,
          recent_ids: recent,
          rand: seeded_rand(9)
        )

      assert length(Enum.uniq_by(set, & &1.id)) == length(set)
      refute Enum.any?(set, &(&1.id in recent))
    end

    test "returns what exists when the pool is small" do
      assert length(Selector.next_set([%{id: 1, concept: "x"}], n: 5)) == 1
      assert Selector.next_set([], n: 5) == []
    end
  end

  describe "Profile" do
    test "records answers into mastery and style" do
      p =
        Profile.new()
        |> Profile.record_response(
          %{concept: "aldol", correct: true, kind: "mc", seconds: 30},
          @now
        )
        |> Profile.record_response(%{concept: "aldol", correct: false, kind: "mc"}, @now)

      assert p.answered == 2
      assert p.concepts["aldol"].seen == 2
      assert p.style.samples == 2
    end

    test "seed only fills concepts not yet answered" do
      p =
        Profile.new()
        |> Profile.record_response(%{concept: "a", correct: false}, @now)
        |> Profile.seed(%{"a" => 0.99, "b" => 0.9})

      assert Mastery.mean(p.concepts["a"]) < 0.5
      assert Mastery.mean(p.concepts["b"]) > 0.6
    end

    test "the loop: unit gain is credited to the knobs the unit used, once" do
      p = Profile.new() |> Profile.begin_unit(1, rand: fn -> 0.99 end)
      used = Strategy.knobs(p.strategy)

      p = p |> Profile.set_diagnostic(1, 0.4) |> Profile.finish_unit(1, 0.9)
      assert_in_delta p.unit_history["1"]["gain"], 0.5, 1.0e-9
      assert Strategy.score(p.strategy, :review_ratio, used.review_ratio) == 0.5

      again = Profile.finish_unit(p, 1, 0.9)
      assert again.strategy == p.strategy
    end

    test "begin_unit is idempotent per unit" do
      p = Profile.new() |> Profile.begin_unit(2, rand: fn -> 0.0 end)
      assert Profile.begin_unit(p, 2, rand: fn -> 0.5 end) == p
    end

    test "round-trips through JSON" do
      p =
        Profile.new()
        |> Profile.begin_unit(1, rand: fn -> 0.99 end)
        |> Profile.record_response(
          %{concept: "aldol", correct: true, kind: "mc", seconds: 40},
          @now
        )
        |> Profile.set_diagnostic(1, 0.5)
        |> Profile.finish_unit(1, 0.8)

      json = p |> Profile.to_map() |> Jason.encode!() |> Jason.decode!()
      assert Profile.from_map(json) == p
      assert %Profile{} = Profile.from_map(nil)
    end
  end
end
