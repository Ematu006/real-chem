defmodule OliWeb.Delivery.Student.WorkspaceData do
  @moduledoc """
  Data helpers shared by the student workspace pages (Home, Assignments).

  Everything that decides *what* the student sees lives here as plain functions so it can be
  unit tested without rendering: loading the section's graded assignments for a student,
  grouping them into the Overdue / Due Soon / Upcoming / Completed tracker, and summarising
  each top-level unit (progress, mastery, page count) for the unit progression cards.
  """

  alias Oli.Delivery.Metrics
  alias Oli.Delivery.Sections
  alias Oli.Delivery.Sections.SectionResourceDepot
  alias Oli.Delivery.Settings
  alias Oli.Resources.ResourceType

  @due_soon_days 7

  @type tracker_group :: :overdue | :due_soon | :upcoming | :completed

  @question_bank_unit_numbers 1..7

  @doc """
  Whether the Question Bank is switched on (`Oli.QuestionBank.enabled?/0`). The student
  navigation and Home page render their Question Bank entry points only when this is true.
  """
  def question_bank_enabled?, do: Oli.QuestionBank.enabled?()

  @doc """
  Appends `unit=<n>` to a Question Bank URL when `unit_number` is a CHEM 8C unit (1-7).
  Falls back to the plain URL when the number is unknown or out of range.
  """
  def question_bank_unit_href(base_href, unit_number)
      when is_binary(base_href) and is_integer(unit_number) do
    case unit_number in @question_bank_unit_numbers do
      true ->
        separator = if String.contains?(base_href, "?"), do: "&", else: "?"
        "#{base_href}#{separator}unit=#{unit_number}"

      false ->
        base_href
    end
  end

  def question_bank_unit_href(base_href, _unit_number), do: base_href

  @doc """
  Returns every graded, non-hidden page of the section merged with the student's effective
  settings, progress, score and attempt counts. Only the fields needed for rendering are kept.
  """
  def load_assignments(section, current_user_id) do
    raw_assignments = SectionResourceDepot.graded_pages(section.id, hidden: false)
    resource_ids = Enum.map(raw_assignments, & &1.resource_id)

    combined_settings =
      Settings.get_combined_settings_for_all_resources(section.id, current_user_id, resource_ids)

    progress_per_page_id =
      Metrics.progress_across_for_pages(section.id, resource_ids, [current_user_id])

    raw_avg_score_per_page_id =
      Metrics.raw_avg_score_across_for_pages(section, resource_ids, [current_user_id])

    user_resource_attempt_counts =
      Metrics.get_all_user_resource_attempt_counts(section, current_user_id)

    Enum.map(raw_assignments, fn assignment ->
      effective_settings = Map.get(combined_settings, assignment.resource_id, %{})

      %{
        id: assignment.resource_id,
        title: assignment.title,
        numbering_index: assignment.numbering_index,
        scheduling_type: effective_settings.scheduling_type,
        score_as_you_go: !effective_settings.batch_scoring,
        can_start:
          case {assignment.scheduling_type, effective_settings.end_date,
                effective_settings.late_start} do
            {_, nil, _} ->
              true

            {:due_by, end_date, :disallow} ->
              !(DateTime.compare(DateTime.utc_now(), end_date) == :gt)

            _ ->
              true
          end,
        start_date: effective_settings.start_date,
        end_date: effective_settings.end_date,
        purpose: assignment.purpose,
        progress: progress_per_page_id[assignment.resource_id],
        raw_avg_score: raw_avg_score_per_page_id[assignment.resource_id],
        max_attempts: effective_settings.max_attempts,
        attempts: user_resource_attempt_counts[assignment.resource_id] || 0,
        slug: assignment.revision_slug
      }
    end)
  end

  @doc """
  Classifies one assignment (as returned by `load_assignments/2`) relative to `now`.

    * `:completed` - the student has a score for it
    * `:overdue` - not completed and the end date has passed
    * `:due_soon` - not completed and due within #{@due_soon_days} days
    * `:upcoming` - everything else (later due date, or no due date)
  """
  @spec tracker_group(map(), DateTime.t()) :: tracker_group()
  def tracker_group(assignment, now) do
    case {Map.get(assignment, :raw_avg_score), Map.get(assignment, :end_date)} do
      {score, _end_date} when not is_nil(score) ->
        :completed

      {_score, nil} ->
        :upcoming

      {_score, %DateTime{} = end_date} ->
        classify_by_end_date(end_date, now)

      _ ->
        :upcoming
    end
  end

  defp classify_by_end_date(end_date, now) do
    case DateTime.compare(end_date, now) do
      :lt -> :overdue
      _ -> due_soon_or_upcoming(end_date, now)
    end
  end

  defp due_soon_or_upcoming(end_date, now) do
    case DateTime.diff(end_date, now, :second) <= @due_soon_days * 86_400 do
      true -> :due_soon
      false -> :upcoming
    end
  end

  @doc """
  Groups assignments into the four tracker buckets. Overdue and due soon are ordered by the
  nearest deadline first, upcoming by deadline (undated last), completed by most recent first.
  """
  @spec group_assignments([map()], DateTime.t()) :: %{tracker_group() => [map()]}
  def group_assignments(assignments, now \\ DateTime.utc_now()) do
    grouped = Enum.group_by(assignments, &tracker_group(&1, now))

    %{
      overdue: grouped |> Map.get(:overdue, []) |> sort_by_end_date(:asc),
      due_soon: grouped |> Map.get(:due_soon, []) |> sort_by_end_date(:asc),
      upcoming: grouped |> Map.get(:upcoming, []) |> sort_by_end_date(:asc),
      completed: grouped |> Map.get(:completed, []) |> sort_by_end_date(:desc)
    }
  end

  defp sort_by_end_date(assignments, direction) do
    {dated, undated} = Enum.split_with(assignments, &match?(%DateTime{}, &1.end_date))

    sorted_dated =
      case direction do
        :asc -> Enum.sort_by(dated, & &1.end_date, {:asc, DateTime})
        :desc -> Enum.sort_by(dated, & &1.end_date, {:desc, DateTime})
      end

    sorted_dated ++ Enum.sort_by(undated, &{&1.numbering_index, &1.title})
  end

  @doc """
  Counts per tracker bucket, e.g. `%{overdue: 1, due_soon: 2, upcoming: 4, completed: 3}`.
  """
  def group_counts(grouped) do
    Map.new(grouped, fn {group, assignments} -> {group, length(assignments)} end)
  end

  @doc """
  Summarises each top-level unit of the section for the Home unit progression cards.

  Returns a list of maps with `:resource_id`, `:title`, `:label` (e.g. "Unit 3"),
  `:numbering_index`, `:page_count`, `:progress` (0-100 integer) and `:mastery`
  (0-100 integer, or `nil` until the student has graded results in the unit). Appendix
  containers are left out.
  """
  def load_unit_summaries(section, current_user_id) do
    container_type_id = ResourceType.get_id_by_type("container")

    units =
      section
      |> SectionResourceDepot.get_full_hierarchy(hidden: false)
      |> Map.get("children", [])
      |> Enum.filter(&unit_node?(&1, container_type_id))

    unit_ids = Enum.map(units, & &1["resource_id"])

    case unit_ids do
      [] ->
        []

      _ ->
        progress_per_unit = Metrics.progress_across(section.id, unit_ids, current_user_id)

        score_per_unit =
          Metrics.raw_avg_score_across_for_containers(section, unit_ids, [current_user_id])

        build_unit_summaries(units, progress_per_unit, score_per_unit, section.customizations)
    end
  end

  defp unit_node?(node, container_type_id) do
    node["resource_type_id"] == container_type_id and
      get_in(node, ["numbering", "level"]) == 1
  end

  @doc """
  Pure builder behind `load_unit_summaries/2`: turns hierarchy unit nodes plus the metric maps
  keyed by container resource id into the card summaries.
  """
  def build_unit_summaries(units, progress_per_unit, score_per_unit, customizations) do
    units
    |> Enum.reject(&appendix?/1)
    |> Enum.map(fn unit ->
      resource_id = unit["resource_id"]
      index = get_in(unit, ["numbering", "index"])

      %{
        resource_id: resource_id,
        title: unit["title"],
        label: unit_label(index, customizations),
        numbering_index: index,
        page_count: unit_page_count(unit),
        progress: to_percent(Map.get(progress_per_unit, resource_id)),
        mastery: mastery_percent(Map.get(score_per_unit, resource_id))
      }
    end)
  end

  @doc """
  Appendices are reference material, not units a student progresses through. A top-level
  container whose title starts with "Appendix" is treated as one.
  """
  def appendix?(%{"title" => title}) when is_binary(title),
    do: String.match?(title, ~r/^\s*appendix/i)

  def appendix?(_unit), do: false

  defp unit_label(nil, _customizations), do: nil

  defp unit_label(index, customizations) do
    Sections.get_container_label_and_numbering(1, index, customizations)
  end

  defp unit_page_count(%{"section_resource" => %{contained_page_count: count}})
       when is_integer(count),
       do: count

  defp unit_page_count(_unit), do: nil

  @doc """
  Converts a 0.0-1.0 progress value (float, integer, Decimal or nil) into a clamped 0-100 integer.
  """
  def to_percent(nil), do: 0

  def to_percent(%Decimal{} = value), do: value |> Decimal.to_float() |> to_percent()

  def to_percent(value) when is_number(value) do
    (value * 100) |> round() |> max(0) |> min(100)
  end

  def to_percent(_), do: 0

  @doc """
  Converts a `%{score: s, out_of: o}` pair into a 0-100 integer, or `nil` when there is nothing
  to measure yet.
  """
  def mastery_percent(%{score: score, out_of: out_of})
      when is_number(score) and is_number(out_of) and out_of > 0 do
    (score / out_of * 100) |> round() |> max(0) |> min(100)
  end

  def mastery_percent(_), do: nil
end
