defmodule Oli.QuestionBank.LearningProfile do
  @moduledoc """
  The student's *learning-type* profile: how they learn best, across the ten
  CHEM 8C learning types, built from three sources:

    * Question Bank answers (`"question_bank"`),
    * DOT chat signals (`"dot_chat"`),
    * graded Torus lessons and checkpoints (`"course_graded"`).

  It lives inside `Oli.QuestionBank.Profile` under `"learning_profile"`; a stored
  profile without that key loads as a fresh `new/0` one. Everything here is pure.
  `Oli.QuestionBank.Classifier` turns the evidence into a primary type,
  secondary types, a summary and tutoring guidance.

  ## Fields

    * `:affinities` - `%{type_id => %{"score", "evidence", "correct", "total"}}` for
      all ten types. `"score"` is the classifier's `0.0..1.0` fit estimate;
      `"total"`/`"correct"` count answered questions tagged with that type.
    * `:primary_type` / `:secondary_types` (up to 2) / `:confidence` (`0.0..1.0`) - the
      AI-detected result.
    * `:ai_evidence` - how much evidence existed when Claude last classified.
    * `:classification_source` - `"heuristic" | "claude" | "override"`. It reads
      `"override"` while the student's custom choice is active; `:ai_source` keeps
      what produced the underlying detection so clearing the override restores it.
    * `:ai_summary` / `:tutoring_guidance` - plain-English text DOT uses.
    * `:chat_signals` - the last 25 structured signals taken from DOT chat;
      `:chat_struggles` counts confusion messages per concept; `:type_cues` holds the
      decayed count of learning-type preference cues per type.
    * `:source_counts` - `%{"question_bank", "dot_chat", "course_graded"}`.
    * `:ingested_attempt_ids` - keys of Torus attempts already folded in
      (`Oli.QuestionBank.CourseSync`), so syncing twice never double counts.
    * `:override` - `%{"mode" => "auto" | "custom", "primary" => id | nil,
      "secondary" => [id]}`. In `"custom"` mode `effective/1` returns the
      student's choice while evidence keeps being collected.

  ## Taxonomy

  The ten canonical ids are fixed (see `type_ids/0`) and shared with
  `Oli.QuestionBank.LearningTypes`. A question's types are read defensively with
  `question_types/1`: `:learning_types`, else `:primary_learning_type`, else a
  deterministic fallback from the question's `:kind`.
  """

  @max_chat_signals 25
  @max_ingested 2000
  @cue_decay 0.97

  @types [
    %{
      id: "visual_spatial",
      name: "Visual & Spatial Mapper",
      short: "Understands best from drawings, 3D shapes and diagrams.",
      guidance:
        "Describe structures spatially: chair conformations, Newman projections, wedge-dash drawings and labelled diagrams. Say what to sketch before you give the answer."
    },
    %{
      id: "arrow_mechanism",
      name: "Arrow-Pushing Mechanist",
      short: "Learns by following electrons, step by step, with curved arrows.",
      guidance:
        "Explain with curved-arrow mechanisms: name the nucleophile and electrophile, where each electron pair moves and why each intermediate forms."
    },
    %{
      id: "worked_example",
      name: "Worked-Example Learner",
      short: "Learns by studying a full solved problem before trying one.",
      guidance:
        "Lead with a short fully worked example, then give a similar problem to try. Show every line of reasoning in the example."
    },
    %{
      id: "analogy_intuition",
      name: "Analogy & Intuition Thinker",
      short: "Builds understanding from everyday analogies and gut-level pictures.",
      guidance:
        "Open with a plain-language analogy or real-life picture, then connect it back to the chemistry. Keep jargon light until the idea lands."
    },
    %{
      id: "error_spotter",
      name: "Error-Spotter & Contrastive",
      short: "Learns from comparing right and wrong answers and spotting mistakes.",
      guidance:
        "Contrast the correct answer with the tempting wrong one, and name the exact slip that leads there. Ask the student to find the error in a short flawed solution."
    },
    %{
      id: "scaffolded_steps",
      name: "Step-by-Step Scaffolder",
      short: "Needs a problem broken into small ordered steps with hints.",
      guidance:
        "Break the problem into small numbered steps and give one step at a time. Check understanding after each step before moving on."
    },
    %{
      id: "pattern_recognition",
      name: "Pattern & Reagent Matcher",
      short: "Learns by recognising reagent, substrate and product patterns.",
      guidance:
        "Point out the recognisable pattern: which reagent does what to which functional group. Use short tables or lists of reagent-to-outcome pairs."
    },
    %{
      id: "synthesis_strategist",
      name: "Retrosynthesis Strategist",
      short: "Thinks backwards from the target molecule to plan the route.",
      guidance:
        "Work backwards from the target: identify the key bond to disconnect, the precursor, and the reagents that forge it."
    },
    %{
      id: "rule_theory",
      name: "First-Principles & Rule Analyst",
      short: "Wants the underlying rule, energetics or theory first.",
      guidance:
        "State the governing principle first (pKa, stability, orbital or thermodynamic argument), then apply it to the case at hand."
    },
    %{
      id: "exam_application",
      name: "Exam-Style Integrator",
      short: "Learns by working realistic, multi-concept exam-style problems.",
      guidance:
        "Frame the explanation the way an exam question would be asked, tie several concepts together, and finish with a timed-style practice question."
    }
  ]

  @ids Enum.map(@types, & &1.id)

  # The type a student is nudged toward after missing a question of the key type.
  @complements %{
    "visual_spatial" => "worked_example",
    "arrow_mechanism" => "scaffolded_steps",
    "worked_example" => "analogy_intuition",
    "analogy_intuition" => "rule_theory",
    "error_spotter" => "worked_example",
    "scaffolded_steps" => "worked_example",
    "pattern_recognition" => "rule_theory",
    "synthesis_strategist" => "scaffolded_steps",
    "rule_theory" => "analogy_intuition",
    "exam_application" => "error_spotter"
  }

  # Used when a question carries no `:learning_types` of its own.
  @kind_types %{
    "mechanism" => ["arrow_mechanism", "visual_spatial"],
    "synthesis" => ["synthesis_strategist", "pattern_recognition"],
    "exam" => ["exam_application", "error_spotter"],
    "concept" => ["rule_theory", "analogy_intuition"]
  }

  @sources ~w(question_bank dot_chat course_graded)

  defstruct affinities: %{},
            primary_type: nil,
            secondary_types: [],
            confidence: 0.0,
            classification_source: "heuristic",
            ai_source: "heuristic",
            ai_evidence: 0,
            ai_summary: nil,
            tutoring_guidance: nil,
            chat_signals: [],
            chat_struggles: %{},
            type_cues: %{},
            source_counts: %{"question_bank" => 0, "dot_chat" => 0, "course_graded" => 0},
            ingested_attempt_ids: [],
            override: %{"mode" => "auto", "primary" => nil, "secondary" => []}

  @type t :: %__MODULE__{}

  # --- taxonomy -------------------------------------------------------------

  @doc "The ten canonical learning-type ids, in catalog order."
  @spec type_ids() :: [String.t()]
  def type_ids, do: @ids

  @doc "The catalog: `%{id, name, short, guidance}` for each of the ten types."
  @spec catalog() :: [map]
  def catalog, do: @types

  @doc "The catalog entry for `id`, or `nil` for an unknown id."
  @spec type(String.t() | nil) :: map | nil
  def type(id), do: Enum.find(@types, &(&1.id == id))

  @doc "Readable name of a type id (the id itself when unknown)."
  @spec name(String.t() | nil) :: String.t() | nil
  def name(nil), do: nil

  def name(id) do
    case type(id) do
      %{name: name} -> name
      nil -> to_string(id)
    end
  end

  @doc "True for one of the ten canonical ids."
  @spec valid_type?(term) :: boolean
  def valid_type?(id), do: id in @ids

  @doc "The complementary type shown after a miss in type `id` (`nil` if unknown)."
  @spec complement(String.t() | nil) :: String.t() | nil
  def complement(id), do: Map.get(@complements, id)

  @doc """
  The learning types of a question or candidate, defensively: `:learning_types`,
  else `:primary_learning_type`, else the fallback for its `:kind`. Never empty.
  """
  @spec question_types(map | nil) :: [String.t()]
  def question_types(nil), do: []

  def question_types(candidate) when is_map(candidate) do
    types =
      with [] <- list_types(Map.get(candidate, :learning_types)),
           [] <- list_types(Map.get(candidate, :primary_learning_type)) do
        kind_types(Map.get(candidate, :kind))
      end

    types
  end

  @doc "A question's primary type: `:primary_learning_type` when valid, else the first of its types."
  @spec primary_question_type(map | nil) :: String.t() | nil
  def primary_question_type(candidate) do
    case list_types(candidate && Map.get(candidate, :primary_learning_type)) do
      [first | _] -> first
      [] -> candidate |> question_types() |> List.first()
    end
  end

  defp list_types(types) when is_list(types),
    do: types |> Enum.filter(&valid_type?/1) |> Enum.uniq()

  defp list_types(type) when is_binary(type), do: list_types([type])
  defp list_types(_), do: []

  defp kind_types(kind), do: Map.get(@kind_types, kind, ["rule_theory"])

  # --- construction & storage ------------------------------------------------

  @doc "A fresh profile with all ten affinities at a neutral `0.5`."
  @spec new() :: t
  def new, do: %__MODULE__{affinities: Map.new(@ids, &{&1, empty_affinity()})}

  defp empty_affinity, do: %{"score" => 0.5, "evidence" => 0, "correct" => 0, "total" => 0}

  @doc "Serialize to a JSON-safe map."
  @spec to_map(t) :: map
  def to_map(%__MODULE__{} = lp) do
    %{
      "affinities" => lp.affinities,
      "primary_type" => lp.primary_type,
      "secondary_types" => lp.secondary_types,
      "confidence" => lp.confidence,
      "classification_source" => lp.classification_source,
      "ai_source" => lp.ai_source,
      "ai_evidence" => lp.ai_evidence,
      "ai_summary" => lp.ai_summary,
      "tutoring_guidance" => lp.tutoring_guidance,
      "chat_signals" => lp.chat_signals,
      "chat_struggles" => lp.chat_struggles,
      "type_cues" => lp.type_cues,
      "source_counts" => lp.source_counts,
      "ingested_attempt_ids" => lp.ingested_attempt_ids,
      "override" => lp.override
    }
  end

  @doc "Rebuild from `to_map/1` output. `nil` or missing keys give defaults (older stored profiles)."
  @spec from_map(map | nil) :: t
  def from_map(map) when is_map(map) do
    d = new()

    %__MODULE__{
      affinities: affinities(map["affinities"], d.affinities),
      primary_type: valid_or_nil(map["primary_type"]),
      secondary_types: valid_list(map["secondary_types"], 2),
      confidence: clamp(num(map["confidence"], 0.0)),
      classification_source: source(map["classification_source"]),
      ai_source: ai_source(map["ai_source"] || map["classification_source"]),
      ai_evidence: trunc(num(map["ai_evidence"], 0)),
      ai_summary: text(map["ai_summary"]),
      tutoring_guidance: text(map["tutoring_guidance"]),
      chat_signals: list_of_maps(map["chat_signals"]) |> Enum.take(-@max_chat_signals),
      chat_struggles: counts(map["chat_struggles"]),
      type_cues: float_map(map["type_cues"]),
      source_counts: source_counts(map["source_counts"]),
      ingested_attempt_ids: strings(map["ingested_attempt_ids"]) |> Enum.take(-@max_ingested),
      override: override(map["override"])
    }
    |> normalize_source()
  end

  def from_map(_), do: new()

  defp normalize_source(%__MODULE__{} = lp) do
    case {custom?(lp), lp.classification_source} do
      {true, _} -> %{lp | classification_source: "override"}
      {false, "override"} -> %{lp | classification_source: lp.ai_source}
      _ -> lp
    end
  end

  # --- evidence -------------------------------------------------------------

  @doc """
  Fold one answered question into the per-type counts. `event` needs `:correct`
  and may carry `:learning_types`, `:kind`. Scores are not touched here; call
  `Oli.QuestionBank.Classifier.refresh/2` afterwards.
  """
  @spec fold_answer(t, map) :: t
  def fold_answer(%__MODULE__{} = lp, event) do
    types =
      case list_types(Map.get(event, :learning_types)) do
        [] -> kind_types(Map.get(event, :kind))
        listed -> listed
      end

    correct = Map.get(event, :correct) == true

    affinities =
      Enum.reduce(types, lp.affinities, fn id, acc ->
        entry = Map.get(acc, id, empty_affinity())

        Map.put(acc, id, %{
          entry
          | "evidence" => entry["evidence"] + 1,
            "total" => entry["total"] + 1,
            "correct" => entry["correct"] + if(correct, do: 1, else: 0)
        })
      end)

    %{lp | affinities: affinities}
  end

  @doc """
  Fold one structured DOT chat signal in: appends it (capped at 25), bumps
  `source_counts["dot_chat"]`, decays then increments the learning-type cues and
  tracks per-concept struggle counts (a mastery cue lowers the count).

  A signal is `%{"type_cues" => [id], "struggle" => bool, "mastery" => bool,
  "concepts" => [concept]}`.
  """
  @spec fold_chat(t, map) :: t
  def fold_chat(%__MODULE__{} = lp, %{} = signal) do
    cues = list_types(signal["type_cues"])
    concepts = signal["concepts"] |> strings()

    decayed = Map.new(lp.type_cues, fn {id, n} -> {id, n * @cue_decay} end)

    type_cues =
      Enum.reduce(cues, decayed, fn id, acc -> Map.update(acc, id, 1.0, &(&1 + 1.0)) end)

    chat_struggles =
      Enum.reduce(concepts, lp.chat_struggles, fn concept, acc ->
        cond do
          signal["struggle"] == true -> Map.update(acc, concept, 1, &(&1 + 1))
          signal["mastery"] == true -> lower(acc, concept)
          true -> acc
        end
      end)

    %{
      lp
      | chat_signals: Enum.take(lp.chat_signals ++ [signal], -@max_chat_signals),
        chat_struggles: chat_struggles,
        type_cues: type_cues
    }
    |> add_source("dot_chat", 1)
  end

  defp lower(counts, concept) do
    case Map.get(counts, concept, 0) do
      n when n <= 1 -> Map.delete(counts, concept)
      n -> Map.put(counts, concept, n - 1)
    end
  end

  @doc "Add `n` to one of the source counters (`question_bank`, `dot_chat`, `course_graded`)."
  @spec add_source(t, String.t(), integer) :: t
  def add_source(%__MODULE__{} = lp, source, n) when source in @sources,
    do: %{lp | source_counts: Map.update(lp.source_counts, source, n, &(&1 + n))}

  @doc "True when this Torus attempt key was already folded in."
  @spec ingested?(t, String.t()) :: boolean
  def ingested?(%__MODULE__{ingested_attempt_ids: ids}, key), do: key in ids

  @doc "Record attempt keys as ingested (capped, newest kept)."
  @spec mark_ingested(t, [String.t()]) :: t
  def mark_ingested(%__MODULE__{} = lp, keys) do
    ids = Enum.uniq(lp.ingested_attempt_ids ++ keys) |> Enum.take(-@max_ingested)
    %{lp | ingested_attempt_ids: ids}
  end

  @doc """
  Take only the AI-derived fields of `refined` (scores, types, text, source) and keep
  everything else of `fresh`. Used to save a slow Claude result onto a profile that
  may have received new answers since the read began.
  """
  @spec adopt_ai(t, t) :: t
  def adopt_ai(%__MODULE__{} = fresh, %__MODULE__{} = refined) do
    affinities =
      Map.new(fresh.affinities, fn {id, entry} ->
        score = get_in(refined.affinities, [id, "score"]) || entry["score"]
        {id, %{entry | "score" => score}}
      end)

    %{
      fresh
      | affinities: affinities,
        primary_type: refined.primary_type,
        secondary_types: refined.secondary_types,
        confidence: refined.confidence,
        ai_summary: refined.ai_summary,
        tutoring_guidance: refined.tutoring_guidance,
        ai_source: refined.ai_source,
        ai_evidence: refined.ai_evidence,
        classification_source: if(custom?(fresh), do: "override", else: refined.ai_source)
    }
  end

  @doc "Total evidence across the sources: answers plus chat signals."
  @spec evidence(t) :: non_neg_integer
  def evidence(%__MODULE__{source_counts: counts}), do: counts |> Map.values() |> Enum.sum()

  # --- override -------------------------------------------------------------

  @doc """
  Use the student's own choice: one primary and up to two secondary types.
  Returns `{:error, :invalid_type}` for an unknown id.
  """
  @spec set_override(t, String.t(), [String.t()]) :: {:ok, t} | {:error, :invalid_type}
  def set_override(%__MODULE__{} = lp, primary, secondary) when is_list(secondary) do
    secondary = secondary |> Enum.reject(&(&1 == primary)) |> Enum.uniq() |> Enum.take(2)

    case Enum.all?([primary | secondary], &valid_type?/1) do
      true ->
        {:ok,
         %{
           lp
           | override: %{"mode" => "custom", "primary" => primary, "secondary" => secondary},
             classification_source: "override"
         }}

      false ->
        {:error, :invalid_type}
    end
  end

  @doc "Go back to AI auto-detect."
  @spec clear_override(t) :: t
  def clear_override(%__MODULE__{} = lp) do
    %{
      lp
      | override: %{"mode" => "auto", "primary" => nil, "secondary" => []},
        classification_source: lp.ai_source
    }
  end

  @doc "True while the student's custom choice is active."
  @spec custom?(t) :: boolean
  def custom?(%__MODULE__{override: %{"mode" => "custom", "primary" => p}}), do: valid_type?(p)
  def custom?(_), do: false

  @doc """
  The types in force: `%{primary, secondary, mode}` where `mode` is `:custom` while
  an override is active, else `:auto`. `primary` is `nil` until there is enough evidence.
  """
  @spec effective(t) :: %{
          primary: String.t() | nil,
          secondary: [String.t()],
          mode: :auto | :custom
        }
  def effective(%__MODULE__{} = lp) do
    case custom?(lp) do
      true ->
        %{
          primary: lp.override["primary"],
          secondary: valid_list(lp.override["secondary"], 2),
          mode: :custom
        }

      false ->
        %{primary: lp.primary_type, secondary: lp.secondary_types, mode: :auto}
    end
  end

  # --- decoding helpers -----------------------------------------------------

  defp affinities(map, defaults) when is_map(map) do
    Enum.reduce(@ids, defaults, fn id, acc ->
      case map[id] do
        %{} = entry ->
          Map.put(acc, id, %{
            "score" => clamp(num(entry["score"], 0.5)),
            "evidence" => trunc(num(entry["evidence"], 0)),
            "correct" => trunc(num(entry["correct"], 0)),
            "total" => trunc(num(entry["total"], 0))
          })

        _ ->
          acc
      end
    end)
  end

  defp affinities(_, defaults), do: defaults

  defp valid_or_nil(id), do: if(valid_type?(id), do: id, else: nil)

  defp valid_list(list, max) when is_list(list),
    do: list |> Enum.filter(&valid_type?/1) |> Enum.uniq() |> Enum.take(max)

  defp valid_list(_, _), do: []

  defp source(s) when s in ~w(heuristic claude override), do: s
  defp source(_), do: "heuristic"

  defp ai_source(s) when s in ~w(heuristic claude), do: s
  defp ai_source(_), do: "heuristic"

  defp text(s) when is_binary(s), do: s
  defp text(_), do: nil

  defp list_of_maps(list) when is_list(list), do: Enum.filter(list, &is_map/1)
  defp list_of_maps(_), do: []

  defp strings(list) when is_list(list), do: Enum.filter(list, &is_binary/1)
  defp strings(_), do: []

  defp counts(map) when is_map(map) do
    for {k, v} <- map, is_binary(k), is_number(v), v > 0, into: %{}, do: {k, trunc(v)}
  end

  defp counts(_), do: %{}

  defp float_map(map) when is_map(map),
    do: for({k, v} <- map, valid_type?(k), is_number(v), into: %{}, do: {k, v * 1.0})

  defp float_map(_), do: %{}

  defp source_counts(map) when is_map(map) do
    Map.new(@sources, fn s -> {s, trunc(num(map[s], 0))} end)
  end

  defp source_counts(_), do: Map.new(@sources, &{&1, 0})

  defp override(%{"mode" => "custom", "primary" => primary} = map) do
    case valid_type?(primary) do
      true ->
        %{
          "mode" => "custom",
          "primary" => primary,
          "secondary" => valid_list(map["secondary"], 2) |> Enum.reject(&(&1 == primary))
        }

      false ->
        %{"mode" => "auto", "primary" => nil, "secondary" => []}
    end
  end

  defp override(_), do: %{"mode" => "auto", "primary" => nil, "secondary" => []}

  defp num(n, _default) when is_number(n), do: n * 1.0
  defp num(_, default), do: default * 1.0

  defp clamp(n), do: n |> max(0.0) |> min(1.0)
end
