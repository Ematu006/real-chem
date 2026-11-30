defmodule Oli.QuestionBank.Advisor.Heuristic do
  @moduledoc """
  The default, key-free advisor: plain-language text assembled from the
  student's profile. This is also what the Claude advisor falls back to, and
  the baseline to compare any AI wording against.
  """

  @behaviour Oli.QuestionBank.Advisor

  alias Oli.QuestionBank.{Mastery, Profile, Question}

  @impl true
  def explain(%Profile{} = profile, %Question{} = question, %{correct: correct}) do
    mastery = Map.get(profile.concepts, question.concept, Mastery.new())

    text =
      cond do
        correct and mastery.streak >= 3 ->
          "Right again. #{label(question.concept)} looks solid, so it will show up less often."

        correct ->
          "Right. This counts toward #{label(question.concept)}."

        mastery.seen > 1 and Mastery.mean(mastery) < 0.5 ->
          "Not this time. #{label(question.concept)} is still a weak spot, so expect a few more of these."

        true ->
          "Not this time. Read the explanation, then #{label(question.concept)} will come back later for another try."
      end

    {:ok, text}
  end

  @impl true
  def recommend(%Profile{} = profile, unit), do: recommend(profile, unit, nil)

  @doc """
  Recommendation for `unit`. Only concepts that belong to that unit are
  named. `unit_concepts` is a set of concept keys; `nil` means the question
  map's concepts for the unit. Passing it directly keeps this testable
  without the map.
  """
  @spec recommend(Profile.t(), String.t(), MapSet.t(String.t()) | nil) :: {:ok, String.t()}
  def recommend(%Profile{} = profile, unit, unit_concepts) do
    in_unit = unit_concepts || Question.concepts_for_unit(unit)

    seen_in_unit =
      for {concept, m} <- profile.concepts,
          m.seen > 0,
          MapSet.member?(in_unit, concept),
          do: {concept, Mastery.mean(m)}

    weakest =
      seen_in_unit
      |> Enum.sort_by(&elem(&1, 1))
      |> Enum.take(2)
      |> Enum.filter(&(elem(&1, 1) < 0.6))

    parts =
      [
        weakest_text(weakest),
        style_text(Oli.QuestionBank.Style.summary(profile.style))
      ]
      |> Enum.reject(&is_nil/1)

    text =
      case parts do
        [] -> "Keep going: a few more answers in Unit #{unit} and this will get specific to you."
        _ -> Enum.join(parts, " ")
      end

    {:ok, text}
  end

  defp weakest_text([]), do: nil

  defp weakest_text(weak) do
    names = weak |> Enum.map(fn {c, _} -> label(c) end) |> Enum.join(" and ")
    "Spend the next set on #{names}."
  end

  defp style_text(%{pace: :fast, weakest_kind: kind}) when is_binary(kind),
    do: "You answer quickly; slow down on #{kind} questions, which are your weakest type."

  defp style_text(%{weakest_kind: kind}) when is_binary(kind),
    do: "#{String.capitalize(kind)} questions are your weakest type, so they get extra attention."

  defp style_text(%{reading_helps: true}),
    do: "You do better after reading the lesson first, so skim the page before each set."

  defp style_text(_), do: nil

  @doc "Readable name for a concept key like `bank_aa_mechanism`."
  @spec label(String.t()) :: String.t()
  def label(concept) do
    concept
    |> String.replace_prefix("bank_", "")
    |> String.replace("_", " ")
  end
end
