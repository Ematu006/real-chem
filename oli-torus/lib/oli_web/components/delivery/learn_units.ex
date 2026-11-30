defmodule OliWeb.Components.Delivery.LearnUnits do
  @moduledoc """
  Components for the Units view of the student Learn page.

  One unit banner across the top; the selected unit's guided breakdown directly below it
  (Introduction, Mini Practice Diagnostic, Chapters & Modules, Unit Checkpoint); and the
  appendices tucked away, collapsed, underneath.

  Data comes from `OliWeb.Delivery.Student.LearnUnitData`. Styling uses only the existing
  Torus Tailwind design tokens so light and dark mode stay consistent.
  """

  use OliWeb, :html

  alias OliWeb.Delivery.Student.LearnUnitData
  alias OliWeb.Delivery.Student.QuestionBank.UnitPracticeComponent

  # --- page header ----------------------------------------------------------

  @doc """
  Compact Learn header: title, one line of guidance, a subtle Course Introduction link and
  whatever the caller puts in `:actions` (the view selector).
  """
  attr :course_intro_href, :string, default: nil
  slot :actions

  def learn_header(assigns) do
    ~H"""
    <header
      id="learn-header"
      class="w-full border-b border-Border-border-subtle bg-Surface-surface-primary"
    >
      <div class="mx-auto flex w-full max-w-7xl flex-col gap-3 px-4 py-5 md:flex-row md:items-center md:justify-between md:px-8">
        <div class="flex min-w-0 flex-col gap-1">
          <h1 class="text-2xl font-semibold tracking-tight text-Text-text-high">Learn</h1>
          <p class="text-sm text-Text-text-low">
            Pick a unit, then work through it one step at a time.
          </p>
        </div>
        <div class="flex flex-wrap items-center gap-3">
          <.link
            :if={@course_intro_href}
            id="learn-course-intro"
            navigate={@course_intro_href}
            class="inline-flex h-9 items-center rounded-lg border border-Border-border-default px-3 text-sm font-semibold text-Text-text-button hover:bg-Surface-surface-secondary-hover hover:no-underline"
          >
            Course Introduction
          </.link>
          {render_slot(@actions)}
        </div>
      </div>
    </header>
    """
  end

  # --- unit banner ----------------------------------------------------------

  @doc """
  The unit banner: one tile per primary unit. Clicking a tile sends `select_unit`.
  """
  attr :tiles, :list, required: true
  attr :selected_id, :any, default: nil

  def unit_banner(assigns) do
    ~H"""
    <nav
      :if={@tiles != []}
      id="learn-unit-banner"
      aria-label="Course units"
      class="mx-auto w-full max-w-7xl px-4 pt-6 md:px-8"
    >
      <div class="rounded-2xl border border-Border-border-subtle bg-Surface-surface-primary p-3 shadow-sm">
        <div class={banner_layout(length(@tiles))}>
          <.unit_tile
            :for={tile <- @tiles}
            tile={tile}
            selected?={tile.resource_id == @selected_id}
          />
        </div>
      </div>
    </nav>
    """
  end

  defp banner_layout(count) when count <= 7,
    do: "grid grid-cols-2 gap-2 sm:grid-cols-3 lg:grid-cols-4 xl:grid-cols-7"

  defp banner_layout(_count),
    do: "flex flex-wrap gap-2 [&>button]:min-w-[10rem] [&>button]:flex-1"

  attr :tile, :map, required: true
  attr :selected?, :boolean, required: true

  defp unit_tile(assigns) do
    ~H"""
    <button
      type="button"
      id={"learn-unit-tile-#{@tile.resource_id}"}
      phx-click="select_unit"
      phx-value-unit_id={@tile.resource_id}
      aria-pressed={to_string(@selected?)}
      data-selected={to_string(@selected?)}
      class={[
        "relative flex min-h-[7.5rem] flex-col items-start gap-1.5 rounded-xl border p-3 text-left transition-colors",
        if(@selected?,
          do:
            "border-Fill-Buttons-fill-primary bg-Surface-surface-secondary ring-2 ring-Fill-Buttons-fill-primary",
          else:
            "border-Border-border-subtle bg-Surface-surface-secondary hover:border-Border-border-hover hover:bg-Surface-surface-secondary-hover"
        )
      ]}
    >
      <span class="text-xs font-semibold uppercase tracking-wider text-Text-text-low">
        {@tile.label}
      </span>
      <span class="line-clamp-2 text-sm font-semibold leading-5 text-Text-text-high">
        {@tile.title}
      </span>
      <span class="mt-auto flex w-full items-center justify-between gap-2 pt-1">
        <span class="text-xs font-semibold text-Text-text-low">{@tile.progress}%</span>
        <.diagnostic_dot status={@tile.diagnostic_status} />
      </span>
      <span class="h-1.5 w-full overflow-hidden rounded-full bg-Fill-Chip-Gray" aria-hidden="true">
        <span
          class="block h-full rounded-full bg-Fill-fill-progress"
          style={"width: #{@tile.progress}%"}
        >
        </span>
      </span>
      <span
        :if={@selected?}
        aria-hidden="true"
        class="absolute -bottom-[9px] left-1/2 h-3.5 w-3.5 -translate-x-1/2 rotate-45 border-b-2 border-r-2 border-Fill-Buttons-fill-primary bg-Surface-surface-primary"
      >
      </span>
    </button>
    """
  end

  attr :status, :atom, default: nil

  defp diagnostic_dot(%{status: nil} = assigns), do: ~H""

  defp diagnostic_dot(assigns) do
    ~H"""
    <span
      data-diagnostic-status={@status}
      class="inline-flex items-center gap-1 text-[11px] font-semibold text-Text-text-low"
      title={diagnostic_status_label(@status)}
    >
      <span class={["h-2 w-2 rounded-full", diagnostic_dot_class(@status)]}></span>
      <span class="sr-only">{diagnostic_status_label(@status)}</span>
    </span>
    """
  end

  defp diagnostic_dot_class(:not_started), do: "bg-Fill-Accent-fill-accent-grey"
  defp diagnostic_dot_class(:diagnostic_done), do: "bg-Fill-Accent-fill-accent-blue-bold"
  defp diagnostic_dot_class(:rechecked), do: "bg-Fill-Accent-fill-accent-green-bold"

  defp diagnostic_status_label(:not_started), do: "Mini practice test not started"
  defp diagnostic_status_label(:diagnostic_done), do: "Mini practice test done"
  defp diagnostic_status_label(:rechecked), do: "Unit re-checked"

  # --- selected unit --------------------------------------------------------

  @doc """
  The selected unit's breakdown, in guided order. Steps that do not apply (no intro page, no
  Question Bank, no checkpoint) are left out and the rest renumber.
  """
  attr :view, :map, required: true
  attr :section_slug, :string, required: true
  attr :section_id, :integer, default: nil
  attr :lesson_href, :any, required: true
  attr :due_date_for, :any, default: nil
  attr :scores, :map, default: %{}
  attr :expanded, :any, default: MapSet.new()
  attr :dot_href, :string, default: nil
  # Inline Question Bank practice in Step 2: whether it is open, the unit's questions and who
  # is practicing (the live component needs the section and the user to start a session).
  attr :practice_open?, :boolean, default: false
  attr :practice_questions, :list, default: []
  attr :section, :any, default: nil
  attr :current_user, :any, default: nil
  attr :preview_mode, :boolean, default: false

  def unit_breakdown(%{view: %{selected: nil}} = assigns), do: ~H""

  def unit_breakdown(assigns) do
    %{selected: unit, breakdown: breakdown, plan: plan} = assigns.view
    intro_text = LearnUnitData.intro_text(unit)

    present = [
      {:intro, breakdown.intro != nil or intro_text != nil or unit["intro_video"] != nil},
      {:diagnostic, plan != nil},
      {:chapters, breakdown.items != []},
      {:checkpoint, breakdown.checkpoint != nil}
    ]

    steps =
      present
      |> Enum.filter(&elem(&1, 1))
      |> Enum.with_index(1)
      |> Map.new(fn {{kind, _}, number} -> {kind, number} end)

    assigns =
      assigns
      |> assign(:unit, unit)
      |> assign(:breakdown, breakdown)
      |> assign(:plan, plan)
      |> assign(:intro_text, intro_text)
      |> assign(:steps, steps)
      |> assign(:selected_tile, assigns.view.selected_tile)

    ~H"""
    <section
      id="learn-unit-breakdown"
      data-unit-id={@unit["resource_id"]}
      aria-label={"#{@selected_tile.label} breakdown"}
      class="mx-auto mt-5 flex w-full max-w-7xl flex-col gap-4 px-4 md:px-8"
    >
      <div class="flex flex-col gap-3 rounded-2xl border border-Border-border-subtle bg-Surface-surface-primary p-5 shadow-sm md:flex-row md:items-center md:justify-between">
        <div class="flex min-w-0 flex-col gap-1">
          <p class="text-xs font-semibold uppercase tracking-wider text-Text-text-low">
            {@selected_tile.label}
          </p>
          <h2 class="text-xl font-semibold leading-7 text-Text-text-high">{@unit["title"]}</h2>
        </div>
        <div class="flex flex-col gap-3 sm:flex-row sm:items-center md:shrink-0">
          <div class="flex w-full flex-col gap-1.5 sm:w-56">
            <div class="flex items-center justify-between text-xs font-semibold text-Text-text-low">
              <span>Unit progress</span>
              <span id="learn-unit-progress-value">{@selected_tile.progress}%</span>
            </div>
            <div
              role="progressbar"
              aria-label="Unit progress"
              aria-valuemin="0"
              aria-valuemax="100"
              aria-valuenow={@selected_tile.progress}
              class="h-2 w-full overflow-hidden rounded-full bg-Fill-Chip-Gray"
            >
              <div
                class="h-full rounded-full bg-Fill-fill-progress"
                style={"width: #{@selected_tile.progress}%"}
              >
              </div>
            </div>
          </div>
          <.link
            :if={@dot_href}
            id="learn-ask-dot"
            navigate={@dot_href}
            class="inline-flex h-9 shrink-0 items-center justify-center rounded-lg border border-Border-border-default px-3 text-sm font-semibold text-Text-text-high hover:bg-Surface-surface-secondary-hover hover:no-underline"
          >
            Ask DOT
          </.link>
        </div>
      </div>

      <.intro_step
        :if={@steps[:intro]}
        number={@steps[:intro]}
        unit={@unit}
        page={@breakdown.intro}
        text={@intro_text}
        section_id={@section_id}
        lesson_href={@lesson_href}
      />

      <.diagnostic_step
        :if={@steps[:diagnostic]}
        number={@steps[:diagnostic]}
        plan={@plan}
        unit_number={LearnUnitData.numbering_index(@unit)}
        dot_href={@dot_href}
        practice_open?={@practice_open?}
        practice_questions={@practice_questions}
        section={@section}
        current_user={@current_user}
        preview_mode={@preview_mode}
      />

      <.chapters_step
        :if={@steps[:chapters]}
        number={@steps[:chapters]}
        items={@breakdown.items}
        expanded={@expanded}
        lesson_href={@lesson_href}
      />

      <.checkpoint_step
        :if={@steps[:checkpoint]}
        number={@steps[:checkpoint]}
        page={@breakdown.checkpoint}
        lesson_href={@lesson_href}
        due_date_for={@due_date_for}
        scores={@scores}
      />
    </section>
    """
  end

  attr :number, :integer, required: true
  attr :kind, :string, required: true
  attr :title, :string, required: true
  attr :rest, :global
  slot :inner_block, required: true

  defp step_card(assigns) do
    ~H"""
    <article
      id={"learn-step-#{@kind}"}
      data-step={@kind}
      class="flex flex-col gap-3 rounded-2xl border border-Border-border-subtle bg-Surface-surface-secondary p-5 shadow-sm"
      {@rest}
    >
      <p class="text-xs font-semibold uppercase tracking-wider text-Text-text-low">
        Step {@number} · {@title}
      </p>
      {render_slot(@inner_block)}
    </article>
    """
  end

  # --- step 1: introduction -------------------------------------------------

  attr :number, :integer, required: true
  attr :unit, :map, required: true
  attr :page, :map, default: nil
  attr :text, :string, default: nil
  attr :section_id, :integer, default: nil
  attr :lesson_href, :any, required: true

  defp intro_step(assigns) do
    ~H"""
    <.step_card number={@number} kind="intro" title="Introduction">
      <div class="flex flex-col gap-3 md:flex-row md:items-center md:justify-between">
        <div class="flex min-w-0 flex-col gap-1.5">
          <div class="flex flex-wrap items-center gap-2">
            <h3 class="text-lg font-semibold leading-6 text-Text-text-high">
              {(@page && @page["title"]) || "Unit introduction"}
            </h3>
            <.status_badge :if={@page} status={LearnUnitData.page_status(@page)} />
          </div>
          <p class="max-w-3xl text-sm text-Text-text-low">
            {@text ||
              "Start here for a short orientation to what this unit covers and how it fits into the course."}
          </p>
        </div>
        <div class="flex shrink-0 flex-wrap items-center gap-2">
          <button
            :if={@unit["intro_video"]}
            type="button"
            id={"learn-intro-video-#{@unit["resource_id"]}"}
            phx-click="play_video"
            phx-value-section_id={@section_id}
            phx-value-module_resource_id={@unit["resource_id"]}
            phx-value-video_url={@unit["intro_video"]}
            phx-value-is_intro_video="true"
            class="inline-flex h-9 items-center rounded-lg border border-Border-border-default px-4 text-sm font-semibold text-Text-text-high hover:bg-Surface-surface-secondary-hover"
          >
            Watch intro video
          </button>
          <.link
            :if={@page}
            id={"learn-intro-cta-#{@page["resource_id"]}"}
            navigate={@lesson_href.(@page)}
            class={primary_button()}
          >
            {if LearnUnitData.page_status(@page) == :completed,
              do: "Review introduction",
              else: "Start introduction"}
          </.link>
        </div>
      </div>
    </.step_card>
    """
  end

  # --- step 2: mini practice diagnostic -------------------------------------

  attr :number, :integer, required: true
  attr :plan, :map, required: true
  attr :unit_number, :any, required: true
  attr :dot_href, :string, default: nil
  attr :practice_open?, :boolean, default: false
  attr :practice_questions, :list, default: []
  attr :section, :any, default: nil
  attr :current_user, :any, default: nil
  attr :preview_mode, :boolean, default: false

  defp diagnostic_step(assigns) do
    assigns = assign(assigns, :unit_key, to_string(assigns.unit_number))

    ~H"""
    <.step_card
      number={@number}
      kind="diagnostic"
      title="Mini Practice Diagnostic"
      data-diagnostic-state={@plan.state}
      data-practice-open={to_string(@practice_open?)}
    >
      <.diagnostic_body plan={@plan} dot_href={@dot_href} open?={@practice_open?} />
      <.live_component
        :if={@practice_open? and @section != nil}
        module={UnitPracticeComponent}
        id={"unit-practice-#{@unit_key}"}
        section={@section}
        current_user={@current_user}
        unit={@unit_key}
        questions={@practice_questions}
        preview_mode={@preview_mode}
        active={@practice_open?}
      />
    </.step_card>
    """
  end

  # Opens (or closes) the inline practice right inside Step 2.
  attr :open?, :boolean, required: true
  attr :label, :string, required: true

  defp practice_toggle(%{open?: true} = assigns) do
    ~H"""
    <button
      type="button"
      id="learn-diagnostic-cta"
      phx-click="close_unit_practice"
      aria-expanded="true"
      class={primary_button()}
    >
      Hide Practice
    </button>
    """
  end

  defp practice_toggle(assigns) do
    ~H"""
    <button
      type="button"
      id="learn-diagnostic-cta"
      phx-click="open_unit_practice"
      aria-expanded="false"
      class={primary_button()}
    >
      {@label}
    </button>
    """
  end

  attr :plan, :map, required: true
  attr :dot_href, :string, default: nil
  attr :open?, :boolean, default: false

  defp diagnostic_body(%{plan: %{state: :not_started}} = assigns) do
    ~H"""
    <div class="flex flex-col gap-3 md:flex-row md:items-center md:justify-between">
      <div class="flex min-w-0 flex-col gap-1.5">
        <h3 class="text-lg font-semibold leading-6 text-Text-text-high">
          {@plan.diagnostic_size}-question mini diagnostic
        </h3>
        <p class="max-w-3xl text-sm text-Text-text-low">
          Take it before the lessons: it maps your strengths and gaps, then tailors the practice for the rest of this unit.
        </p>
      </div>
      <.practice_toggle open?={@open?} label="Start Mini Practice Test" />
    </div>
    """
  end

  defp diagnostic_body(%{plan: %{state: :in_progress}} = assigns) do
    ~H"""
    <div class="flex flex-col gap-3 md:flex-row md:items-center md:justify-between">
      <div class="flex min-w-0 flex-1 flex-col gap-2">
        <h3 class="text-lg font-semibold leading-6 text-Text-text-high">
          In progress · {@plan.answered}/{@plan.total} answered
        </h3>
        <div
          role="progressbar"
          aria-label="Diagnostic progress"
          aria-valuemin="0"
          aria-valuemax={@plan.total}
          aria-valuenow={@plan.answered}
          class="h-2 w-full max-w-md overflow-hidden rounded-full bg-Fill-Chip-Gray"
        >
          <div
            class="h-full rounded-full bg-Fill-fill-progress"
            style={"width: #{ratio_percent(@plan.answered, @plan.total)}%"}
          >
          </div>
        </div>
      </div>
      <.practice_toggle open?={@open?} label="Resume Mini Practice Test" />
    </div>
    """
  end

  defp diagnostic_body(%{plan: %{state: :completed}} = assigns) do
    ~H"""
    <div class="flex flex-col gap-4">
      <div class="flex flex-wrap items-center gap-x-6 gap-y-2">
        <h3 class="text-lg font-semibold leading-6 text-Text-text-high">
          Diagnostic score: {@plan.score_pct || 0}%
        </h3>
        <p :if={@plan.rechecked?} class="text-sm font-semibold text-Text-text-low">
          Re-check: {@plan.recheck_pct}%
          <span :if={@plan.gain_pct} class="text-Text-Chip-Green">
            ({format_gain(@plan.gain_pct)})
          </span>
        </p>
      </div>

      <div id="learn-unit-outlook" class="flex flex-col gap-3">
        <h4 class="text-sm font-semibold text-Text-text-high">How the rest of this unit goes</h4>
        <div class="grid gap-3 md:grid-cols-2">
          <.concept_list
            id="learn-focus-concepts"
            title="Focus on"
            empty="No weak spots so far. Keep practicing to stay sharp."
            concepts={@plan.focus}
            tone={:focus}
          />
          <.concept_list
            :if={@plan.strong != []}
            id="learn-strong-concepts"
            title="Going well"
            empty=""
            concepts={@plan.strong}
            tone={:strong}
          />
        </div>
        <p :if={@plan.style_tip} id="learn-style-tip" class="text-sm text-Text-text-low">
          {@plan.style_tip}
        </p>
      </div>

      <div class="flex flex-wrap items-center gap-2">
        <.practice_toggle open?={@open?} label="Continue Adaptive Practice" />
        <.link
          :if={@dot_href}
          id="learn-diagnostic-dot"
          navigate={@dot_href}
          class="inline-flex h-9 items-center rounded-lg border border-Border-border-default px-4 text-sm font-semibold text-Text-text-high hover:bg-Surface-surface-secondary-hover hover:no-underline"
        >
          Ask DOT About Weak Spots
        </.link>
      </div>
    </div>
    """
  end

  attr :id, :string, required: true
  attr :title, :string, required: true
  attr :empty, :string, required: true
  attr :concepts, :list, required: true
  attr :tone, :atom, required: true

  defp concept_list(assigns) do
    ~H"""
    <div id={@id} class="flex flex-col gap-1.5 rounded-xl bg-Surface-surface-primary p-3">
      <p class="text-xs font-semibold uppercase tracking-wider text-Text-text-low">{@title}</p>
      <p :if={@concepts == []} class="text-sm text-Text-text-low">{@empty}</p>
      <ul :if={@concepts != []} class="flex flex-col gap-1">
        <li
          :for={concept <- @concepts}
          class="flex items-center justify-between gap-3 text-sm text-Text-text-high"
        >
          <span class="min-w-0 truncate">{concept.label}</span>
          <span class={[
            "shrink-0 rounded-full px-2 py-0.5 text-xs font-semibold",
            if(@tone == :strong,
              do: "bg-Fill-Chip-Green text-Text-Chip-Green",
              else: "bg-Fill-Accent-fill-accent-orange text-Text-Chip-Orange"
            )
          ]}>
            {concept.mastery_pct}%
          </span>
        </li>
      </ul>
    </div>
    """
  end

  defp format_gain(gain) when gain >= 0, do: "+#{gain} pts"
  defp format_gain(gain), do: "#{gain} pts"

  defp ratio_percent(_part, total) when total in [nil, 0], do: 0
  defp ratio_percent(part, total), do: round(part / total * 100) |> max(0) |> min(100)

  # --- step 3: chapters & modules -------------------------------------------

  attr :number, :integer, required: true
  attr :items, :list, required: true
  attr :expanded, :any, required: true
  attr :lesson_href, :any, required: true

  defp chapters_step(assigns) do
    ~H"""
    <.step_card number={@number} kind="chapters" title="Chapters & Modules">
      <div class="flex flex-col gap-2">
        <%= for {kind, node} <- @items do %>
          <.module_card
            :if={kind == :module}
            node={node}
            expanded={@expanded}
            lesson_href={@lesson_href}
          />
          <.lesson_row :if={kind == :page} page={node} lesson_href={@lesson_href} />
        <% end %>
      </div>
    </.step_card>
    """
  end

  @doc """
  An expandable container card (module, chapter or appendix). Toggles with
  `toggle_units_module`; the expanded body lists its lessons and recurses into nested
  sections.
  """
  attr :node, :map, required: true
  attr :expanded, :any, required: true
  attr :lesson_href, :any, required: true

  def module_card(assigns) do
    {total, done} = LearnUnitData.page_counts(assigns.node)

    assigns =
      assigns
      |> assign(:total, total)
      |> assign(:done, done)
      |> assign(:percent, ratio_percent(done, total))
      |> assign(:open?, MapSet.member?(assigns.expanded, assigns.node["resource_id"]))

    ~H"""
    <div
      id={"learn-module-#{@node["resource_id"]}"}
      data-expanded={to_string(@open?)}
      class="overflow-hidden rounded-xl border border-Border-border-subtle bg-Surface-surface-primary"
    >
      <button
        type="button"
        phx-click="toggle_units_module"
        phx-value-module_id={@node["resource_id"]}
        aria-expanded={to_string(@open?)}
        aria-controls={"learn-module-#{@node["resource_id"]}-lessons"}
        class="flex w-full items-center gap-3 p-4 text-left hover:bg-Surface-surface-secondary-hover"
      >
        <div class="flex min-w-0 flex-1 flex-col gap-2">
          <div class="flex flex-wrap items-baseline justify-between gap-x-3 gap-y-1">
            <span class="text-base font-semibold leading-6 text-Text-text-high">
              {@node["title"]}
            </span>
            <span class="text-xs font-semibold text-Text-text-low">
              {@total} {if @total == 1, do: "lesson", else: "lessons"} · {@done} completed
            </span>
          </div>
          <div
            role="progressbar"
            aria-label={"#{@node["title"]} progress"}
            aria-valuemin="0"
            aria-valuemax="100"
            aria-valuenow={@percent}
            class="h-1.5 w-full overflow-hidden rounded-full bg-Fill-Chip-Gray"
          >
            <div class="h-full rounded-full bg-Fill-fill-progress" style={"width: #{@percent}%"}>
            </div>
          </div>
        </div>
        <i
          class={[
            "ti shrink-0 text-Text-text-low",
            if(@open?, do: "ti-chevron-up", else: "ti-chevron-down")
          ]}
          aria-hidden="true"
        >
        </i>
      </button>
      <ul
        :if={@open?}
        id={"learn-module-#{@node["resource_id"]}-lessons"}
        class="flex flex-col gap-1 border-t border-Border-border-subtle p-2"
      >
        <li :for={child <- @node["children"] || []}>
          <.module_card
            :if={LearnUnitData.container?(child)}
            node={child}
            expanded={@expanded}
            lesson_href={@lesson_href}
          />
          <.lesson_row :if={LearnUnitData.page?(child)} page={child} lesson_href={@lesson_href} />
        </li>
      </ul>
    </div>
    """
  end

  attr :page, :map, required: true
  attr :lesson_href, :any, required: true

  defp lesson_row(assigns) do
    assigns = assign(assigns, :status, LearnUnitData.page_status(assigns.page))

    ~H"""
    <.link
      id={"learn-lesson-#{@page["resource_id"]}"}
      navigate={@lesson_href.(@page)}
      data-status={@status}
      class="flex items-center gap-3 rounded-lg px-3 py-2 text-sm text-Text-text-high hover:bg-Surface-surface-secondary-hover hover:no-underline"
    >
      <.status_icon status={@status} />
      <span class="min-w-0 flex-1 truncate">{@page["title"]}</span>
      <span
        :if={@page["graded"] == true}
        class="shrink-0 rounded-full bg-Fill-Accent-fill-accent-orange px-2 py-0.5 text-xs font-semibold text-Text-Chip-Orange"
      >
        Graded
      </span>
      <span :if={@page["duration_minutes"]} class="shrink-0 text-xs text-Text-text-low">
        {@page["duration_minutes"]} min
      </span>
    </.link>
    """
  end

  attr :status, :atom, required: true

  defp status_icon(assigns) do
    ~H"""
    <i
      class={[
        "ti shrink-0 text-base",
        case @status do
          :completed -> "ti-circle-check-filled text-Text-text-accent-green"
          :visited -> "ti-circle-half-2 text-Text-text-accent-blue"
          :not_started -> "ti-circle text-Text-text-low"
        end
      ]}
      aria-hidden="true"
    >
    </i>
    """
  end

  attr :status, :atom, required: true

  defp status_badge(assigns) do
    ~H"""
    <span
      data-status-badge={@status}
      class={[
        "rounded-full px-2.5 py-0.5 text-xs font-semibold",
        case @status do
          :completed -> "bg-Fill-Chip-Green text-Text-Chip-Green"
          :visited -> "bg-Fill-Accent-fill-accent-blue text-Text-text-accent-blue"
          :not_started -> "bg-Fill-Chip-Gray text-Text-Chip-Gray"
        end
      ]}
    >
      {case @status do
        :completed -> "Completed"
        :visited -> "Visited"
        :not_started -> "Not started"
      end}
    </span>
    """
  end

  # --- step 4: unit checkpoint ----------------------------------------------

  attr :number, :integer, required: true
  attr :page, :map, required: true
  attr :lesson_href, :any, required: true
  attr :due_date_for, :any, default: nil
  attr :scores, :map, default: %{}

  defp checkpoint_step(assigns) do
    assigns =
      assigns
      |> assign(:status, LearnUnitData.page_status(assigns.page))
      |> assign(:score, LearnUnitData.score_percent(assigns.page, assigns.scores))
      |> assign(:due, assigns.due_date_for && assigns.due_date_for.(assigns.page))

    ~H"""
    <.step_card number={@number} kind="checkpoint" title="Unit Checkpoint">
      <div class="flex flex-col gap-3 md:flex-row md:items-center md:justify-between">
        <div class="flex min-w-0 flex-col gap-1.5">
          <div class="flex flex-wrap items-center gap-2">
            <h3 class="text-lg font-semibold leading-6 text-Text-text-high">{@page["title"]}</h3>
            <span
              :if={@page["graded"] == true}
              class="rounded-full bg-Fill-Accent-fill-accent-orange px-2.5 py-0.5 text-xs font-semibold text-Text-Chip-Orange"
            >
              Graded
            </span>
            <.status_badge status={@status} />
          </div>
          <p class="text-sm text-Text-text-low">
            <span :if={@due} id="learn-checkpoint-due">Due {@due}</span>
            <span :if={@due && @score}> · </span>
            <span :if={@score} id="learn-checkpoint-score">Score {@score}%</span>
            <span :if={is_nil(@due) and is_nil(@score)}>
              Finish the unit, then take the checkpoint to confirm what you learned.
            </span>
          </p>
        </div>
        <.link
          id={"learn-checkpoint-cta-#{@page["resource_id"]}"}
          navigate={@lesson_href.(@page)}
          class={primary_button()}
        >
          {if @status == :completed, do: "Review checkpoint", else: "Start checkpoint"}
        </.link>
      </div>
    </.step_card>
    """
  end

  # --- appendices -----------------------------------------------------------

  @doc """
  The appendices, collapsed by default behind one subtle toggle (`toggle_appendices`).
  """
  attr :appendices, :list, required: true
  attr :open?, :boolean, default: false
  attr :expanded, :any, required: true
  attr :lesson_href, :any, required: true

  def appendices_section(assigns) do
    ~H"""
    <section
      :if={@appendices != []}
      id="learn-appendices"
      class="mx-auto mt-6 w-full max-w-7xl px-4 pb-10 md:px-8"
    >
      <button
        type="button"
        id="learn-appendices-toggle"
        phx-click="toggle_appendices"
        aria-expanded={to_string(@open?)}
        aria-controls="learn-appendices-body"
        class="flex w-full items-center justify-between gap-3 rounded-xl border border-Border-border-subtle bg-Surface-surface-primary px-4 py-3 text-left text-sm font-semibold text-Text-text-low hover:bg-Surface-surface-secondary-hover"
      >
        <span>Textbook Reference & Appendices ({length(@appendices)})</span>
        <i
          class={["ti", if(@open?, do: "ti-chevron-up", else: "ti-chevron-down")]}
          aria-hidden="true"
        >
        </i>
      </button>
      <div :if={@open?} id="learn-appendices-body" class="mt-3 flex flex-col gap-2">
        <.module_card
          :for={appendix <- @appendices}
          node={appendix}
          expanded={@expanded}
          lesson_href={@lesson_href}
        />
      </div>
    </section>
    """
  end

  # --- shared ---------------------------------------------------------------

  defp primary_button do
    "inline-flex h-9 shrink-0 items-center justify-center rounded-lg bg-Fill-Buttons-fill-primary px-4 text-sm font-semibold text-Text-text-white hover:bg-Fill-Buttons-fill-primary-hover hover:no-underline hover:text-Text-text-white"
  end
end
