defmodule Oli.QuestionBank.SimulationTest do
  @moduledoc """
  End-to-end behaviour of the pure algorithm against simulated students: the
  profile should steer practice toward weak concepts and carry from unit to
  unit, and finishing a unit should feed the strategy loop.
  """

  use ExUnit.Case, async: true

  alias Oli.QuestionBank.{Mastery, Profile, Selector, Strategy}

  @now ~U[2026-11-29 12:00:00Z]

  # A student answers correctly with probability `skill[concept]`, and gets a
  # little better each time they see a concept (they are learning).
  defp answer(skill, concept) do
    if :rand.uniform() < Map.fetch!(skill, concept),
      do: {true, bump(skill, concept)},
      else: {false, bump(skill, concept)}
  end

  defp bump(skill, concept), do: Map.update!(skill, concept, &min(&1 + 0.04, 0.97))

  # Big enough that "no repeats" never forces the selector to use every question.
  defp pool(concepts),
    do: for(c <- concepts, i <- 1..30, do: %{id: "#{c}#{i}", concept: c, kind: "mc"})

  # Runs one question set against the profile; returns {profile, skill, picked}.
  defp run_set(profile, skill, queue, now) do
    Enum.reduce(queue, {profile, skill, []}, fn q, {p, s, picked} ->
      {correct, s} = answer(s, q.concept)

      p =
        Profile.record_response(
          p,
          %{concept: q.concept, correct: correct, kind: q.kind, seconds: 30},
          now
        )

      {p, s, [q | picked]}
    end)
  end

  defp run_unit(profile, skill, unit, concepts, now) do
    cands = pool(concepts)
    profile = Profile.begin_unit(profile, unit, rand: &:rand.uniform/0)

    diag = Selector.diagnostic(cands, n: 10, concepts: profile.concepts)
    {profile, skill, _} = run_set(profile, skill, diag, now)
    profile = Profile.set_diagnostic(profile, unit, score(profile, concepts))

    {profile, skill, practice} =
      Enum.reduce(1..4, {profile, skill, []}, fn _, {p, s, acc} ->
        set =
          Selector.next_set(cands,
            n: 5,
            concepts: p.concepts,
            knobs: Strategy.knobs(p.strategy),
            now: now,
            recent_ids: Enum.map(acc, & &1.id)
          )

        {p, s, picked} = run_set(p, s, set, now)
        {p, s, acc ++ Enum.reverse(picked)}
      end)

    recheck = Selector.diagnostic(cands, n: 10, concepts: profile.concepts)
    {profile, skill, _} = run_set(profile, skill, recheck, now)
    profile = Profile.finish_unit(profile, unit, score(profile, concepts))
    {profile, skill, practice}
  end

  defp score(profile, concepts),
    do:
      Enum.sum(for(c <- concepts, do: Mastery.mean(Map.get(profile.concepts, c, Mastery.new())))) /
        length(concepts)

  test "practice leans toward the concept the student is weak on" do
    :rand.seed(:exsss, {11, 22, 33})
    skill = %{"mech" => 0.25, "synth" => 0.9, "naming" => 0.9}

    {_profile, _skill, practice} =
      run_unit(Profile.new(), skill, "1", ~w(mech synth naming), @now)

    # A concept that was never picked simply has a count of 0.
    by_concept =
      Map.merge(%{"synth" => 0, "naming" => 0}, Enum.frequencies_by(practice, & &1.concept))

    assert by_concept["mech"] > by_concept["synth"]
    assert by_concept["mech"] > by_concept["naming"]
  end

  test "finishing a unit closes the loop and the profile carries into the next unit" do
    :rand.seed(:exsss, {5, 6, 7})
    skill = %{"a" => 0.3, "b" => 0.8, "c" => 0.8, "d" => 0.5, "e" => 0.5, "f" => 0.5}

    {p1, skill, _} = run_unit(Profile.new(), skill, "1", ~w(a b c), @now)

    assert is_number(p1.unit_history["1"]["gain"])
    assert [%{"unit" => "1"}] = p1.strategy.log
    # Unit 1 evidence is still in the profile when unit 2 starts...
    assert p1.concepts["a"].seen > 0

    {p2, _skill, _} = run_unit(p1, skill, "2", ~w(d e f), @now)

    assert Map.has_key?(p2.unit_history, "2")
    assert length(p2.strategy.log) == 2
    # ...and is untouched by unit 2's practice.
    assert p2.concepts["a"] == p1.concepts["a"]
  end

  test "a unit-2 diagnostic starts with concepts that build on weak unit-1 concepts" do
    weak = Enum.reduce(1..6, Mastery.new(), fn _, m -> Mastery.update(m, false, @now) end)
    strong = Enum.reduce(1..6, Mastery.new(), fn _, m -> Mastery.update(m, true, @now) end)

    cands = pool(~w(builds_on_weak builds_on_strong))

    set =
      Selector.diagnostic(cands,
        n: 1,
        concepts: %{"a" => weak, "b" => strong},
        prereqs: %{"builds_on_weak" => ["a"], "builds_on_strong" => ["b"]}
      )

    assert [%{concept: "builds_on_weak"}] = set
  end
end
