defmodule Oli.Dot.StudentProfile do
  @moduledoc """
  The per-student learning profile DOT uses to tailor replies.

  The real profile is still being built. This struct is the contract DOT reads;
  swap the source by pointing `:dot_profiles` at a module implementing
  `Oli.Dot.Profiles`.

    * `:cluster_key` - label for the group of similar profiles this student falls in
      (used later to bundle resources per group and compare DOT responses across students).
    * `:learning_style` - tags such as `"visual"`, `"worked_examples"`, `"analogies"`.
    * `:struggling` - one entry per weak topic:
      `%{topic: "periodic_table", label: "Periodic Trends", missed: [%{title: _, unit: _, href: _}]}`.
      `:topic` matches the topic ids used by the responder.

  The fields below are filled by `Oli.Dot.Profiles.QuestionBank` (the stub leaves
  them at their defaults):

    * `:source` - `:stub` or `:question_bank`.
    * `:answered` - how many Question Bank answers the profile is built from
      (0 means no history yet).
    * `:style_notes` - plain sentences describing how the student learns.
    * `:strengths` - `%{topic: concept, label: _, mastery: 0.0..1.0}` for concepts they handle well.
    * `:units` - per-unit summary:
      `%{unit: "2", title: _, answered: _, correct: _, accuracy: 0.0..1.0 | nil,
      diagnostic: _, checkpoint: _, gain: _, state: "not_started" | "diagnostic_done" | "rechecked"}`.

  In QB-built profiles each `:struggling` entry also carries `:unit`, `:unit_title`,
  `:mastery` and `:seen`, and each `:missed` item a `:concept`.
  """

  defstruct user_id: nil,
            cluster_key: nil,
            learning_style: [],
            struggling: [],
            source: :stub,
            answered: 0,
            style_notes: [],
            strengths: [],
            units: []

  @type t :: %__MODULE__{}

  @doc "A JSON-safe copy stored alongside each assistant reply."
  def snapshot(%__MODULE__{} = profile) do
    profile |> Map.from_struct() |> Jason.encode!() |> Jason.decode!()
  end

  def struggling_entry(%__MODULE__{struggling: struggling}, topic_id) do
    Enum.find(struggling, &(&1.topic == topic_id))
  end

  def learns?(%__MODULE__{learning_style: style}, tag), do: tag in style

  @doc "True when the profile is built from real Question Bank answers."
  def has_history?(%__MODULE__{source: :question_bank, answered: n}) when n > 0, do: true
  def has_history?(_), do: false
end
