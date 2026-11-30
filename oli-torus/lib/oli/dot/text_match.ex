defmodule Oli.Dot.TextMatch do
  @moduledoc """
  Small keyword matcher DOT uses to find course pages and Question Bank
  problems that relate to a student's message.

  Text is lowercased, split into words, stripped of filler words and lightly
  stemmed (plural `s` / `ies`), so "amines" matches "Amine Synthesis". It is
  deliberately simple and deterministic: no model, no network.
  """

  @stop ~w(the and for with that this what why how does did can you your are was were from have has
           into about help need please explain give show tell any some more new another one two
           problem problems question questions practice quiz test study review learn work topic
           chapter unit section class course page lesson like want make get got let know)

  @doc "Distinct, stemmed, non-filler words of `text`."
  @spec tokens(String.t() | nil) :: [String.t()]
  def tokens(nil), do: []

  def tokens(text) when is_binary(text) do
    text
    |> String.downcase()
    |> String.split(~r/[^a-z0-9]+/, trim: true)
    |> Enum.reject(&(String.length(&1) < 3 or &1 in @stop))
    |> Enum.map(&stem/1)
    |> Enum.uniq()
  end

  @doc """
  How many of the `query` tokens appear in `target` (both lists of `tokens/1`).
  A token also matches a target word it is a prefix of, or that is a prefix of
  it, once the shorter one has at least five letters ("carboxyl" / "carboxylic").
  """
  @spec score([String.t()], [String.t()]) :: non_neg_integer
  def score(query, target) do
    Enum.count(query, fn q -> Enum.any?(target, &word_match?(q, &1)) end)
  end

  defp word_match?(a, a), do: true

  defp word_match?(a, b) do
    shorter = min(String.length(a), String.length(b))
    shorter >= 5 and (String.starts_with?(a, b) or String.starts_with?(b, a))
  end

  defp stem(token) do
    len = String.length(token)

    cond do
      len > 4 and String.ends_with?(token, "ies") ->
        String.slice(token, 0, len - 3) <> "y"

      len > 3 and String.ends_with?(token, "s") and not String.ends_with?(token, "ss") ->
        String.slice(token, 0, len - 1)

      true ->
        token
    end
  end
end
