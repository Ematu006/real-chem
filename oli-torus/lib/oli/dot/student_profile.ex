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
  """

  defstruct user_id: nil, cluster_key: nil, learning_style: [], struggling: []

  @type t :: %__MODULE__{}

  @doc "A JSON-safe copy stored alongside each assistant reply."
  def snapshot(%__MODULE__{} = profile) do
    profile |> Map.from_struct() |> Jason.encode!() |> Jason.decode!()
  end

  def struggling_entry(%__MODULE__{struggling: struggling}, topic_id) do
    Enum.find(struggling, &(&1.topic == topic_id))
  end

  def learns?(%__MODULE__{learning_style: style}, tag), do: tag in style
end
