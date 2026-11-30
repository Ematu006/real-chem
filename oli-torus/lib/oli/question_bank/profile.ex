defmodule Oli.QuestionBank.Profile do
  @moduledoc """
  A student's learning profile: the memory the Question Bank keeps about them
  across every unit of the course.

    * `concepts`     - per-concept `Oli.QuestionBank.Mastery`
    * `style`        - how they learn (`Oli.QuestionBank.Style`)
    * `strategy`     - how the course adapts to them (`Oli.QuestionBank.Strategy`)
    * `unit_history` - per unit: diagnostic score, checkpoint score, gain, knobs used
    * `learning_profile` - the ten-type learning profile (`Oli.QuestionBank.LearningProfile`),
      stored under `"learning_profile"`; rows saved before it existed load with a fresh one

  The profile is plain data; `to_map/1` / `from_map/1` round-trip it through
  the JSONB column in `Oli.QuestionBank.ProfileRecord`. All functions here are
  pure.
  """

  alias Oli.QuestionBank.{Classifier, LearningProfile, Mastery, Strategy, Style}

  defstruct concepts: %{},
            style: nil,
            strategy: nil,
            unit_history: %{},
            answered: 0,
            learning_profile: nil

  @type t :: %__MODULE__{
          concepts: %{String.t() => Mastery.t()},
          style: Style.t(),
          strategy: Strategy.t(),
          unit_history: %{String.t() => map},
          answered: non_neg_integer,
          learning_profile: LearningProfile.t()
        }

  @doc "A brand-new profile."
  @spec new() :: t
  def new,
    do: %__MODULE__{
      style: Style.new(),
      strategy: Strategy.new(),
      learning_profile: LearningProfile.new()
    }

  @doc """
  Seed concept mastery from outside proficiency estimates
  (`%{concept => 0.0..1.0}`), only for concepts the student has not answered
  yet. Used to start from Torus's existing per-objective proficiency.
  """
  @spec seed(t, %{term => number}) :: t
  def seed(%__MODULE__{} = p, proficiencies) when is_map(proficiencies) do
    concepts =
      Enum.reduce(proficiencies, p.concepts, fn {concept, prof}, acc ->
        case Map.get(acc, to_string(concept)) do
          %Mastery{seen: seen} when seen > 0 -> acc
          _ -> Map.put(acc, to_string(concept), Mastery.from_prior(prof))
        end
      end)

    %{p | concepts: concepts}
  end

  @doc """
  Start a unit: choose this unit's strategy knobs (best-known, with a little
  exploration) and open its history entry. Safe to call again for the same
  unit; the existing entry is kept.
  """
  @spec begin_unit(t, term, keyword) :: t
  def begin_unit(%__MODULE__{} = p, unit, opts \\ []) do
    unit = to_string(unit)

    if Map.has_key?(p.unit_history, unit) do
      p
    else
      strategy = Strategy.choose(p.strategy, opts)
      entry = %{"knobs" => Strategy.to_map(strategy)["current"]}
      %{p | strategy: strategy, unit_history: Map.put(p.unit_history, unit, entry)}
    end
  end

  @doc """
  Record one answered question. `event` needs `:concept` and `:correct`;
  `:kind`, `:attempts`, `:hints_used`, `:seconds` and `:read_first` feed the
  learning-style signals, and `:learning_types` (else `:kind`) feeds the
  ten-type learning profile.
  """
  @spec record_response(t, map, DateTime.t()) :: t
  def record_response(%__MODULE__{} = p, event, %DateTime{} = now) do
    concept = to_string(event.concept)
    mastery = p.concepts |> Map.get(concept, Mastery.new()) |> Mastery.update(event.correct, now)
    style = Style.update(p.style, event)

    %{
      p
      | concepts: Map.put(p.concepts, concept, mastery),
        style: style,
        answered: p.answered + 1,
        learning_profile: fold_learning(learning(p), event, style, "question_bank")
    }
  end

  @doc """
  Fold an answer that happened outside the Question Bank (a graded Torus
  question) into concept mastery and the learning profile. The answer-style
  signals (pace, hints) are left alone because they are not measured there.
  """
  @spec record_external(t, map, DateTime.t()) :: t
  def record_external(%__MODULE__{} = p, event, %DateTime{} = now) do
    concept = to_string(event.concept)
    mastery = p.concepts |> Map.get(concept, Mastery.new()) |> Mastery.update(event.correct, now)

    %{
      p
      | concepts: Map.put(p.concepts, concept, mastery),
        learning_profile: fold_learning(learning(p), event, p.style, "course_graded")
    }
  end

  @doc """
  Fold a DOT chat signal into the learning profile and gently nudge concept
  mastery: a struggle cue counts as a quarter of a missed answer (at most four
  times per concept) and only for concepts the student has already answered,
  so real quiz mastery is never erased.
  """
  @spec record_chat(t, map) :: t
  def record_chat(%__MODULE__{} = p, signal) do
    lp = LearningProfile.fold_chat(learning(p), signal)

    concepts =
      case signal["struggle"] do
        true -> Enum.reduce(List.wrap(signal["concepts"]), p.concepts, &nudge(&2, &1, lp))
        _ -> p.concepts
      end

    %{p | concepts: concepts, learning_profile: Classifier.refresh(lp, p.style)}
  end

  @doc "The learning profile (a fresh one for a profile built without it)."
  @spec learning(t) :: LearningProfile.t()
  def learning(%__MODULE__{learning_profile: nil}), do: LearningProfile.new()
  def learning(%__MODULE__{learning_profile: lp}), do: lp

  defp nudge(concepts, concept, lp) do
    case {Map.get(concepts, concept), Map.get(lp.chat_struggles, concept, 0)} do
      {%Mastery{seen: seen, b: b} = m, count} when seen > 0 and count <= 4 ->
        Map.put(concepts, concept, %{m | b: b + 0.25})

      _ ->
        concepts
    end
  end

  defp fold_learning(lp, event, style, source) do
    lp
    |> LearningProfile.fold_answer(event)
    |> LearningProfile.add_source(source, 1)
    |> Classifier.refresh(style)
  end

  @doc "Store the unit's diagnostic score (`0.0..1.0`)."
  @spec set_diagnostic(t, term, number) :: t
  def set_diagnostic(%__MODULE__{} = p, unit, score), do: put_unit(p, unit, "diagnostic", score)

  @doc """
  Close the loop for a unit: store the checkpoint score and, when a diagnostic
  exists, credit the gain to the strategy knobs that were in force.
  """
  @spec finish_unit(t, term, number) :: t
  def finish_unit(%__MODULE__{} = p, unit, checkpoint_score) do
    p = put_unit(p, unit, "checkpoint", checkpoint_score)
    entry = p.unit_history[to_string(unit)]

    case entry do
      %{"diagnostic" => diagnostic, "gain" => _} when is_number(diagnostic) ->
        p

      %{"diagnostic" => diagnostic} when is_number(diagnostic) ->
        gain = checkpoint_score - diagnostic

        # Credit the knobs that were in force when this unit began, not
        # whatever a later unit has since chosen.
        used = Strategy.from_map(%{"current" => entry["knobs"]}) |> Strategy.knobs()

        %{
          p
          | strategy: Strategy.record(p.strategy, unit, gain, used),
            unit_history: put_in(p.unit_history, [to_string(unit), "gain"], gain)
        }

      _ ->
        p
    end
  end

  @doc "Mean mastery per unit-less concept, handy for the profile summary."
  @spec concept_means(t) :: %{String.t() => float}
  def concept_means(%__MODULE__{concepts: concepts}),
    do: Map.new(concepts, fn {c, m} -> {c, Mastery.mean(m)} end)

  @doc "Serialize to a JSON-safe map."
  @spec to_map(t) :: map
  def to_map(%__MODULE__{} = p) do
    %{
      "version" => 1,
      "concepts" => Map.new(p.concepts, fn {c, m} -> {c, Mastery.to_map(m)} end),
      "style" => Style.to_map(p.style),
      "strategy" => Strategy.to_map(p.strategy),
      "unit_history" => p.unit_history,
      "answered" => p.answered,
      "learning_profile" => LearningProfile.to_map(learning(p))
    }
  end

  @doc "Rebuild from `to_map/1` output (or an empty map for a new student)."
  @spec from_map(map | nil) :: t
  def from_map(nil), do: new()

  def from_map(map) when is_map(map) do
    %__MODULE__{
      concepts: Map.new(map["concepts"] || %{}, fn {c, m} -> {c, Mastery.from_map(m)} end),
      style: Style.from_map(map["style"] || %{}),
      strategy: Strategy.from_map(map["strategy"] || %{}),
      unit_history: map["unit_history"] || %{},
      answered: map["answered"] || 0,
      learning_profile: LearningProfile.from_map(map["learning_profile"])
    }
  end

  defp put_unit(p, unit, key, value) do
    unit = to_string(unit)
    entry = Map.get(p.unit_history, unit, %{}) |> Map.put(key, value)
    %{p | unit_history: Map.put(p.unit_history, unit, entry)}
  end
end
