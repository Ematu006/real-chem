defmodule Oli.Dot.ProfileNarrative do
  @moduledoc """
  Turns an `Oli.Dot.StudentProfile` into words.

    * `progress_reply/3` is the scripted answer to "where am I weak?" and "how do I
      learn best?": the weakest concepts with the questions still missed, strengths,
      learning style, accuracy by unit and links to read and practice.
    * `prompt_context/1` is the same facts as compact text for an LLM prompt, so the
      model explains the student's real history instead of guessing.

  The prompt also carries the student's **primary and secondary learning types**
  (`Oli.QuestionBank.LearningProfile`), the AI summary of how they learn, the
  **tutoring guidance** DOT must follow, and the **struggles DOT has noticed in chat**.

  Both only report what the profile holds. With no Question Bank history they say
  so and point at the diagnostic rather than inventing weaknesses.
  """

  alias Oli.Dot
  alias Oli.Dot.{Links, QuestionSearch, StudentProfile}

  @doc """
  Markdown reply describing the student's weaknesses and learning style, ending
  with links from `suggestion` (see `Oli.Dot.Links.suggest/4`).
  """
  @spec progress_reply(StudentProfile.t(), String.t() | nil, Links.suggestion()) :: String.t()
  def progress_reply(%StudentProfile{struggling: [], answered: 0} = profile, slug, suggestion) do
    case Dot.question_bank_enabled?() do
      true -> no_history(profile, slug, suggestion)
      false -> "I don't have any practice history for you yet, so I can't say where you are weak."
    end
  end

  def progress_reply(%StudentProfile{} = profile, _slug, suggestion) do
    [
      intro(profile),
      weaknesses(profile),
      strengths(profile),
      learning_style(profile),
      learning_type(profile),
      by_unit(profile),
      next_steps(suggestion),
      "Which of these do you want to start with?"
    ]
    |> Enum.reject(&is_nil/1)
    |> Enum.join("\n\n")
  end

  @doc "The profile as compact plain text for a model prompt."
  @spec prompt_context(StudentProfile.t()) :: String.t()
  def prompt_context(%StudentProfile{} = profile) do
    [
      "Source: #{profile.source}; Question Bank answers so far: #{profile.answered}; " <>
        "learner cluster: #{profile.cluster_key || "unknown"}",
      prompt_weak(profile),
      prompt_strong(profile),
      prompt_style(profile),
      prompt_learning_types(profile),
      prompt_chat_struggles(profile),
      prompt_units(profile)
    ]
    |> Enum.reject(&is_nil/1)
    |> Enum.join("\n")
  end

  # --- scripted reply -------------------------------------------------------

  defp no_history(_profile, slug, suggestion) do
    link = Links.markdown_link("Question Bank", QuestionSearch.practice_href(slug, nil))

    start =
      case suggestion.practice do
        [] -> "Open the #{link} and take a unit diagnostic (10 questions)."
        _ -> "Take a unit diagnostic (10 questions) in the #{link}."
      end

    "I don't have any Question Bank history for you yet, so I can't tell where you are weak or how you learn best. " <>
      start <>
      " After a few answers I can point at the concepts to work on and the way you learn."
  end

  defp intro(%StudentProfile{source: :question_bank, answered: n}),
    do: "Here is what your Question Bank work shows so far (#{n} #{plural(n, "answer")})."

  defp intro(_profile), do: "Here is what I can see from the problems you have missed so far."

  defp weaknesses(%StudentProfile{struggling: []}),
    do: "Nothing stands out as weak right now. Keep going and I will watch for patterns."

  defp weaknesses(%StudentProfile{struggling: struggling}) do
    lines = Enum.map(struggling, &"- #{weak_line(&1)}")
    "**Where you are struggling**\n" <> Enum.join(lines, "\n")
  end

  defp weak_line(entry) do
    "**#{entry.label}**" <> weak_unit(entry) <> weak_mastery(entry) <> weak_missed(entry)
  end

  defp weak_unit(%{unit_title: title}) when is_binary(title), do: " (#{title})"
  defp weak_unit(%{unit: unit}) when is_binary(unit), do: " (#{unit})"
  defp weak_unit(_entry), do: ""

  defp weak_mastery(%{mastery: mastery, seen: seen}) when is_number(mastery),
    do: ": about #{pct(mastery)}% mastery over #{seen} #{plural(seen, "try", "tries")}"

  defp weak_mastery(_entry), do: ""

  defp weak_missed(%{missed: [_ | _] = missed}) do
    titles = missed |> Enum.take(2) |> Enum.map_join(", ", &"\"#{&1.title}\"")
    ". Still missing: #{titles}"
  end

  defp weak_missed(_entry), do: ""

  defp strengths(%StudentProfile{strengths: []}), do: nil

  defp strengths(%StudentProfile{strengths: strengths}),
    do: "You are solid on #{Enum.map_join(strengths, ", ", & &1.label)}."

  defp learning_style(%StudentProfile{style_notes: [_ | _] = notes}),
    do: "**How you learn**\n" <> Enum.join(notes, " ")

  defp learning_style(%StudentProfile{source: :question_bank, answered: n}) when n < 4,
    do: "I need at least 4 answers before I can say how you learn best."

  defp learning_style(_profile), do: nil

  defp learning_type(%StudentProfile{learning_types: %{primary: %{} = primary} = types} = profile) do
    secondary =
      case types.secondary do
        [] -> ""
        list -> " with #{Enum.map_join(list, " and ", & &1.name)} as backup"
      end

    how = if types.mode == :custom, do: "You chose", else: "It looks like"
    summary = if profile.ai_summary, do: " " <> profile.ai_summary, else: ""

    "**Your learning type**
#{how} #{primary.name}#{secondary} fits you best: #{primary.description}#{summary}"
  end

  defp learning_type(_profile), do: nil

  defp by_unit(%StudentProfile{units: units}) do
    case Enum.filter(units, &(&1.answered > 0)) do
      [] ->
        nil

      started ->
        parts =
          Enum.map_join(started, ", ", &"Unit #{&1.unit} #{pct(&1.accuracy)}% (#{&1.answered})")

        "**Accuracy by unit** (answers in brackets): " <> parts
    end
  end

  defp next_steps(%{pages: [], practice: []}), do: nil

  defp next_steps(%{pages: pages, practice: practice}) do
    reading = Enum.map(pages, &"- Read #{Links.markdown_link(&1["title"], &1["href"])}")
    practicing = Enum.map(practice, &"- Practice #{Links.markdown_link(&1["title"], &1["href"])}")
    "**Where to go next**\n" <> Enum.join(reading ++ practicing, "\n")
  end

  # --- prompt text ----------------------------------------------------------

  defp prompt_weak(%StudentProfile{struggling: []}), do: "Weak concepts: none recorded yet."

  defp prompt_weak(%StudentProfile{struggling: struggling}) do
    lines =
      Enum.map(struggling, fn entry ->
        "- #{weak_line(entry)}"
      end)

    "Weak concepts:\n" <> Enum.join(lines, "\n")
  end

  defp prompt_strong(%StudentProfile{strengths: []}), do: nil

  defp prompt_strong(%StudentProfile{strengths: strengths}),
    do: "Strong concepts: " <> Enum.map_join(strengths, ", ", & &1.label)

  defp prompt_style(%StudentProfile{style_notes: [], learning_style: []}),
    do: "Learning style: not enough answers to tell yet."

  defp prompt_style(%StudentProfile{style_notes: notes, learning_style: tags}),
    do: "Learning style: #{Enum.join(notes, " ")} (tags: #{Enum.join(tags, ", ")})"

  defp prompt_learning_types(%StudentProfile{learning_types: nil}),
    do: "Learning types: not enough evidence yet to say; explain clearly and ask what helps."

  defp prompt_learning_types(%StudentProfile{learning_types: types} = profile) do
    secondary =
      case types.secondary do
        [] -> "none"
        list -> Enum.map_join(list, "; ", &"#{&1.name} (#{&1.description})")
      end

    [
      "Primary learning type: #{types.primary.name} (#{types.primary.description})",
      "Secondary learning types: #{secondary}",
      "Set by: #{if types.mode == :custom, do: "the student's own choice", else: "AI auto-detect (confidence #{pct(types.confidence)}%)"}",
      profile.ai_summary && "AI summary: #{profile.ai_summary}",
      profile.tutoring_guidance && "Tutoring guidance: #{profile.tutoring_guidance}"
    ]
    |> Enum.filter(&is_binary/1)
    |> Enum.join("
")
  end

  defp prompt_chat_struggles(%StudentProfile{chat_struggles: []}), do: nil

  defp prompt_chat_struggles(%StudentProfile{chat_struggles: struggles}) do
    "DOT-detected struggles (the student voiced confusion in chat): " <>
      Enum.map_join(struggles, "; ", &"#{&1.label} (#{&1.count}x)")
  end

  defp prompt_units(%StudentProfile{units: units}) do
    case Enum.filter(units, &(&1.answered > 0)) do
      [] ->
        nil

      started ->
        "Accuracy by unit: " <>
          Enum.map_join(started, "; ", &"Unit #{&1.unit} (#{&1.title}) #{pct(&1.accuracy)}%")
    end
  end

  defp pct(nil), do: 0
  defp pct(ratio), do: round(ratio * 100)

  defp plural(1, word), do: word
  defp plural(_n, word), do: word <> "s"

  defp plural(1, word, _many), do: word
  defp plural(_n, _word, many), do: many
end
