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
    * `rebalance_remaining/4` - the live mid-set re-pick: after each answer the
      *remaining* slots of a fixed-size set are chosen again from what the student
      just showed, tailored to their learning types.
  """

  alias Oli.QuestionBank.{LearningProfile, Mastery}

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

  @primary_boost 0.35
  @secondary_boost 0.20
  @complement_boost 0.15
  @missed_boost 0.6
  @chat_boost 0.1

  @doc """
  Choose the next `remaining_slots` questions for a set that has a fixed size, given
  the questions already asked. Pure; the set's total never changes, only what fills
  the open slots:

    * never repeats an id in `asked_ids`, and returns exactly `remaining_slots`
      candidates whenever enough unasked ones exist;
    * **concept rebalancing**: concepts just missed (or below 0.5 mastery) get a
      score boost and no repetition cap, so they may take most of the open slots;
      concepts the student has mastered (mean at the difficulty target and not due
      for review) drop to at most one retention check, placed last;
    * **learning-type tailoring**: candidates whose learning types include the
      student's primary type score +0.35 and secondary types +0.20; after a miss, the
      follow-up on that concept leans toward a complementary type (+0.15) so it is
      seen from a different angle.

  Options: `:concepts`, `:knobs`, `:now`, `:prereqs`, `:rand`, `:primary_type`,
  `:secondary_types`, `:last` (`%{concept:, correct:, types: [id]}` for the answer just
  given), `:missed_concepts` (concepts missed so far in this set) and
  `:chat_struggles` (`%{concept => count}` from DOT chat).
  """
  @spec rebalance_remaining([candidate], [term], non_neg_integer, keyword) :: [candidate]
  def rebalance_remaining(candidates, asked_ids, remaining_slots, opts \\ []),
    do: rebalance_plan(candidates, asked_ids, remaining_slots, opts).picked

  @doc """
  Like `rebalance_remaining/4` but also reports why: `%{picked, focus, type, retired}`
  where `focus` is the missed concept getting the most slots (or `nil`), `type` the
  learning type the first pick was tailored to, and `retired` the mastered concepts
  that were left out.
  """
  @spec rebalance_plan([candidate], [term], non_neg_integer, keyword) :: map
  def rebalance_plan(candidates, asked_ids, remaining_slots, opts \\ []) do
    asked = MapSet.new(asked_ids)
    unasked = candidates |> Enum.reject(&MapSet.member?(asked, &1.id)) |> Enum.uniq_by(& &1.id)
    n = min(max(remaining_slots, 0), length(unasked))
    ctx = rebalance_context(unasked, opts, n)

    scored =
      Enum.map(unasked, &{&1, rebalance_score(&1, ctx), Map.fetch!(ctx.status, &1.concept)})

    picked =
      scored
      |> capped_pick(n, ctx, %{}, [])
      |> fill_to(scored, n)
      |> retention_last()

    %{
      picked: picked,
      focus: focus(picked, ctx),
      type: tailored_type(picked, ctx),
      retired: retired(scored, picked)
    }
  end

  defp rebalance_context(unasked, opts, n) do
    concepts = Keyword.get(opts, :concepts, %{})
    target = opts |> Keyword.get(:knobs, %{}) |> Map.get(:difficulty_target, 0.7)
    now = Keyword.get(opts, :now, DateTime.utc_now())
    last = Keyword.get(opts, :last)

    just_missed =
      case last do
        %{correct: false, concept: concept} -> [concept]
        _ -> []
      end

    missed = MapSet.new(Keyword.get(opts, :missed_concepts, []) ++ just_missed)

    status =
      unasked
      |> Enum.map(& &1.concept)
      |> Enum.uniq()
      |> Map.new(fn concept ->
        m = mastery(concepts, concept)
        mean = Mastery.mean(m)

        status =
          cond do
            MapSet.member?(missed, concept) -> :missed
            m.seen > 0 and mean < 0.5 -> :missed
            m.seen > 0 and mean >= target and not Mastery.due?(m, now) -> :mastered
            true -> :normal
          end

        {concept, status}
      end)

    %{
      concepts: concepts,
      prereqs: Keyword.get(opts, :prereqs, %{}),
      rand: Keyword.get(opts, :rand, &:rand.uniform/0),
      primary: Keyword.get(opts, :primary_type),
      secondary: Keyword.get(opts, :secondary_types, []),
      last: last,
      chat: Keyword.get(opts, :chat_struggles, %{}),
      n: n,
      status: status
    }
  end

  defp rebalance_score(q, ctx) do
    m = mastery(ctx.concepts, q.concept)
    types = LearningProfile.question_types(q)

    base =
      1.0 - Mastery.mean(m) + @uncertainty_weight * Mastery.uncertainty(m) +
        @prereq_weight * prereq_gap(ctx.concepts, ctx.prereqs, q.concept)

    base +
      if(Map.get(ctx.status, q.concept) == :missed, do: @missed_boost, else: 0.0) +
      @chat_boost * min(Map.get(ctx.chat, q.concept, 0), 3) +
      if(ctx.primary in types, do: @primary_boost, else: 0.0) +
      if(Enum.any?(ctx.secondary, &(&1 in types)), do: @secondary_boost, else: 0.0) +
      complement_boost(q, types, ctx.last)
  end

  # After a miss, lean the same concept's follow-up toward a different angle.
  defp complement_boost(q, types, %{correct: false, concept: concept} = last) do
    wanted = last |> Map.get(:types, []) |> List.first() |> LearningProfile.complement()

    if q.concept == concept and wanted in types, do: @complement_boost, else: 0.0
  end

  defp complement_boost(_q, _types, _last), do: 0.0

  defp cap(:missed, ctx), do: max(ctx.n, 1)
  defp cap(:mastered, ctx), do: if(ctx.n >= 4, do: 1, else: 0)
  defp cap(:normal, ctx), do: max(2, ceil(ctx.n / 3))

  defp capped_pick(_pool, 0, _ctx, _counts, acc), do: Enum.reverse(acc)

  defp capped_pick(pool, k, ctx, counts, acc) do
    eligible =
      Enum.filter(pool, fn {q, _s, status} -> Map.get(counts, q.concept, 0) < cap(status, ctx) end)

    case eligible do
      [] ->
        Enum.reverse(acc)

      _ ->
        top =
          eligible
          |> Enum.sort_by(fn {q, s, status} ->
            penalty = if status == :missed, do: 0.12, else: @diversity_penalty
            {-(s - penalty * Map.get(counts, q.concept, 0)), to_string(q.id)}
          end)
          |> Enum.take(@top_k)

        {q, _s, _status} =
          chosen = Enum.at(top, min(trunc(ctx.rand.() * length(top)), length(top) - 1))

        capped_pick(
          List.delete(pool, chosen),
          k - 1,
          ctx,
          Map.update(counts, q.concept, 1, &(&1 + 1)),
          [chosen | acc]
        )
    end
  end

  # Caps may leave slots open; the set size is fixed, so fill them (best score first).
  defp fill_to(picked, scored, n) do
    chosen = MapSet.new(picked, fn {q, _, _} -> q.id end)

    extra =
      scored
      |> Enum.reject(fn {q, _, _} -> MapSet.member?(chosen, q.id) end)
      |> Enum.sort_by(fn {q, s, _} -> {-s, to_string(q.id)} end)
      |> Enum.take(max(n - length(picked), 0))

    picked ++ extra
  end

  # Mastered concepts keep at most one retention check, kept for the end of the set.
  defp retention_last(picked) do
    {retention, rest} = Enum.split_with(picked, fn {_q, _s, status} -> status == :mastered end)
    Enum.map(rest ++ retention, fn {q, _s, _status} -> q end)
  end

  defp focus(picked, ctx) do
    picked
    |> Enum.filter(&(Map.get(ctx.status, &1.concept) == :missed))
    |> Enum.frequencies_by(& &1.concept)
    |> Enum.sort_by(fn {concept, count} -> {-count, concept} end)
    |> List.first()
    |> case do
      {concept, _count} -> concept
      nil -> nil
    end
  end

  defp tailored_type([], _ctx), do: nil

  defp tailored_type([first | _], ctx) do
    types = LearningProfile.question_types(first)

    cond do
      ctx.primary in types -> ctx.primary
      true -> Enum.find(ctx.secondary, &(&1 in types))
    end
  end

  defp retired(scored, picked) do
    chosen = MapSet.new(picked, & &1.concept)

    for {q, _s, :mastered} <- scored,
        not MapSet.member?(chosen, q.concept),
        uniq: true,
        do: q.concept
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
