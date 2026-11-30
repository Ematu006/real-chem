defmodule Oli.Dot.CourseLinks do
  @moduledoc """
  The CHEM 8C course structure DOT can link to.

  `catalog/1` reads a section's units and pages (two cheap queries over the
  section's published resources) and `search/3` finds the ones that match a
  topic. Every link is a relative app path, so it stays inside the section:

    * a page: `/sections/<slug>/lesson/<page-slug>`
    * a unit overview: `/sections/<slug>/learn?target_resource_id=<unit id>`

  A unit is matched to its Question Bank unit number by title (the Question
  Bank unit titles come from `question-banks/torus_course.json`, the same file
  the course layout is built from), so DOT can say "Unit 2" for both.
  """

  import Ecto.Query, warn: false

  alias Oli.Dot.{QuestionSearch, TextMatch}
  alias Oli.Publishing.DeliveryResolver
  alias Oli.QuestionBank.Question
  alias Oli.Repo
  alias Oli.Resources.ResourceType

  @type item :: %{title: String.t(), unit: String.t() | nil, href: String.t()}
  @type catalog :: %{units: [map], pages: [item]}

  @doc "The units and pages of `section` (anything with a `:slug`). Empty when it has none."
  @spec catalog(map) :: catalog
  def catalog(%{slug: slug}) do
    page_type = ResourceType.id_for_page()
    container_type = ResourceType.id_for_container()

    rows =
      from([sr: sr, rev: rev] in DeliveryResolver.section_resource_revisions(slug),
        where: rev.deleted == false and rev.resource_type_id in ^[page_type, container_type],
        select: %{
          id: rev.resource_id,
          slug: rev.slug,
          title: rev.title,
          type: rev.resource_type_id,
          children: rev.children,
          level: sr.numbering_level,
          index: sr.numbering_index
        }
      )
      |> Repo.all()
      |> Enum.uniq_by(& &1.id)

    build(slug, rows, page_type, container_type)
  end

  @doc """
  Course items that match `text`, best first: pages whose title matches, plus
  any unit whose title matches. Option `:limit` (default 3).
  """
  @spec search(catalog, String.t(), keyword) :: [item]
  def search(%{units: units, pages: pages}, text, opts \\ []) do
    query = TextMatch.tokens(text)

    unit_hits =
      units
      |> Enum.map(&{TextMatch.score(query, TextMatch.tokens(&1.title)) * 2, unit_item(&1)})

    page_hits =
      Enum.map(pages, fn page ->
        title = TextMatch.score(query, TextMatch.tokens(page.title)) * 3
        {title + unit_bonus(query, page, title), page}
      end)

    (unit_hits ++ page_hits)
    |> Enum.filter(fn {score, _item} -> score > 0 end)
    |> Enum.sort_by(&(-elem(&1, 0)))
    |> Enum.map(&elem(&1, 1))
    |> Enum.take(Keyword.get(opts, :limit, 3))
  end

  @doc "The overview link for the unit with Question Bank number `number`, or `nil`."
  @spec unit_item_for(catalog, String.t() | nil) :: item | nil
  def unit_item_for(_catalog, nil), do: nil

  def unit_item_for(%{units: units}, number) do
    case Enum.find(units, &(&1.number == to_string(number))) do
      nil -> nil
      unit -> unit_item(unit)
    end
  end

  # --- internals ------------------------------------------------------------

  defp build(slug, rows, page_type, container_type) do
    by_id = Map.new(rows, &{&1.id, &1})
    unit_titles = Question.unit_titles()

    units =
      rows
      |> Enum.filter(&(&1.type == container_type and &1.level == 1))
      |> Enum.sort_by(&(&1.index || 0))
      |> Enum.map(&unit(slug, &1, by_id, page_type, unit_titles))

    in_units = units |> Enum.flat_map(& &1.pages) |> MapSet.new(& &1.href)

    loose =
      for %{type: ^page_type} = row <- rows,
          not MapSet.member?(in_units, page_href(slug, row)),
          do: page(slug, row, nil)

    %{units: units, pages: Enum.flat_map(units, & &1.pages) ++ loose}
  end

  defp unit(slug, row, by_id, page_type, unit_titles) do
    number = qb_number(row.title, unit_titles)
    label = unit_label(number, row, unit_titles)

    %{
      number: number,
      title: row.title,
      href: "/sections/#{slug}/learn?target_resource_id=#{row.id}",
      pages: row.children |> descend(by_id, page_type) |> Enum.map(&page(slug, &1, label))
    }
  end

  defp unit_label(nil, row, _unit_titles), do: row.title

  defp unit_label(number, _row, unit_titles),
    do: QuestionSearch.unit_label(number, unit_titles[number])

  # Pages under a container, in course order, through any modules in between.
  defp descend(ids, by_id, page_type) do
    Enum.flat_map(ids || [], fn id ->
      case Map.get(by_id, id) do
        %{type: ^page_type} = page -> [page]
        %{children: children} -> descend(children, by_id, page_type)
        nil -> []
      end
    end)
  end

  defp page(slug, row, unit_label),
    do: %{title: row.title, unit: unit_label, href: page_href(slug, row)}

  defp page_href(slug, row), do: "/sections/#{slug}/lesson/#{row.slug}"

  defp unit_item(unit), do: %{title: unit.title, unit: "Unit overview", href: unit.href}

  # Words in the unit title count a little, so "amines" prefers pages in the Amines unit.
  defp unit_bonus(_query, %{unit: nil}, _title_score), do: 0
  defp unit_bonus(_query, _page, 0), do: 0

  defp unit_bonus(query, page, _title_score),
    do: TextMatch.score(query, TextMatch.tokens(page.unit))

  defp qb_number(title, unit_titles) do
    downcased = String.downcase(title || "")

    Enum.find_value(unit_titles, fn {number, unit_title} ->
      if String.contains?(downcased, String.downcase(unit_title)), do: number
    end)
  end
end
