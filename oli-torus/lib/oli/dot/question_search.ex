defmodule Oli.Dot.QuestionSearch do
  @moduledoc """
  Finds Question Bank practice problems for DOT.

  Works from the generated question map (`Oli.QuestionBank.Question.question_map/0`,
  built by `question-banks/torus_question_map.py`): every question's stable
  `qb:<bank>:<slug>` key with its unit and concept. That map is in memory, so a
  search costs no database query. Titles come from the key's slug.

  The Question Bank page has no per-question URL, so every problem links to its
  unit's practice page (`/sections/<slug>/question_bank?unit=<n>`). Links are
  relative so they stay inside the app.

  To limit results to questions actually published in a section, pass
  `:available` (a set of question keys, for example the ids from
  `Oli.QuestionBank.questions_by_unit/1`) in the options.
  """

  alias Oli.Dot.TextMatch
  alias Oli.QuestionBank.Question

  @type entry :: %{
          id: String.t(),
          concept: String.t(),
          concept_label: String.t(),
          kind: String.t() | nil,
          unit: String.t(),
          unit_title: String.t() | nil,
          title: String.t()
        }

  @abbreviations %{
    "aa" => "amino acid",
    "nas" => "nucleophilic acyl substitution",
    "mech" => "mechanism",
    "exam1" => "exam 1"
  }

  @doc "Every question in the map as an `t:entry/0`, in a stable order."
  @spec catalog(map | nil) :: [entry]
  def catalog(map \\ nil) do
    map = map || Question.question_map()
    titles = map["units"] || %{}

    entries = for {id, meta} <- map["questions"] || %{}, is_map(meta), do: entry(id, meta, titles)

    Enum.sort_by(entries, & &1.id)
  end

  @doc "The entry for one question key, or `nil` when it is not in the map."
  @spec get(String.t()) :: entry | nil
  def get(id) do
    map = Question.question_map()

    case get_in(map, ["questions", id]) do
      %{} = meta -> entry(id, meta, map["units"] || %{})
      _ -> nil
    end
  end

  @doc """
  Questions that match `text`, best match first.

  Options: `:limit` (default 3), `:available` (set of keys to restrict to),
  `:exclude` (keys to leave out).
  """
  @spec search(String.t(), keyword) :: [entry]
  def search(text, opts \\ []) do
    query = TextMatch.tokens(text)

    case query do
      [] ->
        []

      _ ->
        opts
        |> candidates()
        |> Enum.map(&{score(query, &1), &1})
        |> Enum.filter(fn {score, _entry} -> score > 0 end)
        |> Enum.sort_by(fn {score, entry} -> {-score, entry.id} end)
        |> Enum.map(&elem(&1, 1))
        |> Enum.take(Keyword.get(opts, :limit, 3))
    end
  end

  @doc """
  Questions for one concept. Questions listed in `:prefer` (keys the student
  missed) come first. Options: `:limit` (default 2), `:available`, `:exclude`.
  """
  @spec for_concept(String.t(), keyword) :: [entry]
  def for_concept(concept, opts \\ []) do
    prefer = Keyword.get(opts, :prefer, [])

    opts
    |> candidates()
    |> Enum.filter(&(&1.concept == concept))
    |> Enum.sort_by(&{&1.id not in prefer, &1.id})
    |> Enum.take(Keyword.get(opts, :limit, 2))
  end

  @doc "Unit numbers (strings) whose questions test `concept`."
  @spec units_for_concept(String.t()) :: [String.t()]
  def units_for_concept(concept) do
    catalog()
    |> Enum.filter(&(&1.concept == concept))
    |> Enum.map(& &1.unit)
    |> Enum.frequencies()
    |> Enum.sort_by(fn {unit, count} -> {-count, unit} end)
    |> Enum.map(&elem(&1, 0))
  end

  @doc "Readable name for a concept key (`bank_aa_mechanism` becomes `amino acid mechanism`)."
  @spec concept_label(String.t()) :: String.t()
  def concept_label(concept) do
    concept
    |> to_string()
    |> String.replace_prefix("bank_", "")
    |> String.split("_", trim: true)
    |> Enum.map_join(" ", &Map.get(@abbreviations, &1, &1))
  end

  @doc "Where the unit's practice problems are, as a relative section path."
  @spec practice_href(String.t(), String.t() | nil) :: String.t()
  def practice_href(section_slug, nil), do: "/sections/#{section_slug}/question_bank"

  def practice_href(section_slug, unit),
    do: "/sections/#{section_slug}/question_bank?unit=#{unit}"

  @doc "A link item (`problem_links` block shape, string keys) for a question."
  @spec link_item(String.t(), entry) :: map
  def link_item(section_slug, entry) do
    %{
      "title" => entry.title,
      "unit" => unit_label(entry),
      "href" => practice_href(section_slug, entry.unit)
    }
  end

  @doc "`Unit 2: Alpha Carbon Chemistry` style label for an entry or a unit number and title."
  @spec unit_label(entry | map) :: String.t()
  def unit_label(%{unit: unit, unit_title: title}), do: unit_label(unit, title)

  def unit_label(nil, _title), do: "Question Bank"
  def unit_label(unit, nil), do: "Unit #{unit}"
  def unit_label(unit, title), do: "Unit #{unit}: #{title}"

  # --- internals ------------------------------------------------------------

  defp entry(id, meta, unit_titles) do
    unit = to_string(meta["unit"])
    concept = meta["concept"] || ""

    %{
      id: id,
      concept: concept,
      concept_label: concept_label(concept),
      kind: meta["kind"],
      unit: unit,
      unit_title: unit_titles[unit],
      title: title(id)
    }
  end

  defp candidates(opts) do
    available = Keyword.get(opts, :available)
    exclude = Keyword.get(opts, :exclude, [])

    Enum.filter(catalog(), fn entry ->
      entry.id not in exclude and (is_nil(available) or MapSet.member?(available, entry.id))
    end)
  end

  # Slug words weigh most, then the concept, then the unit title.
  defp score(query, entry) do
    slug = TextMatch.tokens(slug(entry.id))
    concept = TextMatch.tokens(entry.concept_label)
    unit = TextMatch.tokens(entry.unit_title)

    TextMatch.score(query, slug) * 3 + TextMatch.score(query, concept) * 2 +
      TextMatch.score(query, unit)
  end

  defp slug(id), do: id |> String.split(":") |> List.last() |> to_string()

  defp title(id) do
    text = id |> slug() |> String.replace("-", " ")

    text =
      case Regex.run(~r/^(.*)\bq0*(\d+)$/, text) do
        [_, head, n] -> "#{head}question #{n}"
        _ -> text
      end

    String.capitalize(String.trim(text))
  end
end
