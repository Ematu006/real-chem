defmodule Oli.QuestionBank.Question do
  @moduledoc """
  A Question Bank question: a CHEM 8C multiple-choice activity (see
  `question-banks/toruspack.py`) plus the unit, concept and kind from the
  generated question map (`priv/question_bank/question_map.json`).

  `id` is the stable `qb:<bank>:<slug>` key, so a profile survives the
  activity being re-synced into a new revision.
  """

  alias Oli.Resources.Revision

  defstruct [
    :id,
    :resource_id,
    :concept,
    :unit,
    :kind,
    :stem,
    :choices,
    :correct_choice,
    :feedback
  ]

  @type t :: %__MODULE__{}

  @doc "The generated question map: `%{\"units\" => ..., \"questions\" => ...}`."
  @spec question_map() :: map
  def question_map do
    case :persistent_term.get({__MODULE__, :question_map}, nil) do
      nil ->
        map = load_question_map()
        :persistent_term.put({__MODULE__, :question_map}, map)
        map

      map ->
        map
    end
  end

  defp load_question_map do
    path = Application.app_dir(:oli, "priv/question_bank/question_map.json")

    with {:ok, json} <- File.read(path),
         {:ok, map} <- Jason.decode(json) do
      map
    else
      _ -> %{"units" => %{}, "questions" => %{}}
    end
  end

  @doc """
  The concepts that belong to `unit` (a string like `"3"`), from the question
  map. Used to keep a unit's recommendation about that unit's own concepts.
  """
  @spec concepts_for_unit(String.t(), map) :: MapSet.t(String.t())
  def concepts_for_unit(unit, map \\ question_map()) do
    unit = to_string(unit)

    for {_key, %{"unit" => u, "concept" => concept}} <- map["questions"],
        to_string(u) == unit,
        into: MapSet.new(),
        do: concept
  end

  @doc "Unit number (as a string) => unit title."
  @spec unit_titles() :: %{String.t() => String.t()}
  def unit_titles, do: question_map()["units"]

  @doc """
  Build a question from an activity revision, or `nil` if the revision is not a
  mapped Question Bank question or is not a parseable multiple-choice model.
  """
  @spec from_revision(Revision.t(), map) :: t | nil
  def from_revision(%Revision{legacy: %{id: key}} = revision, %{"questions" => questions})
      when is_binary(key) do
    with %{"unit" => unit, "concept" => concept} = meta <- Map.get(questions, key),
         %{"stem" => stem, "choices" => choices} = model when is_list(choices) <- revision.content,
         correct when is_binary(correct) <- correct_choice(model) do
      %__MODULE__{
        id: key,
        resource_id: revision.resource_id,
        concept: concept,
        unit: to_string(unit),
        kind: meta["kind"],
        stem: stem["content"] || [],
        choices: Enum.map(choices, &%{id: &1["id"], content: &1["content"] || []}),
        correct_choice: correct,
        feedback: feedback(model)
      }
    else
      _ -> nil
    end
  end

  def from_revision(_revision, _map), do: nil

  @doc "The id of the choice the activity marks correct, or `nil`."
  @spec correct_choice(map) :: String.t() | nil
  def correct_choice(%{"authoring" => %{"parts" => [%{"responses" => responses} | _]}}) do
    Enum.find_value(responses, fn
      %{"correct" => true, "rule" => rule} ->
        case Regex.run(~r/input like \{([^}]+)\}/, rule) do
          [_, id] -> id
          _ -> nil
        end

      _ ->
        nil
    end)
  end

  def correct_choice(_), do: nil

  @doc "True when `choice` is this question's correct choice."
  @spec correct?(t, String.t()) :: boolean
  def correct?(%__MODULE__{correct_choice: correct}, choice), do: choice == correct

  @doc "Light-weight candidate map for `Oli.QuestionBank.Selector`."
  @spec candidate(t) :: map
  def candidate(%__MODULE__{} = q),
    do: %{id: q.id, concept: q.concept, kind: q.kind, unit: q.unit}

  # The banks carry one shared explanation, shown whatever was chosen (as in
  # Canvas). Take it from the correct response's feedback and drop the leading
  # "Correct." verdict paragraph, which would read wrong after a miss.
  defp feedback(%{"authoring" => %{"parts" => [%{"responses" => responses} | _]}}) do
    Enum.find_value(responses, [], fn
      %{"correct" => true, "feedback" => %{"content" => [_verdict | explanation]}} -> explanation
      _ -> nil
    end)
  end

  defp feedback(_), do: []
end
