defmodule Oli.QuestionBank.LearningTypes do
  @moduledoc """
  The canonical CHEM 8C learning types.

  Every Question Bank question (the Canvas questions and the learning-type
  variants, see `Oli.QuestionBank.Question`) is tagged with one primary learning
  type and, optionally, one secondary type. The tutor and the student profile
  use the same ids, so they are defined here once.

  The ids are stable snake_case strings:

  `visual_spatial`, `arrow_mechanism`, `worked_example`, `analogy_intuition`,
  `error_spotter`, `scaffolded_steps`, `pattern_recognition`,
  `synthesis_strategist`, `rule_theory`, `exam_application`.

  The Python side (`question-banks/learning_types.py`) carries the same ids; the
  validator in `question-banks/validate_learning_types.py` checks they agree.
  """

  @type id :: String.t()
  @type kind :: String.t()
  @type t :: %{
          id: id,
          label: String.t(),
          short_label: String.t(),
          description: String.t(),
          question_cue: String.t(),
          tutoring_guidance: String.t(),
          default_kinds: [kind]
        }

  # Legacy question kinds (from question_map.json) -> learning types, best
  # first. The first id is the primary type.
  @kind_defaults %{
    "mechanism" => ["arrow_mechanism", "scaffolded_steps"],
    "synthesis" => ["synthesis_strategist", "pattern_recognition"],
    "exam" => ["exam_application", "pattern_recognition"],
    "concept" => ["rule_theory", "analogy_intuition"]
  }

  @fallback ["rule_theory"]

  @types [
    %{
      id: "visual_spatial",
      label: "Visual & Spatial Mapper",
      short_label: "Visual & Spatial",
      description:
        "Learns by picturing molecules in three dimensions: conformations, stereochemistry, Fischer, Haworth and chair projections, and orbital or transition-state shapes.",
      question_cue:
        "Asks you to picture a geometry, a ring conformation, a stereochemical relationship or an orbital overlap.",
      tutoring_guidance:
        "Describe the shape first: sketch a chair, a Fischer projection or the orbital lobes in words, say which groups are axial, up or on the same face, then connect the shape to the answer. Invite the student to redraw the structure before choosing.",
      default_kinds: []
    },
    %{
      id: "arrow_mechanism",
      label: "Arrow-Pushing Mechanist",
      short_label: "Arrow-Pushing",
      description:
        "Learns by following electron flow: curved arrows, nucleophiles and electrophiles, tetrahedral and other intermediates, and the order of the steps.",
      question_cue:
        "Asks which curved-arrow step, intermediate or electron source and sink comes next.",
      tutoring_guidance:
        "Walk the electrons one arrow at a time: name the nucleophile and the electrophile, say where each arrow starts and ends, then name the intermediate that results. Do not jump to the product before the arrows are laid out.",
      default_kinds: ["mechanism"]
    },
    %{
      id: "worked_example",
      label: "Worked-Example Learner",
      short_label: "Worked Example",
      description:
        "Learns by studying a fully solved analog and transferring the same moves to a new substrate.",
      question_cue:
        "Shows a solved parallel problem and asks you to apply the same reasoning to a new case.",
      tutoring_guidance:
        "Give a short, fully solved analog with each step labelled, then ask the student to repeat the same steps on their substrate, naming what changed and what stayed the same.",
      default_kinds: []
    },
    %{
      id: "analogy_intuition",
      label: "Analogy & Intuition Thinker",
      short_label: "Analogy & Intuition",
      description:
        "Learns by physical and chemical intuition and memorable analogies, asking why one pathway dominates.",
      question_cue:
        "Asks why a pathway wins, using an everyday or chemical analogy to make the reason stick.",
      tutoring_guidance:
        "Lead with a vivid analogy or the underlying physical reason (stability, crowding, charge, a ball rolling downhill), then map it back onto the molecules. Keep notation light and finish with the one-sentence takeaway.",
      default_kinds: ["concept"]
    },
    %{
      id: "error_spotter",
      label: "Error-Spotter & Contrastive",
      short_label: "Error-Spotter",
      description:
        "Learns by debugging flawed mechanisms or products and by contrasting easily confused reactions side by side.",
      question_cue:
        "Shows a flawed mechanism or answer, or two look-alike reactions, and asks what is wrong or what differs.",
      tutoring_guidance:
        "Show the tempting wrong answer first, find exactly where it breaks, then put the correct and incorrect pathways side by side. Name the cue that tells the two reactions apart.",
      default_kinds: []
    },
    %{
      id: "scaffolded_steps",
      label: "Step-by-Step Scaffolder",
      short_label: "Step-by-Step",
      description:
        "Learns from guided multi-step decomposition with progressive hints that lead to the final prediction.",
      question_cue:
        "Breaks a problem into numbered steps, gives the early steps and asks for the next step or the final result.",
      tutoring_guidance:
        "Split the problem into small numbered steps and reveal one hint at a time. Ask the student to commit to each step before showing the next, and only then assemble the final prediction.",
      default_kinds: ["mechanism"]
    },
    %{
      id: "pattern_recognition",
      label: "Pattern & Reagent Matcher",
      short_label: "Pattern Matcher",
      description:
        "Learns by recognizing functional-group transformations, reagent families and reaction signatures.",
      question_cue:
        "Asks which reagent, reaction family or functional-group change fits a given pattern.",
      tutoring_guidance:
        "Point to the signature: the reagent family, the functional group that disappears and the one that appears. Give a compact reagent-to-transformation table and ask the student to classify before reasoning about details.",
      default_kinds: ["synthesis", "exam"]
    },
    %{
      id: "synthesis_strategist",
      label: "Retrosynthesis Strategist",
      short_label: "Retrosynthesis",
      description:
        "Learns by working backwards from targets: disconnections, multi-step route design, chemoselectivity and protecting groups.",
      question_cue:
        "Gives a target molecule and asks for the precursor, the disconnection or the best route.",
      tutoring_guidance:
        "Start from the target: find the bond or functional group to disconnect, name the synthon and the real reagent that matches it, then check chemoselectivity and whether a protecting group is needed before writing the forward steps.",
      default_kinds: ["synthesis"]
    },
    %{
      id: "rule_theory",
      label: "First-Principles & Rule Analyst",
      short_label: "First Principles",
      description:
        "Learns from the underlying rules: pKa and electronics, thermodynamic versus kinetic control, and Woodward-Hoffmann and frontier-orbital rules.",
      question_cue:
        "Asks you to justify an outcome from pKa values, electronic effects, energetics or orbital symmetry rules.",
      tutoring_guidance:
        "State the governing rule or number first (a pKa gap, an electron count, a stability order), apply it explicitly to the case, and only then state the outcome. Connect each step to the principle.",
      default_kinds: ["concept"]
    },
    %{
      id: "exam_application",
      label: "Exam-Style Integrator",
      short_label: "Exam Style",
      description:
        "Learns by integrating several concepts at once in exam-style predict-the-product and synthesis problems.",
      question_cue:
        "Poses a multi-step, multi-concept problem the way an exam would and asks for the final product or best answer.",
      tutoring_guidance:
        "Frame it as exam practice: list the concepts the problem combines, ask the student to tackle them in order and watch the clock. Review which concept cost the most time and why.",
      default_kinds: ["exam"]
    }
  ]

  @ids Enum.map(@types, & &1.id)
  @by_id Map.new(@types, &{&1.id, &1})

  @doc "All ten learning types, in canonical order."
  @spec all() :: [t]
  def all, do: @types

  @doc "The ten learning type ids, in canonical order."
  @spec ids() :: [id]
  def ids, do: @ids

  @doc "The learning type with this id, or `nil`."
  @spec get(term) :: t | nil
  def get(id) when is_binary(id), do: Map.get(@by_id, id)
  def get(_), do: nil

  @doc "True when `id` is one of the canonical learning type ids."
  @spec valid?(term) :: boolean
  def valid?(id), do: is_binary(id) and Map.has_key?(@by_id, id)

  @doc "Display label for `id` (`nil` for an unknown id)."
  @spec label(term) :: String.t() | nil
  def label(id), do: field(id, :label)

  @doc "One-sentence description of `id` (`nil` for an unknown id)."
  @spec description(term) :: String.t() | nil
  def description(id), do: field(id, :description)

  @doc "How the tutor should teach a student of this type (`nil` for an unknown id)."
  @spec tutoring_guidance(term) :: String.t() | nil
  def tutoring_guidance(id), do: field(id, :tutoring_guidance)

  @doc """
  Learning types implied by a legacy question kind (`\"mechanism\"`,
  `\"synthesis\"`, `\"exam\"` or `\"concept\"`), primary type first. Unknown or
  missing kinds fall back to `[\"rule_theory\"]`. Deterministic, used when a
  question carries no explicit tags.
  """
  @spec infer_from_kind(term) :: [id]
  def infer_from_kind(kind) when is_binary(kind), do: Map.get(@kind_defaults, kind, @fallback)
  def infer_from_kind(_), do: @fallback

  @doc "The primary type for a legacy question kind."
  @spec primary_from_kind(term) :: id
  def primary_from_kind(kind), do: kind |> infer_from_kind() |> hd()

  @doc """
  Keep only the valid, distinct ids of `ids` (at most two), preserving order.
  """
  @spec normalize(term) :: [id]
  def normalize(ids) when is_list(ids) do
    ids |> Enum.filter(&valid?/1) |> Enum.uniq() |> Enum.take(2)
  end

  def normalize(_), do: []

  defp field(id, key) do
    case get(id) do
      nil -> nil
      type -> Map.fetch!(type, key)
    end
  end
end
