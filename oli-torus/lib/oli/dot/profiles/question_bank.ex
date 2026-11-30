defmodule Oli.Dot.Profiles.QuestionBank do
  @moduledoc """
  DOT's student profile, built from the student's real adaptive Question Bank
  history instead of a fixture.

  It reads, without writing anything (a student who never opened the Question
  Bank has no rows, and none are created):

    * `question_bank_profiles`: the per-concept mastery model, the learning style
      (`Oli.QuestionBank.Style`) and the per-unit diagnostic, checkpoint and gain;
    * `question_bank_responses`: every answer, for per-unit accuracy and for the
      questions the student most recently got wrong.

  The result is an `Oli.Dot.StudentProfile`:

    * `:struggling`: concepts the student has answered with mastery below 0.6,
      weakest first (up to 5). `:topic` is the concept key (for example
      `"bank_aldol"`), `:label` a readable name, and `:missed` the questions still
      wrong on the latest try, each with a link to that unit's practice page.
    * `:strengths`: concepts answered at least 3 times with mastery of 0.75 or more.
    * `:units`: one entry per Question Bank unit with answers given, accuracy,
      diagnostic, checkpoint and gain.
    * `:learning_style` / `:style_notes`: tags and plain sentences from the style
      signals. They stay empty until the student has answered 4 questions.
    * `:cluster_key`: `<pace>-<hints>-<gap>`, a coarse label so students who learn
      alike share a key, for example `steady-independent-mechanism-gap`
      (pace: `fast`, `steady` or `deliberate`; hints: `hint-seeker` or
      `independent`; gap: `<kind>-gap` for the weakest question kind, else
      `balanced`). Under 4 answers it is `new-learner`.

  The learning-type fields come from `Oli.QuestionBank.LearningProfile`:
  `:learning_types` (the student's custom choice when they set one, else the AI's),
  `:ai_summary`, `:tutoring_guidance`, `:chat_struggles` and `:source_counts`.

  A student with no history, an admin previewing the section (no user) or a
  failed read all give an empty profile (`answered: 0`), never an error.
  """

  @behaviour Oli.Dot.Profiles

  import Ecto.Query, warn: false

  require Logger

  alias Oli.Dot.{QuestionSearch, StudentProfile}

  alias Oli.QuestionBank.{
    Classifier,
    LearningProfile,
    Mastery,
    Profile,
    ProfileRecord,
    Question,
    Response,
    Style
  }

  alias Oli.Repo

  @weak_below 0.6
  @strong_at 0.75
  @strong_min_seen 3
  @max_struggling 5
  @max_strengths 3
  @max_missed 3
  @recent_responses 300

  @impl true
  def get(user, section) do
    with id when is_integer(id) <- user_id(user),
         section_id when is_integer(section_id) <- Map.get(section, :id) do
      build(id, section_id, Map.get(section, :slug))
    else
      _ -> empty(user_id(user))
    end
  rescue
    error in [Postgrex.Error, DBConnection.ConnectionError] ->
      Logger.warning("DOT could not read Question Bank history: #{Exception.message(error)}")
      empty(user_id(user))
  end

  defp user_id(%{id: id}), do: id
  defp user_id(_), do: nil

  defp empty(user_id) do
    %StudentProfile{
      user_id: user_id,
      source: :question_bank,
      cluster_key: "new-learner",
      units: units(Profile.new(), %{}, Question.unit_titles())
    }
  end

  # --- building -------------------------------------------------------------

  defp build(user_id, section_id, slug) do
    profile = load_profile(user_id, section_id)
    style = Style.summary(profile.style)
    titles = Question.unit_titles()

    %StudentProfile{
      user_id: user_id,
      source: :question_bank,
      answered: profile.answered,
      cluster_key: cluster_key(profile.answered, style),
      learning_style: style_tags(style),
      style_notes: style_notes(style),
      struggling: struggling(profile, still_missed(user_id, section_id), slug, titles),
      strengths: strengths(profile),
      units: units(profile, unit_stats(user_id, section_id), titles)
    }
    |> put_learning(Profile.learning(profile))
  end

  defp put_learning(%StudentProfile{} = student, %LearningProfile{} = lp) do
    effective = LearningProfile.effective(lp)
    text = Classifier.effective_text(lp)

    %{
      student
      | learning_types: learning_types(effective, lp),
        ai_summary: text.summary,
        tutoring_guidance: text.guidance,
        chat_struggles: chat_struggles(lp),
        source_counts: lp.source_counts
    }
  end

  defp learning_types(%{primary: nil}, _lp), do: nil

  defp learning_types(effective, lp) do
    %{
      mode: effective.mode,
      confidence: if(effective.mode == :custom, do: 1.0, else: lp.confidence),
      primary: type_entry(effective.primary),
      secondary: effective.secondary |> Enum.map(&type_entry/1) |> Enum.reject(&is_nil/1)
    }
  end

  defp type_entry(id) do
    case LearningProfile.type(id) do
      nil -> nil
      type -> %{id: type.id, name: type.name, description: type.short}
    end
  end

  defp chat_struggles(lp) do
    lp.chat_struggles
    |> Enum.sort_by(fn {concept, count} -> {-count, concept} end)
    |> Enum.take(@max_struggling)
    |> Enum.map(fn {concept, count} ->
      %{topic: concept, label: QuestionSearch.concept_label(concept), count: count}
    end)
  end

  defp load_profile(user_id, section_id) do
    case Repo.get_by(ProfileRecord, user_id: user_id, section_id: section_id) do
      nil -> Profile.new()
      record -> Profile.from_map(record.data)
    end
  end

  # `%{unit => {answered, correct}}` over every response the student has given.
  defp unit_stats(user_id, section_id) do
    from(r in Response,
      where: r.user_id == ^user_id and r.section_id == ^section_id,
      group_by: r.unit,
      select: {r.unit, count(r.id), filter(count(r.id), r.correct == true)}
    )
    |> Repo.all()
    |> Map.new(fn {unit, answered, correct} -> {unit, {answered, correct}} end)
  end

  # Questions whose most recent answer was wrong, newest first, grouped by concept.
  defp still_missed(user_id, section_id) do
    from(r in Response,
      where: r.user_id == ^user_id and r.section_id == ^section_id,
      order_by: [desc: r.id],
      limit: ^@recent_responses,
      select: {r.concept, r.question_key, r.unit, r.correct}
    )
    |> Repo.all()
    |> Enum.uniq_by(fn {_concept, key, _unit, _correct} -> key end)
    |> Enum.reject(fn {_concept, _key, _unit, correct} -> correct end)
    |> Enum.group_by(
      fn {concept, _key, _unit, _correct} -> concept end,
      fn {_concept, key, unit, _correct} -> %{key: key, unit: unit} end
    )
  end

  defp struggling(profile, missed_by_concept, slug, titles) do
    profile.concepts
    |> Enum.filter(fn {_concept, m} -> m.seen > 0 and Mastery.mean(m) < @weak_below end)
    |> Enum.sort_by(fn {concept, m} -> {Mastery.mean(m), -m.seen, concept} end)
    |> Enum.take(@max_struggling)
    |> Enum.map(fn {concept, m} ->
      weak_entry(concept, m, Map.get(missed_by_concept, concept, []), slug, titles)
    end)
  end

  defp weak_entry(concept, mastery, missed, slug, titles) do
    unit = unit_for(concept, missed)

    %{
      topic: concept,
      label: QuestionSearch.concept_label(concept),
      unit: unit,
      unit_title: titles[unit],
      mastery: Float.round(Mastery.mean(mastery), 2),
      seen: mastery.seen,
      missed:
        missed |> Enum.take(@max_missed) |> Enum.map(&missed_item(&1, concept, slug, titles))
    }
  end

  # The unit of the latest miss, else the unit the concept is mostly asked in.
  defp unit_for(_concept, [%{unit: unit} | _]), do: unit
  defp unit_for(concept, []), do: concept |> QuestionSearch.units_for_concept() |> List.first()

  defp missed_item(%{key: key, unit: unit}, concept, slug, titles) do
    title =
      case QuestionSearch.get(key) do
        %{title: title} -> title
        nil -> key
      end

    %{
      title: title,
      unit: QuestionSearch.unit_label(unit, titles[unit]),
      href: QuestionSearch.practice_href(slug, unit),
      concept: concept,
      question_id: key
    }
  end

  defp strengths(profile) do
    profile.concepts
    |> Enum.filter(fn {_concept, m} ->
      m.seen >= @strong_min_seen and Mastery.mean(m) >= @strong_at
    end)
    |> Enum.sort_by(fn {concept, m} -> {-Mastery.mean(m), concept} end)
    |> Enum.take(@max_strengths)
    |> Enum.map(fn {concept, m} ->
      %{
        topic: concept,
        label: QuestionSearch.concept_label(concept),
        mastery: Float.round(Mastery.mean(m), 2)
      }
    end)
  end

  defp units(profile, stats, titles) do
    titles
    |> Enum.sort_by(fn {unit, _title} -> {String.length(unit), unit} end)
    |> Enum.map(fn {unit, title} ->
      history = Map.get(profile.unit_history, unit, %{})
      {answered, correct} = Map.get(stats, unit, {0, 0})

      %{
        unit: unit,
        title: title,
        answered: answered,
        correct: correct,
        accuracy: ratio(correct, answered),
        diagnostic: round2(history["diagnostic"]),
        checkpoint: round2(history["checkpoint"]),
        gain: round2(history["gain"]),
        state: profile |> Oli.QuestionBank.unit_state(unit) |> Atom.to_string()
      }
    end)
  end

  defp ratio(_correct, 0), do: nil
  defp ratio(correct, answered), do: Float.round(correct / answered, 2)

  defp round2(n) when is_number(n), do: Float.round(n * 1.0, 2)
  defp round2(_), do: nil

  # --- learning style -------------------------------------------------------

  defp cluster_key(answered, style) when answered < 4 or map_size(style) == 0, do: "new-learner"

  defp cluster_key(_answered, style) do
    hints = if style.needs_hints, do: "hint-seeker", else: "independent"

    gap =
      case style.weakest_kind do
        nil -> "balanced"
        kind -> "#{kind}-gap"
      end

    Enum.join([style.pace, hints, gap], "-")
  end

  defp style_tags(style) when map_size(style) == 0, do: []

  defp style_tags(style) do
    [
      style.needs_hints && "worked_examples",
      style.learns_from_mistakes && "learns_from_mistakes",
      style.reading_helps == true && "reads_first",
      pace_tag(style.pace),
      style.strongest_kind && "strong_#{style.strongest_kind}",
      style.weakest_kind && "weak_#{style.weakest_kind}"
    ]
    |> Enum.filter(&is_binary/1)
  end

  defp pace_tag(:fast), do: "fast_paced"
  defp pace_tag(:deliberate), do: "deliberate"
  defp pace_tag(_), do: "steady_pace"

  defp style_notes(style) when map_size(style) == 0, do: []

  defp style_notes(style) do
    [
      pace_note(style.pace),
      hints_note(style.needs_hints),
      mistakes_note(style.learns_from_mistakes),
      reading_note(style.reading_helps),
      kind_note(style.strongest_kind, style.weakest_kind)
    ]
    |> Enum.reject(&is_nil/1)
  end

  defp pace_note(:fast), do: "You tend to answer quickly."
  defp pace_note(:deliberate), do: "You take your time on each question."
  defp pace_note(_), do: nil

  defp hints_note(true), do: "You lean on hints, so worked examples suit you."
  defp hints_note(_), do: nil

  defp mistakes_note(true),
    do: "You usually fix a wrong answer on the next try, so you learn well from explanations."

  defp mistakes_note(_), do: nil

  defp reading_note(true), do: "You do better after reading the lesson page first."
  defp reading_note(_), do: nil

  defp kind_note(nil, nil), do: nil

  defp kind_note(strong, nil),
    do: "#{String.capitalize(strong)} questions are your strongest type."

  defp kind_note(nil, weak),
    do: "#{String.capitalize(weak)} questions are your weakest type."

  defp kind_note(strong, weak) do
    "#{String.capitalize(strong)} questions are your strongest type and " <>
      "#{weak} questions your weakest."
  end
end
