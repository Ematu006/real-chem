defmodule OliWeb.Delivery.Student.LearnUnitData do
  @moduledoc """
  Pure data helpers behind the Units view of the student Learn page.

  Everything that decides *what* the student sees lives here as plain functions over the
  section hierarchy (string-keyed maps, as returned by
  `Oli.Delivery.Sections.SectionResourceDepot.get_full_hierarchy/2`) so it can be unit tested
  without rendering anything:

    * `top_level/1` splits the hierarchy into the primary units for the banner, the
      appendices (reference material, kept out of the banner) and the course introduction page
    * `locate/2` decides which unit is selected (and which modules start expanded) from the
      URL params
    * `breakdown/1` orders a unit's content: Introduction, chapters and modules, checkpoint
    * `diagnostic_plan/2` turns Question Bank state into the "Mini Practice Diagnostic" card
  """

  alias Oli.Delivery.Sections
  alias Oli.QuestionBank
  alias Oli.QuestionBank.Advisor.Heuristic
  alias Oli.QuestionBank.{Mastery, Style}
  alias Oli.Resources.ResourceType
  alias OliWeb.Delivery.Student.WorkspaceData

  @strong_threshold 0.7
  @max_concepts 3
  @intro_text_limit 220

  @type node_map :: map()

  # --- hierarchy ------------------------------------------------------------

  @doc "True for hierarchy nodes that are pages."
  def page?(%{"resource_type_id" => type_id}), do: type_id == ResourceType.id_for_page()
  def page?(_node), do: false

  @doc "True for hierarchy nodes that are containers (units, modules, sections)."
  def container?(%{"resource_type_id" => type_id}), do: type_id == ResourceType.id_for_container()
  def container?(_node), do: false

  @doc "True when the title mentions an introduction (`Introduction to ...`)."
  def intro_title?(%{"title" => title}) when is_binary(title),
    do: String.match?(title, ~r/intro/i)

  def intro_title?(_node), do: false

  @doc """
  Splits the root hierarchy node into `%{course_intro, units, appendices}`.

  `units` are the top-level containers that are not appendices (the banner), `appendices`
  are the containers matching `WorkspaceData.appendix?/1` and `course_intro` is the first
  top-level page whose title mentions an introduction (or `nil`).
  """
  @spec top_level(node_map | nil) :: %{
          course_intro: node_map | nil,
          units: [node_map],
          appendices: [node_map]
        }
  def top_level(full_hierarchy) do
    children = (full_hierarchy || %{}) |> Map.get("children", []) |> List.wrap()
    {appendices, units} = children |> Enum.filter(&container?/1) |> Enum.split_with(&appendix?/1)

    %{
      course_intro: Enum.find(children, &(page?(&1) and intro_title?(&1))),
      units: units,
      appendices: appendices
    }
  end

  defp appendix?(node), do: WorkspaceData.appendix?(node)

  @doc """
  Assembles everything the Units view renders.

  `top` is `top_level/1`, `selected_id` the selected unit's resource id and `opts` takes
  `:customizations` (the section's container labels), `:progress` (`%{resource_id => 0.0..1.0}`)
  and `:qb` (`%{enabled?, questions_by_unit, profile, session}`, see `diagnostic_plan/2`).
  """
  @spec build_view(map, integer | nil, keyword) :: map
  def build_view(top, selected_id, opts \\ []) do
    customizations = Keyword.get(opts, :customizations)
    progress = Keyword.get(opts, :progress, %{})
    qb = Keyword.get(opts, :qb, %{})

    tiles = Enum.map(top.units, &tile(&1, customizations, progress, qb))
    selected = Enum.find(top.units, &(&1["resource_id"] == selected_id))

    %{
      course_intro: top.course_intro,
      tiles: tiles,
      selected: selected,
      selected_tile: Enum.find(tiles, &(&1.resource_id == selected_id)),
      breakdown: selected && breakdown(selected),
      plan: selected && diagnostic_plan(numbering_index(selected), qb),
      appendices: top.appendices
    }
  end

  defp tile(unit, customizations, progress, qb) do
    index = numbering_index(unit)

    %{
      resource_id: unit["resource_id"],
      numbering_index: index,
      label: unit_label(index, customizations),
      title: unit["title"],
      progress: WorkspaceData.to_percent(Map.get(progress, unit["resource_id"])),
      diagnostic_status: diagnostic_status(unit, qb)
    }
  end

  defp unit_label(nil, _customizations), do: "Unit"

  defp unit_label(index, customizations),
    do: Sections.get_container_label_and_numbering(1, index, customizations)

  @doc "The 1-based numbering index of a unit (`nil` when it has none)."
  def numbering_index(node), do: get_in(node, ["numbering", "index"])

  @doc """
  Decides the initial selection from the URL params.

  Returns `%{unit_id, expanded, appendices_open?}`:

    * `target_resource_id` (a unit, module, nested section or page) selects its owning unit
      and expands every module on the way to it; a target inside an appendix opens the
      appendices instead
    * else `unit` (a unit `resource_id` or 1-based numbering index) selects that unit
    * else the first unit
  """
  @spec locate(%{units: [node_map], appendices: [node_map]}, map) :: %{
          unit_id: integer | nil,
          expanded: [integer],
          appendices_open?: boolean
        }
  def locate(%{units: units, appendices: appendices}, params) do
    target = parse_id(params["target_resource_id"])

    case locate_target(units, appendices, target) do
      {:unit, unit_id, expanded} ->
        %{unit_id: unit_id, expanded: expanded, appendices_open?: false}

      {:appendix, expanded} ->
        %{unit_id: unit_id_from_params(units, params), expanded: expanded, appendices_open?: true}

      :none ->
        %{unit_id: unit_id_from_params(units, params), expanded: [], appendices_open?: false}
    end
  end

  defp locate_target(_units, _appendices, nil), do: :none

  defp locate_target(units, appendices, target) do
    with :none <- find_owner(units, target, :unit),
         :none <- find_owner(appendices, target, :appendix) do
      :none
    end
  end

  defp find_owner(roots, target, kind) do
    Enum.find_value(roots, :none, fn root ->
      case path_to(root, target) do
        nil -> nil
        [_root | below] = path -> {kind, root, expanded_ids(kind, path, below)}
      end
    end)
    |> case do
      :none -> :none
      {:unit, root, expanded} -> {:unit, root["resource_id"], expanded}
      {:appendix, _root, expanded} -> {:appendix, expanded}
    end
  end

  # Units are always shown, so only the modules below them expand. An appendix is itself a
  # collapsible card, so it expands along with its chapters.
  defp expanded_ids(:unit, _path, below), do: below |> Enum.filter(&container?/1) |> ids()
  defp expanded_ids(:appendix, path, _below), do: path |> Enum.filter(&container?/1) |> ids()

  # The nodes from `node` down to the one with `target` (inclusive), or `nil`.
  defp path_to(%{"resource_id" => target} = node, target), do: [node]

  defp path_to(node, target) do
    node
    |> Map.get("children", [])
    |> List.wrap()
    |> Enum.find_value(fn child ->
      case path_to(child, target) do
        nil -> nil
        path -> [node | path]
      end
    end)
  end

  defp unit_id_from_params(units, params) do
    selected =
      case parse_id(params["unit"]) do
        nil ->
          nil

        id ->
          Enum.find(units, &(&1["resource_id"] == id)) ||
            Enum.find(units, &(numbering_index(&1) == id))
      end

    case selected || List.first(units) do
      nil -> nil
      unit -> unit["resource_id"]
    end
  end

  defp parse_id(value) when is_integer(value), do: value

  defp parse_id(value) when is_binary(value) do
    case Integer.parse(value) do
      {id, ""} -> id
      _ -> nil
    end
  end

  defp parse_id(_value), do: nil

  defp ids(nodes), do: Enum.map(nodes, & &1["resource_id"])

  # --- unit breakdown -------------------------------------------------------

  @doc """
  Orders the direct children of a unit for the guided breakdown.

    * `:intro` - the first direct page mentioning an introduction, else the first ungraded
      page before the first container
    * `:checkpoint` - the last graded direct page (the unit checkpoint)
    * `:items` - everything else in hierarchy order, as `{:module, container}` or
      `{:page, page}`
  """
  @spec breakdown(node_map) :: %{
          intro: node_map | nil,
          checkpoint: node_map | nil,
          items: [{:module | :page, node_map}]
        }
  def breakdown(unit) do
    children = unit |> Map.get("children", []) |> List.wrap()

    intro =
      Enum.find(children, &(page?(&1) and intro_title?(&1))) ||
        children |> Enum.take_while(&page?/1) |> Enum.find(&(&1["graded"] != true))

    checkpoint =
      children
      |> Enum.filter(&(page?(&1) and &1["graded"] == true and not same_node?(&1, intro)))
      |> List.last()

    items =
      children
      |> Enum.reject(&(same_node?(&1, intro) or same_node?(&1, checkpoint)))
      |> Enum.map(fn
        child -> if container?(child), do: {:module, child}, else: {:page, child}
      end)

    %{intro: intro, checkpoint: checkpoint, items: items}
  end

  defp same_node?(_node, nil), do: false
  defp same_node?(node, other), do: node["resource_id"] == other["resource_id"]

  @doc """
  `{total, completed}` page counts under a node (a page counts as one).
  """
  @spec page_counts(node_map) :: {non_neg_integer, non_neg_integer}
  def page_counts(node) do
    case {page?(node), container?(node)} do
      {true, _} ->
        {1, if(node["completed"] == true, do: 1, else: 0)}

      {_, true} ->
        node
        |> Map.get("children", [])
        |> List.wrap()
        |> Enum.reduce({0, 0}, fn child, {total, done} ->
          {t, d} = page_counts(child)
          {total + t, done + d}
        end)

      _ ->
        {0, 0}
    end
  end

  @doc "0-100 completion percentage from `page_counts/1`."
  def completion_percent(node) do
    case page_counts(node) do
      {0, _} -> 0
      {total, done} -> round(done / total * 100)
    end
  end

  @doc "`:completed`, `:visited` or `:not_started` for a marked page node."
  def page_status(%{"completed" => true}), do: :completed
  def page_status(%{"visited" => true}), do: :visited
  def page_status(_page), do: :not_started

  @doc """
  The page score as a 0-100 integer, from the `%{resource_id => %{score, out_of}}` map the
  Learn page loads, or `nil` when the student has no score yet.
  """
  def score_percent(page, raw_avg_scores) do
    WorkspaceData.mastery_percent(Map.get(raw_avg_scores || %{}, page["resource_id"]))
  end

  @doc """
  A short plain-text blurb from a container's `intro_content`, for the orientation copy.
  """
  @spec intro_text(node_map) :: String.t() | nil
  def intro_text(%{"intro_content" => %{"children" => children}}) when is_list(children) do
    case children |> collect_text() |> String.replace(~r/\s+/, " ") |> String.trim() do
      "" ->
        nil

      text when byte_size(text) > @intro_text_limit ->
        String.slice(text, 0, @intro_text_limit) <> "…"

      text ->
        text
    end
  end

  def intro_text(_node), do: nil

  defp collect_text(nodes) when is_list(nodes), do: Enum.map_join(nodes, " ", &collect_text/1)
  defp collect_text(%{"text" => text}) when is_binary(text), do: text
  defp collect_text(%{"children" => children}), do: collect_text(children)
  defp collect_text(_node), do: ""

  # --- Question Bank mini diagnostic ---------------------------------------

  @doc "Where to start or continue the Question Bank for a unit."
  def question_bank_href(section_slug, unit_number),
    do: "/sections/#{section_slug}/question_bank?unit=#{unit_number}"

  @doc """
  Progress state of the unit's diagnostic for the banner tile: `:not_started`,
  `:diagnostic_done` or `:rechecked`, or `nil` when the Question Bank does not apply.
  """
  def diagnostic_status(unit, %{enabled?: true, questions_by_unit: by_unit, profile: profile}) do
    key = unit |> numbering_index() |> to_key()

    case key && Map.get(by_unit, key, []) do
      list when is_list(list) and list != [] -> QuestionBank.unit_state(profile, key)
      _ -> nil
    end
  end

  def diagnostic_status(_unit, _qb), do: nil

  @doc """
  Builds the Step 2 card for a unit from Question Bank state.

  `qb` is `%{enabled?, questions_by_unit, profile, session}`. Returns `nil` (omit the step)
  when the Question Bank is off or the unit has no mapped questions. Otherwise a map with
  `:state` (`:not_started | :in_progress | :completed`) and the numbers each state shows.
  """
  @spec diagnostic_plan(unit_number :: integer | nil, map) :: map | nil
  def diagnostic_plan(unit_number, %{enabled?: true, questions_by_unit: by_unit} = qb) do
    key = to_key(unit_number)

    case key && Map.get(by_unit, key, []) do
      questions when is_list(questions) and questions != [] ->
        build_plan(key, questions, qb.profile, qb[:session] || %{})

      _ ->
        nil
    end
  end

  def diagnostic_plan(_unit_number, _qb), do: nil

  defp to_key(nil), do: nil
  defp to_key(unit_number), do: to_string(unit_number)

  defp build_plan(key, questions, profile, session) do
    base = %{
      unit: key,
      question_count: length(questions),
      diagnostic_size: min(10, length(questions))
    }

    case {QuestionBank.unit_state(profile, key), diagnostic_in_progress?(session)} do
      {:not_started, false} ->
        Map.put(base, :state, :not_started)

      {:not_started, true} ->
        Map.merge(base, %{
          state: :in_progress,
          answered: session["pos"] || 0,
          total: length(session["queue"] || [])
        })

      {unit_state, _} ->
        history = Map.get(profile.unit_history, key, %{})

        base
        |> Map.merge(%{
          state: :completed,
          rechecked?: unit_state == :rechecked,
          score_pct: pct(history["diagnostic"]),
          recheck_pct: pct(history["checkpoint"]),
          gain_pct: pct(history["gain"])
        })
        |> Map.merge(concept_outlook(profile, questions))
        |> Map.put(:style_tip, style_tip(profile))
    end
  end

  defp diagnostic_in_progress?(session),
    do: QuestionBank.in_progress?(session) and session["phase"] == "diagnostic"

  defp pct(value) when is_number(value), do: round(value * 100)
  defp pct(_value), do: nil

  # Weakest and strongest concepts the student has answered in this unit.
  defp concept_outlook(profile, questions) do
    rows =
      questions
      |> Enum.map(& &1.concept)
      |> Enum.uniq()
      |> Enum.flat_map(fn concept ->
        case Map.get(profile.concepts, concept) do
          %Mastery{seen: seen} = mastery when seen > 0 ->
            mean = Mastery.mean(mastery)

            [
              %{
                concept: concept,
                label: concept_label(concept),
                mean: mean,
                mastery_pct: pct(mean)
              }
            ]

          _ ->
            []
        end
      end)

    {strong, weak} = Enum.split_with(rows, &(&1.mean >= @strong_threshold))

    %{
      focus: weak |> Enum.sort_by(& &1.mean) |> Enum.take(@max_concepts),
      strong: strong |> Enum.sort_by(& &1.mean, :desc) |> Enum.take(@max_concepts)
    }
  end

  @doc "Readable name for a concept key like `bank_aa_mechanism`."
  def concept_label(concept) do
    concept |> Heuristic.label() |> String.capitalize()
  end

  defp style_tip(%{style: %Style{} = style}) do
    case Style.summary(style) do
      %{needs_hints: true} ->
        "You lean on hints a lot: try one more attempt before opening one."

      %{reading_helps: true} ->
        "Reading the lesson first helps you: skim the chapter before practicing."

      %{learns_from_mistakes: true} ->
        "You learn well from mistakes: read the feedback after every miss."

      %{weakest_kind: kind} when is_binary(kind) ->
        "Question type to watch: #{kind}."

      _ ->
        nil
    end
  end

  defp style_tip(_profile), do: nil
end
