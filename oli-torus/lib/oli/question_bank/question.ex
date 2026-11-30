defmodule Oli.QuestionBank.Question do
  @moduledoc """
  A Question Bank question: a CHEM 8C multiple-choice activity (see
  `question-banks/toruspack.py`) plus the unit, concept and kind from the
  generated question map (`priv/question_bank/question_map.json`).

  `id` is the stable `qb:<bank>:<slug>` key, so a profile survives the
  activity being re-synced into a new revision.

  Every question also carries `learning_types` (one or two ids from
  `Oli.QuestionBank.LearningTypes`, primary first) and `primary_learning_type`.
  They come from the question map and fall back to
  `LearningTypes.infer_from_kind/1`.

  Besides the Canvas questions that live in Torus as activities
  (`source: :canvas`), the bank has authored learning-type variants
  (`source: :learning_type_variant`, ids `qb:lt:u<unit>:<concept>:<type>:<slug>`)
  that are loaded from `priv/question_bank/learning_type_variants.json`, see
  `variant_questions/0` and `merge_with_variants/1`. Variants have no
  `resource_id` and carry their own `hints`.
  """

  alias Oli.QuestionBank.LearningTypes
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
    :feedback,
    :primary_learning_type,
    learning_types: [],
    hints: [],
    source: :canvas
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
      {primary, types} = learning_types_for(meta)

      %__MODULE__{
        id: key,
        resource_id: revision.resource_id,
        concept: concept,
        unit: to_string(unit),
        kind: meta["kind"],
        stem: stem["content"] || [],
        choices: Enum.map(choices, &%{id: &1["id"], content: &1["content"] || []}),
        correct_choice: correct,
        feedback: feedback(model),
        primary_learning_type: primary,
        learning_types: types,
        source: :canvas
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
    do: %{
      id: q.id,
      concept: q.concept,
      kind: q.kind,
      unit: q.unit,
      learning_types: q.learning_types,
      primary_learning_type: q.primary_learning_type
    }

  @doc """
  The learning types of a question-map entry as `{primary, types}`: the tagged
  `primary_learning_type` and `learning_types` when they are valid, otherwise
  inferred from the entry's `kind` (see `LearningTypes.infer_from_kind/1`).
  `types` always starts with `primary` and has at most two ids.
  """
  @spec learning_types_for(map) :: {LearningTypes.id(), [LearningTypes.id()]}
  def learning_types_for(meta) when is_map(meta) do
    primary =
      if LearningTypes.valid?(meta["primary_learning_type"]), do: meta["primary_learning_type"]

    types = LearningTypes.normalize(meta["learning_types"])

    cond do
      primary -> {primary, Enum.take([primary | List.delete(types, primary)], 2)}
      types != [] -> {hd(types), types}
      true -> infer(meta["kind"])
    end
  end

  defp infer(kind) do
    types = LearningTypes.infer_from_kind(kind)
    {hd(types), types}
  end

  @doc """
  The authored learning-type variant questions, as `%Question{}` structs
  (`source: :learning_type_variant`, no `resource_id`). Loaded once from
  `priv/question_bank/learning_type_variants.json` and cached.
  """
  @spec variant_questions() :: [t]
  def variant_questions do
    case :persistent_term.get({__MODULE__, :variants}, nil) do
      nil ->
        variants = load_variants()
        :persistent_term.put({__MODULE__, :variants}, variants)
        variants

      variants ->
        variants
    end
  end

  defp load_variants do
    path = Application.app_dir(:oli, "priv/question_bank/learning_type_variants.json")

    with {:ok, json} <- File.read(path),
         {:ok, %{"questions" => questions}} when is_list(questions) <- Jason.decode(json) do
      questions
      |> Enum.map(&variant/1)
      |> Enum.reject(&is_nil/1)
      |> Enum.uniq_by(& &1.id)
    else
      _ -> []
    end
  end

  defp variant(%{"id" => id, "unit" => unit, "concept" => concept, "choices" => choices} = v)
       when is_binary(id) and is_list(choices) do
    {primary, types} = learning_types_for(v)

    %__MODULE__{
      id: id,
      resource_id: nil,
      concept: concept,
      unit: to_string(unit),
      kind: v["kind"],
      stem: v["stem"] || [],
      choices: Enum.map(choices, &%{id: &1["id"], content: &1["content"] || []}),
      correct_choice: v["correct_choice"],
      feedback: v["feedback"] || [],
      hints: Enum.filter(v["hints"] || [], &is_binary/1),
      primary_learning_type: primary,
      learning_types: types,
      source: :learning_type_variant
    }
  end

  defp variant(_), do: nil

  @doc """
  Add the learning-type variants to the Canvas questions of a section.

  Takes a list of questions (returns a list) or a map of unit => questions
  (returns a map), and drops any variant whose `id` is already present, so a
  Canvas question always wins. A section with no Canvas questions at all is left
  empty: variants supplement a section that has the Question Bank, they do not
  create one.

  Set `variants: false` in the `Oli.QuestionBank` application config to turn the
  variants off (used by tests that count a section's questions).
  """
  @spec merge_with_variants([t] | %{String.t() => [t]}) :: [t] | %{String.t() => [t]}
  def merge_with_variants(questions) when is_list(questions) do
    case questions do
      [] ->
        []

      _ ->
        if variants_enabled?(),
          do: Enum.uniq_by(questions ++ variant_questions(), & &1.id),
          else: questions
    end
  end

  def merge_with_variants(by_unit) when is_map(by_unit) do
    if map_size(by_unit) == 0 or not variants_enabled?() do
      by_unit
    else
      by_unit
      |> Map.values()
      |> List.flatten()
      |> merge_with_variants()
      |> Enum.group_by(& &1.unit)
    end
  end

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

  defp variants_enabled?, do: Application.get_env(:oli, Oli.QuestionBank, [])[:variants] != false
end
