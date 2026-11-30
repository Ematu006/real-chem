defmodule Oli.QuestionBank.Advisor.Claude do
  @moduledoc """
  AI advisor backed by a registered model through `Oli.GenAI.Completions`.

  OFF by default. It only runs when

      config :oli, Oli.QuestionBank, question_bank_model_id: <registered model id>

  names a model registered in Torus (admin > GenAI), whose API key lives in
  the database or runtime config, never in the repo. With no model id, or on
  any error, `Oli.QuestionBank.Advisor` falls back to the heuristic advisor.

  The model only phrases advice. It is given the profile's numbers and the
  question's own explanation, and is told not to introduce chemistry facts of
  its own, so answer keys stay the instructor's.
  """

  @behaviour Oli.QuestionBank.Advisor

  alias Oli.GenAI.Completions
  alias Oli.GenAI.Completions.{Message, RegisteredModel}
  alias Oli.QuestionBank.{Mastery, Profile, Question, Style}
  alias Oli.Repo

  @system """
  You are a study coach inside a general/organic chemistry course. Write two
  or three short, encouraging sentences. Use only the numbers and explanation
  you are given. Do not state any chemistry fact that is not in the
  explanation. Do not reveal answers to questions the student has not seen.
  """

  @impl true
  def explain(%Profile{} = profile, %Question{} = question, %{correct: correct}) do
    mastery = Map.get(profile.concepts, question.concept, Mastery.new())

    prompt = """
    Concept: #{question.concept}
    The student answered #{if correct, do: "correctly", else: "incorrectly"}.
    Estimated mastery of this concept: #{Float.round(Mastery.mean(mastery), 2)} after #{mastery.seen} answers.
    Course explanation of the answer: #{plain(question.feedback)}
    Write a short note for the student.
    """

    ask(prompt)
  end

  @impl true
  def recommend(%Profile{} = profile, unit) do
    weak =
      profile.concepts
      |> Enum.filter(fn {_c, m} -> m.seen > 0 end)
      |> Enum.sort_by(fn {_c, m} -> Mastery.mean(m) end)
      |> Enum.take(3)
      |> Enum.map_join("; ", fn {c, m} -> "#{c} (#{Float.round(Mastery.mean(m), 2)})" end)

    prompt = """
    Unit: #{unit}
    Weakest concepts with mastery 0-1: #{weak}
    Learning-style signals: #{inspect(Style.summary(profile.style))}
    Write a short study recommendation for the next practice set.
    """

    ask(prompt)
  end

  defp ask(prompt) do
    with %RegisteredModel{} = model <- model(),
         messages = [Message.new(:system, @system), Message.new(:user, prompt)],
         {:ok, %{"choices" => [%{"message" => %{"content" => text}} | _]}} when is_binary(text) <-
           Completions.generate(messages, [], model) do
      {:ok, String.trim(text)}
    else
      nil -> {:error, :not_configured}
      other -> {:error, other}
    end
  end

  defp model do
    case Application.get_env(:oli, Oli.QuestionBank, [])[:question_bank_model_id] do
      nil -> nil
      id -> Repo.get(RegisteredModel, id)
    end
  end

  # Flatten Slate content to plain text for the prompt.
  defp plain(nodes) when is_list(nodes),
    do: nodes |> Enum.map(&plain/1) |> Enum.join(" ") |> String.trim()

  defp plain(%{"text" => text}), do: text
  defp plain(%{"children" => children}), do: plain(children)
  defp plain(_), do: ""
end
