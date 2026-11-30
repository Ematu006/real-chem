defmodule OliWeb.Components.Delivery.StudentWorkspace do
  @moduledoc """
  Shared building blocks for the redesigned student workspace pages (Home, Learn, Schedule,
  Assignments): a calm page header, status chips, the Overdue / Due Soon / Upcoming / Completed
  assignment tracker and the unit progression cards.

  Styling uses only the existing Torus Tailwind design tokens so light and dark mode stay
  consistent without any `dark:` overrides.
  """

  use OliWeb, :html

  alias OliWeb.Delivery.ScheduleDisplay
  alias OliWeb.Delivery.Student.Utils
  alias OliWeb.Delivery.Student.WorkspaceData

  @doc """
  Renders the page title block used at the top of every student workspace page.
  """
  attr :title, :string, required: true
  attr :subtitle, :string, default: nil
  attr :eyebrow, :string, default: nil
  attr :class, :string, default: nil
  slot :actions

  def page_header(assigns) do
    ~H"""
    <header class={["w-full border-b border-Border-border-subtle bg-Surface-surface-primary", @class]}>
      <div class="mx-auto flex w-full max-w-7xl flex-col gap-4 px-4 py-8 md:flex-row md:items-end md:justify-between md:px-8 md:py-10">
        <div class="flex min-w-0 flex-col gap-2">
          <p
            :if={@eyebrow}
            class="text-xs font-semibold uppercase tracking-wider text-Text-text-low"
          >
            {@eyebrow}
          </p>
          <h1 class="text-3xl font-semibold tracking-tight text-Text-text-high md:text-4xl">
            {@title}
          </h1>
          <p :if={@subtitle} class="max-w-2xl text-base text-Text-text-low">
            {@subtitle}
          </p>
        </div>
        <div :if={@actions != []} class="flex shrink-0 flex-wrap items-center gap-3">
          {render_slot(@actions)}
        </div>
      </div>
    </header>
    """
  end

  @doc """
  A small coloured pill naming an assignment tracker bucket.
  """
  attr :group, :atom, values: [:overdue, :due_soon, :upcoming, :completed], required: true
  attr :class, :string, default: nil

  def status_chip(assigns) do
    ~H"""
    <span
      data-status={@group}
      class={[
        "inline-flex items-center whitespace-nowrap rounded-full px-2.5 py-0.5 text-xs font-semibold",
        chip_classes(@group),
        @class
      ]}
    >
      {group_label(@group)}
    </span>
    """
  end

  @doc "Human readable name of a tracker bucket."
  def group_label(:overdue), do: "Overdue"
  def group_label(:due_soon), do: "Due Soon"
  def group_label(:upcoming), do: "Upcoming"
  def group_label(:completed), do: "Completed"

  defp chip_classes(:overdue), do: "bg-Fill-fill-danger text-Text-text-danger"
  defp chip_classes(:due_soon), do: "bg-Fill-Accent-fill-accent-orange text-Text-Chip-Orange"
  defp chip_classes(:upcoming), do: "bg-Fill-Chip-Gray text-Text-Chip-Gray"
  defp chip_classes(:completed), do: "bg-Fill-Chip-Green text-Text-Chip-Green"

  @doc """
  The assignment tracker: four columns (Overdue, Due Soon, Upcoming, Completed), each listing
  the next few assignments of that bucket with a due date line.

  `grouped` is the map returned by `OliWeb.Delivery.Student.WorkspaceData.group_assignments/2`
  and `lesson_href` is a one-arity function from a page revision slug to its URL.
  """
  attr :grouped, :map, required: true
  attr :ctx, :map, required: true
  attr :lesson_href, :any, required: true
  attr :assignments_href, :string, required: true
  attr :max_items, :integer, default: 3

  def assignment_tracker(assigns) do
    assigns = assign(assigns, :groups, [:overdue, :due_soon, :upcoming, :completed])

    ~H"""
    <section
      id="home-assignment-tracker"
      data-home-section="assignment-tracker"
      aria-labelledby="home-assignment-tracker-title"
      class="w-full scroll-mt-28"
    >
      <div class="mb-4 flex items-end justify-between gap-4">
        <div class="flex flex-col gap-1">
          <h2
            id="home-assignment-tracker-title"
            class="text-xl font-semibold tracking-tight text-Text-text-high"
          >
            Assignment tracker
          </h2>
          <p class="text-sm text-Text-text-low">
            What needs your attention first, then what is coming next.
          </p>
        </div>
        <.link
          navigate={@assignments_href}
          class="shrink-0 text-sm font-semibold text-Text-text-button hover:text-Text-text-button-hover hover:no-underline"
        >
          Open assignments
        </.link>
      </div>
      <div class="grid grid-cols-1 gap-4 md:grid-cols-2 xl:grid-cols-4">
        <.tracker_column
          :for={group <- @groups}
          group={group}
          assignments={Map.get(@grouped, group, [])}
          ctx={@ctx}
          lesson_href={@lesson_href}
          assignments_href={@assignments_href}
          max_items={@max_items}
        />
      </div>
    </section>
    """
  end

  attr :group, :atom, required: true
  attr :assignments, :list, required: true
  attr :ctx, :map, required: true
  attr :lesson_href, :any, required: true
  attr :assignments_href, :string, required: true
  attr :max_items, :integer, required: true

  defp tracker_column(assigns) do
    assigns =
      assigns
      |> assign(:shown, Enum.take(assigns.assignments, assigns.max_items))
      |> assign(:total, length(assigns.assignments))

    ~H"""
    <div
      id={"tracker-group-#{@group}"}
      data-group={@group}
      class="flex flex-col gap-3 rounded-2xl border border-Border-border-subtle bg-Surface-surface-secondary p-4 shadow-sm"
    >
      <div class="flex items-center justify-between">
        <.status_chip group={@group} />
        <span class="text-lg font-semibold text-Text-text-high">{@total}</span>
      </div>
      <ul :if={@shown != []} class="flex flex-col divide-y divide-Border-border-subtle">
        <li :for={assignment <- @shown} id={"tracker-item-#{assignment.id}"} class="py-2 first:pt-0">
          <.link
            navigate={@lesson_href.(assignment.slug)}
            class="flex flex-col gap-0.5 hover:no-underline"
          >
            <span class="truncate text-sm font-semibold text-Text-text-high">
              {assignment.title}
            </span>
            <span class="text-xs text-Text-text-low">
              {due_text(@group, assignment, @ctx)}
            </span>
          </.link>
        </li>
      </ul>
      <p :if={@shown == []} class="text-sm text-Text-text-low">{empty_text(@group)}</p>
      <.link
        :if={@total > @max_items}
        navigate={@assignments_href}
        class="text-xs font-semibold text-Text-text-button hover:text-Text-text-button-hover hover:no-underline"
      >
        +{@total - @max_items} more
      </.link>
    </div>
    """
  end

  defp empty_text(:overdue), do: "Nothing is overdue."
  defp empty_text(:due_soon), do: "Nothing due in the next 7 days."
  defp empty_text(:upcoming), do: "No later assignments."
  defp empty_text(:completed), do: "Finished assignments will show up here."

  defp due_text(:completed, %{raw_avg_score: %{score: score, out_of: out_of}}, _ctx),
    do: "Score #{Utils.parse_score(score)} / #{Utils.parse_score(out_of)}"

  defp due_text(:completed, _assignment, _ctx), do: "Completed"

  defp due_text(:overdue, assignment, ctx),
    do: "Was due #{ScheduleDisplay.due_date(assignment.end_date, ctx)}"

  defp due_text(_group, %{end_date: nil}, _ctx), do: "No due date"

  defp due_text(_group, assignment, ctx) do
    "#{Utils.label_for_scheduling_type(assignment.scheduling_type)}#{ScheduleDisplay.due_date(assignment.end_date, ctx)}"
  end

  @doc """
  Unit progression cards. Each card shows the student's progress and mastery in a unit with
  quick-launch buttons into Learn (scrolled to that unit) and, when available, the Question Bank.

  `units` comes from `OliWeb.Delivery.Student.WorkspaceData.load_unit_summaries/2`,
  `learn_href` is a one-arity function from a unit resource id to its Learn URL and
  `question_bank_href` is `nil` when the Question Bank is not available.
  """
  attr :units, :list, required: true
  attr :learn_href, :any, required: true
  attr :learn_all_href, :string, required: true
  attr :question_bank_href, :string, default: nil

  def unit_progress_cards(assigns) do
    ~H"""
    <section
      :if={@units != []}
      id="home-unit-progress"
      data-home-section="unit-progress"
      aria-labelledby="home-unit-progress-title"
      class="w-full scroll-mt-28"
    >
      <div class="mb-4 flex items-end justify-between gap-4">
        <div class="flex flex-col gap-1">
          <h2
            id="home-unit-progress-title"
            class="text-xl font-semibold tracking-tight text-Text-text-high"
          >
            Your units
          </h2>
          <p class="text-sm text-Text-text-low">
            Progress is the share of pages you have finished. Mastery is how well you did on graded work.
          </p>
        </div>
        <.link
          navigate={@learn_all_href}
          class="shrink-0 text-sm font-semibold text-Text-text-button hover:text-Text-text-button-hover hover:no-underline"
        >
          Open Learn
        </.link>
      </div>
      <div class="grid grid-cols-1 gap-4 md:grid-cols-2 xl:grid-cols-3">
        <.unit_card
          :for={unit <- @units}
          unit={unit}
          learn_href={@learn_href.(unit.resource_id)}
          question_bank_href={
            @question_bank_href &&
              WorkspaceData.question_bank_unit_href(@question_bank_href, unit.numbering_index)
          }
        />
      </div>
    </section>
    """
  end

  attr :unit, :map, required: true
  attr :learn_href, :string, required: true
  attr :question_bank_href, :string, default: nil

  defp unit_card(assigns) do
    ~H"""
    <article
      id={"unit-card-#{@unit.resource_id}"}
      data-progress={@unit.progress}
      class="flex flex-col gap-4 rounded-2xl border border-Border-border-subtle bg-Surface-surface-secondary p-5 shadow-sm"
    >
      <div class="flex items-start justify-between gap-3">
        <div class="flex min-w-0 flex-col gap-1">
          <p
            :if={@unit.label}
            class="text-xs font-semibold uppercase tracking-wider text-Text-text-low"
          >
            {@unit.label}
          </p>
          <h3 class="line-clamp-2 text-lg font-semibold leading-6 text-Text-text-high">
            {@unit.title}
          </h3>
        </div>
        <span
          :if={@unit.progress == 100}
          class="shrink-0 rounded-full bg-Fill-Chip-Green px-2.5 py-0.5 text-xs font-semibold text-Text-Chip-Green"
        >
          Done
        </span>
      </div>

      <div class="flex flex-col gap-3">
        <.meter label="Progress" percent={@unit.progress} fill_class="bg-Fill-fill-progress" />
        <.meter
          label="Mastery"
          percent={@unit.mastery}
          fill_class="bg-Fill-Accent-fill-accent-blue-bold"
        />
      </div>

      <div class="mt-auto flex flex-wrap items-center gap-2 pt-1">
        <.link
          navigate={@learn_href}
          class="inline-flex h-9 items-center rounded-lg bg-Fill-Buttons-fill-primary px-4 text-sm font-semibold text-Text-text-white hover:bg-Fill-Buttons-fill-primary-hover hover:no-underline hover:text-Text-text-white"
        >
          Open unit
        </.link>
        <.link
          :if={@question_bank_href}
          navigate={@question_bank_href}
          class="inline-flex h-9 items-center rounded-lg border border-Border-border-default px-4 text-sm font-semibold text-Text-text-high hover:bg-Surface-surface-secondary-hover hover:no-underline"
        >
          Question Bank
        </.link>
        <span :if={@unit.page_count} class="ml-auto text-xs text-Text-text-low">
          {@unit.page_count} {if @unit.page_count == 1, do: "page", else: "pages"}
        </span>
      </div>
    </article>
    """
  end

  attr :label, :string, required: true
  attr :percent, :any, default: nil
  attr :fill_class, :string, required: true

  defp meter(assigns) do
    ~H"""
    <div class="flex flex-col gap-1.5">
      <div class="flex items-center justify-between text-xs font-semibold text-Text-text-low">
        <span>{@label}</span>
        <span>{if is_nil(@percent), do: "Not started", else: "#{@percent}%"}</span>
      </div>
      <div
        role="progressbar"
        aria-label={@label}
        aria-valuemin="0"
        aria-valuemax="100"
        aria-valuenow={@percent || 0}
        class="h-2 w-full overflow-hidden rounded-full bg-Fill-Chip-Gray"
      >
        <div class={["h-full rounded-full", @fill_class]} style={"width: #{@percent || 0}%"}></div>
      </div>
    </div>
    """
  end
end
