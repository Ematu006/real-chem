defmodule Oli.QuestionBank.Advisor do
  @moduledoc """
  The seam where an AI model plugs into the Question Bank.

  The algorithm (mastery, style, strategy, selection) never needs AI. An
  *advisor* only adds the human-sounding layer on top: a short explanation
  after a question, and a study recommendation for a unit.

    * `Oli.QuestionBank.Advisor.Heuristic` - the default. Deterministic
      text built from the profile. No network, no key.
    * `Oli.QuestionBank.Advisor.Claude` - asks a registered model (see
      `Oli.GenAI.Completions`) for the same text. Disabled until a model is
      configured; any failure falls back to the heuristic advisor.

  Pick the advisor with `config :oli, Oli.QuestionBank, advisor: Module`, or
  set `question_bank_model_id` to a registered model id to enable Claude. Call
  `explain/3` and `recommend/2` here, not the modules directly: they always
  return text.
  """

  alias Oli.QuestionBank.Advisor.Heuristic
  alias Oli.QuestionBank.{Profile, Question}

  @type result :: %{correct: boolean, chosen: String.t() | nil}

  @callback explain(Profile.t(), Question.t(), result) :: {:ok, String.t()} | {:error, term}
  @callback recommend(Profile.t(), unit :: String.t()) :: {:ok, String.t()} | {:error, term}

  @doc "A short note to show beside the answer feedback."
  @spec explain(Profile.t(), Question.t(), result) :: String.t()
  def explain(profile, question, result) do
    case safely(fn -> advisor().explain(profile, question, result) end) do
      {:ok, text} when is_binary(text) -> text
      _ -> unwrap(Heuristic.explain(profile, question, result))
    end
  end

  @doc "A study recommendation for the unit, from the student's profile."
  @spec recommend(Profile.t(), String.t()) :: String.t()
  def recommend(profile, unit) do
    case safely(fn -> advisor().recommend(profile, unit) end) do
      {:ok, text} when is_binary(text) -> text
      _ -> unwrap(Heuristic.recommend(profile, unit))
    end
  end

  @doc "The configured advisor module (heuristic unless Claude is enabled)."
  @spec advisor() :: module
  def advisor do
    config = Application.get_env(:oli, Oli.QuestionBank, [])

    cond do
      config[:advisor] -> config[:advisor]
      config[:question_bank_model_id] -> Oli.QuestionBank.Advisor.Claude
      true -> Heuristic
    end
  end

  defp unwrap({:ok, text}), do: text

  # An AI call must never break the practice page.
  defp safely(fun) do
    fun.()
  rescue
    error -> {:error, error}
  catch
    :exit, reason -> {:error, reason}
  end
end
