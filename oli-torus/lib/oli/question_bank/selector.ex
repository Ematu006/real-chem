defmodule Oli.QuestionBank.Selector do
  @moduledoc """
  Chooses which questions a student sees next. Pure functions: no database,
  no clock (callers pass `now`), randomness comes from an injectable `rand`.

  A candidate is any map with at least `:id` and `:concept`; `:kind` is used
  for variety in the diagnostic.

    * `diagnostic/3` - the unit-start set: covers every concept in the unit
      once (weak-looking and prerequisite-heavy concepts first), varying the
      question kind, then fills any remaining slots.
    * `next_set/3` - the adaptive set: weak concepts first, with a share
      (`review_ratio`) spent re-checking known concepts that are due for review.
  """

  alias Oli.QuestionBank.Mastery

  @diversity_penalty 0.35
  @top_k 3
  @uncertainty_weight 1.5
  @prereq_weight 0.5

  @type candidate :: %{required(:id) => term, required(:concept) => term, optional(atom) => term}

  @doc """
  The unit-start diagnostic: up to `:n` questions (default 10).

  Options: `:concepts` (`%{concept => Mastery}` from earlier units),
  `:prereqs` (`%{concept => [concept]}`), `:rand`.
  """
  @spec diagnostic([candidate], keyword) :: [candidate]
  def diagnostic(candidates, opts \\ []) do
    n = Keyword.get(opts, :n, 10)
    concepts = Keyword.get(opts, :concepts, %{})
    prereqs = Keyword.get(opts, :prereqs, %{})
    rand = Keyword.get(opts, :rand, &:rand.uniform/0)

    by_concept = Enum.group_by(candidates, & &1.concept)

    ordered =
      by_concept
      |> Map.keys()
      |> Enum.sort_by(fn c ->
        -(weakness(concepts, c) + @prereq_weight * prereq_gap(concepts, prereqs, c))
      end)

    first_pass =
      ordered
      |> Enum.take(n)
      |> Enum.map_reduce(%{}, fn concept, kinds_used ->
        q = pick_varied(by_concept[concept], kinds_used, rand)
        {q, bump(kinds_used, q)}
      end)

    {picked, kinds_used} = first_pass
    remaining = n - length(picked)

    if remaining > 0 do
      picked_ids = MapSet.new(picked, & &1.id)

      extras =
        candidates
        |> Enum.reject(&MapSet.member?(picked_ids, &1.id))
        |> Enum.sort_by(fn q -> {-length(by_concept[q.concept]), to_string(q.id)} end)
        |> fill_varied(remaining, kinds_used, rand)

      picked ++ extras
    else
      picked
    end
  end

  @doc """
  The next adaptive set of up to `:n` questions (default 5).

  Options: `:concepts` (`%{concept => Mastery}`), `:knobs`
  (`review_ratio`, `difficulty_target`), `:now`, `:recent_ids` (avoided
  unless nothing else is left), `:prereqs`, `:rand`.
  """
  @spec next_set([candidate], keyword) :: [candidate]
  def next_set(candidates, opts \\ []) do
    n = Keyword.get(opts, :n, 5)
    concepts = Keyword.get(opts, :concepts, %{})
    knobs = Keyword.get(opts, :knobs, %{})
    now = Keyword.get(opts, :now, DateTime.utc_now())
    recent = MapSet.new(Keyword.get(opts, :recent_ids, []))
    prereqs = Keyword.get(opts, :prereqs, %{})
    rand = Keyword.get(opts, :rand, &:rand.uniform/0)

    review_ratio = Map.get(knobs, :review_ratio, 0.25)
    target = Map.get(knobs, :difficulty_target, 0.7)

    fresh = Enum.reject(candidates, &MapSet.member?(recent, &1.id))
    pool = if length(fresh) >= n, do: fresh, else: candidates

    scored =
      Enum.map(pool, fn q ->
        m = mastery(concepts, q.concept)
        mean = Mastery.mean(m)

        score =
          1.0 - mean + @uncertainty_weight * Mastery.uncertainty(m) +
            @prereq_weight * prereq_gap(concepts, prereqs, q.concept)

        group =
          cond do
            m.seen > 0 and mean >= target and Mastery.due?(m, now) -> :review
            m.seen == 0 or mean < target -> :focus
            true -> :comfortable
          end

        {q, score, group}
      end)

    review = for {q, s, :review} <- scored, do: {q, s}
    focus = for {q, s, :focus} <- scored, do: {q, s}
    comfortable = for {q, s, :comfortable} <- scored, do: {q, s}

    n_review = min(round(n * review_ratio), length(review))

    picked_review = pick_scored(review, n_review, rand)
    picked_focus = pick_scored(focus, n - length(picked_review), rand)
    short = n - length(picked_review) - length(picked_focus)
    picked_filler = if short > 0, do: pick_scored(comfortable, short, rand), else: []

    interleave(picked_focus ++ picked_filler, picked_review)
  end

  # --- scoring --------------------------------------------------------------

  defp mastery(concepts, concept), do: Map.get(concepts, concept, Mastery.new())

  defp weakness(concepts, concept), do: 1.0 - Mastery.mean(mastery(concepts, concept))

  # Average weakness of the concepts this one builds on (0.0 if none).
  defp prereq_gap(concepts, prereqs, concept) do
    case Map.get(prereqs, concept, []) do
      [] -> 0.0
      list -> Enum.sum(Enum.map(list, &weakness(concepts, &1))) / length(list)
    end
  end

  # --- picking --------------------------------------------------------------

  # Greedy by score, with a penalty for repeating a concept inside one set and
  # a random choice among the top few so two students (or two retakes) differ.
  defp pick_scored(_pool, k, _rand) when k <= 0, do: []
  defp pick_scored([], _k, _rand), do: []

  defp pick_scored(pool, k, rand), do: do_pick(pool, k, rand, %{}, [])

  defp do_pick(_pool, 0, _rand, _counts, acc), do: Enum.reverse(acc)
  defp do_pick([], _k, _rand, _counts, acc), do: Enum.reverse(acc)

  defp do_pick(pool, k, rand, counts, acc) do
    top =
      pool
      |> Enum.sort_by(fn {q, s} ->
        {-(s - @diversity_penalty * Map.get(counts, q.concept, 0)), to_string(q.id)}
      end)
      |> Enum.take(@top_k)

    {q, _} = chosen = Enum.at(top, min(trunc(rand.() * length(top)), length(top) - 1))

    do_pick(
      List.delete(pool, chosen),
      k - 1,
      rand,
      Map.update(counts, q.concept, 1, &(&1 + 1)),
      [q | acc]
    )
  end

  defp pick_varied(questions, kinds_used, rand) do
    least = questions |> Enum.map(&Map.get(kinds_used, Map.get(&1, :kind), 0)) |> Enum.min()
    pool = Enum.filter(questions, &(Map.get(kinds_used, Map.get(&1, :kind), 0) == least))
    Enum.at(pool, min(trunc(rand.() * length(pool)), length(pool) - 1))
  end

  defp fill_varied(_pool, k, _kinds, _rand) when k <= 0, do: []
  defp fill_varied([], _k, _kinds, _rand), do: []

  defp fill_varied(pool, k, kinds_used, rand) do
    q = pick_varied(pool, kinds_used, rand)
    [q | fill_varied(List.delete(pool, q), k - 1, bump(kinds_used, q), rand)]
  end

  defp bump(kinds_used, q), do: Map.update(kinds_used, Map.get(q, :kind), 1, &(&1 + 1))

  # Spread review questions through the set instead of bunching them at the end.
  defp interleave(main, []), do: main
  defp interleave([], review), do: review

  defp interleave(main, review) do
    step = max(div(length(main) + length(review), length(review)), 2)

    {out, rest} =
      Enum.reduce(Enum.with_index(main), {[], review}, fn {q, i}, {acc, rv} ->
        if rem(i + 1, step) == 0 and rv != [] do
          [r | rv2] = rv
          {[r, q | acc], rv2}
        else
          {[q | acc], rv}
        end
      end)

    Enum.reverse(out) ++ rest
  end
end
