defmodule Oli.Dot.Links do
  @moduledoc """
  Real CHEM 8C links for DOT replies.

  `suggest/4` looks at the student's message and profile and returns the course
  pages and Question Bank problems worth linking:

    * a topic question ("help with aldol reactions") searches page titles
      (`Oli.Dot.CourseLinks`) and the question map (`Oli.Dot.QuestionSearch`);
    * a "how am I doing / what should I study" question, or a request for
      practice with no topic, links the student's weakest concepts instead,
      taken from `Oli.Dot.StudentProfile.struggling`.

  `blocks/1` turns that into `problem_links` blocks (the shape `DotLive` already
  renders) and `markdown_link/2` builds inline links for a reply's text. Every
  href is a relative `/sections/<slug>/...` path. Question Bank links only
  appear when the Question Bank is enabled. A failure to read the course never
  breaks the chat; DOT just replies without links.
  """

  require Logger

  alias Oli.Dot
  alias Oli.Dot.{CourseLinks, QuestionSearch, StudentProfile}

  @type item :: %{String.t() => String.t()}
  @type suggestion :: %{intent: atom, pages: [item], practice: [item]}

  @max_pages 3
  @max_practice 4

  defp progress_regex,
    do:
      ~r/\bweak(ness(es)?|est)?\b|strengths?|learning style|how (am|do) i (doing|learn)|my (progress|profile|mastery|history|results)|what should i (study|work on|review|practice|focus)|where am i|what am i (missing|bad at)|struggling with/i

  defp practice_regex, do: ~r/\bpractice\b|new problem|another problem|quiz me|test me/i

  @doc "What the message is asking for: `:progress`, `:practice` or `:topic`."
  @spec intent(String.t() | nil) :: :progress | :practice | :topic
  def intent(message) do
    text = message || ""

    cond do
      Regex.match?(progress_regex(), text) -> :progress
      Regex.match?(practice_regex(), text) -> :practice
      true -> :topic
    end
  end

  @doc """
  Course pages and practice problems for `message`.

  Options: `:catalog` (a `Oli.Dot.CourseLinks.catalog/1` result, to skip the
  query), `:available` (question keys to restrict practice links to).
  """
  @spec suggest(map | nil, StudentProfile.t(), String.t() | nil, keyword) :: suggestion
  def suggest(section, %StudentProfile{} = profile, message, opts \\ []) do
    intent = intent(message)
    context = %{slug: section_slug(section), catalog: catalog(section, opts), opts: opts}

    case {intent, from_message(context, message)} do
      {:progress, _topic} -> from_profile(context, profile, intent)
      {:practice, %{pages: [], practice: []}} -> from_profile(context, profile, intent)
      {_intent, found} -> %{found | intent: intent}
    end
  end

  @doc "`problem_links` blocks (string keys) for a suggestion; none when it is empty."
  @spec blocks(suggestion) :: [map]
  def blocks(%{pages: pages, practice: practice}) do
    Enum.reject(
      [
        block("course_pages", "CHEM 8C pages on this topic", pages),
        block("practice", "Practice in the Question Bank", practice)
      ],
      &is_nil/1
    )
  end

  @doc "An inline Markdown link. Brackets in the title are dropped so it cannot break the link."
  @spec markdown_link(String.t(), String.t()) :: String.t()
  def markdown_link(title, href) do
    "[#{String.replace(title, ["[", "]"], "")}](#{href})"
  end

  @doc "A Markdown bullet list of links for `items`."
  @spec markdown_list([item]) :: String.t()
  def markdown_list(items) do
    Enum.map_join(items, "\n", &"- #{markdown_link(&1["title"], &1["href"])}")
  end

  @doc "Every href in a suggestion, used to check links a model writes."
  @spec hrefs(suggestion) :: [String.t()]
  def hrefs(%{pages: pages, practice: practice}),
    do: Enum.map(pages ++ practice, & &1["href"])

  # --- sources --------------------------------------------------------------

  defp from_message(context, message) do
    pages =
      context.catalog
      |> CourseLinks.search(message || "", limit: @max_pages)
      |> Enum.map(&item/1)

    practice =
      case Dot.question_bank_enabled?() do
        true -> message |> QuestionSearch.search(search_opts(context)) |> link_items(context)
        false -> []
      end

    %{intent: :topic, pages: pages, practice: practice}
  end

  defp from_profile(context, profile, intent) do
    weak = Enum.take(profile.struggling, 3)

    pages =
      weak
      |> Enum.flat_map(&weak_pages(context, &1))
      |> Enum.uniq_by(& &1["href"])
      |> Enum.take(@max_pages)

    practice =
      case Dot.question_bank_enabled?() do
        true -> weak |> Enum.flat_map(&weak_practice(context, &1)) |> with_start(context, profile)
        false -> []
      end

    %{intent: intent, pages: pages, practice: Enum.take(practice, @max_practice)}
  end

  defp weak_pages(context, entry) do
    case CourseLinks.search(context.catalog, entry.label, limit: 1) do
      [page] -> [item(page)]
      [] -> unit_overview(context, Map.get(entry, :unit))
    end
  end

  defp unit_overview(context, unit) do
    case CourseLinks.unit_item_for(context.catalog, unit) do
      nil -> []
      overview -> [item(overview)]
    end
  end

  defp weak_practice(context, entry) do
    missed = for %{question_id: id} <- Map.get(entry, :missed, []), do: id
    opts = search_opts(context)

    case QuestionSearch.for_concept(entry.topic, [prefer: missed, limit: 2] ++ opts) do
      [] -> entry.label |> QuestionSearch.search([limit: 1] ++ opts) |> link_items(context)
      found -> link_items(found, context)
    end
  end

  # A student with no Question Bank history yet gets pointed at the diagnostic.
  defp with_start([], context, %StudentProfile{answered: 0}) do
    [
      %{
        "title" => "Start a Question Bank unit diagnostic",
        "unit" => "Question Bank",
        "href" => QuestionSearch.practice_href(context.slug, nil)
      }
    ]
  end

  defp with_start(practice, _context, _profile), do: Enum.uniq_by(practice, & &1["title"])

  # --- helpers --------------------------------------------------------------

  defp block(_kind, _heading, []), do: nil

  defp block(kind, heading, items) do
    %{"type" => "problem_links", "kind" => kind, "heading" => heading, "items" => items}
  end

  defp link_items(entries, context),
    do: Enum.map(entries, &QuestionSearch.link_item(context.slug, &1))

  defp item(%{title: title, unit: unit, href: href}),
    do: %{"title" => title, "unit" => unit || "CHEM 8C", "href" => href}

  defp search_opts(%{opts: opts}), do: Keyword.take(opts, [:available])

  defp section_slug(%{slug: slug}), do: slug
  defp section_slug(_), do: nil

  defp catalog(%{slug: _} = section, opts) do
    case Keyword.fetch(opts, :catalog) do
      {:ok, catalog} -> catalog
      :error -> safe_catalog(section)
    end
  end

  defp catalog(_section, _opts), do: %{units: [], pages: []}

  defp safe_catalog(section) do
    CourseLinks.catalog(section)
  rescue
    error ->
      Logger.warning("DOT could not read the course for links: #{Exception.message(error)}")
      %{units: [], pages: []}
  end
end
