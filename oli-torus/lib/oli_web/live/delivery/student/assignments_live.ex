defmodule OliWeb.Delivery.Student.AssignmentsLive do
  use OliWeb, :live_view

  alias Oli.Accounts.User
  alias Oli.Delivery.Sections.Section
  alias Oli.Delivery.Certificates
  alias OliWeb.Common.SessionContext
  alias OliWeb.Components.Delivery.StudentWorkspace
  alias OliWeb.Components.Delivery.Utils, as: DeliveryUtils
  alias OliWeb.Delivery.ScheduleDisplay
  alias OliWeb.Delivery.Student.Utils
  alias OliWeb.Delivery.Student.WorkspaceData
  alias OliWeb.Icons
  alias OliWeb.Components.Utils, as: ComponentsUtils

  # this is an optimization to reduce the memory footprint of the liveview process
  @required_keys_per_assign %{
    section:
      {[
         :id,
         :slug,
         :customizations,
         :title,
         :brand,
         :lti_1p3_deployment,
         :contains_discussions,
         :contains_explorations,
         :contains_deliberate_practice,
         :open_and_free
       ], %Section{}},
    current_user: {[:id, :name, :email, :sub], %User{}}
  }

  def mount(_params, _session, socket) do
    %{section: section, current_user: %{id: current_user_id}} = socket.assigns

    certificate =
      if section.certificate_enabled, do: Certificates.get_certificate_by(section_id: section.id)

    send(self(), :gc)

    {:ok,
     assign(socket,
       active_tab: :assignments,
       assignments: get_assignments(section, current_user_id),
       certificate: certificate,
       filter: :all,
       filter_expanded: false
     )
     |> slim_assigns()}
  end

  defp slim_assigns(socket) do
    Enum.reduce(@required_keys_per_assign, socket, fn {assign_name, {required_keys, struct}},
                                                      socket ->
      assign(
        socket,
        assign_name,
        Map.merge(
          struct,
          Map.filter(socket.assigns[assign_name], fn {k, _v} -> k in required_keys end)
        )
      )
    end)
  end

  def handle_info(:gc, socket) do
    # manually garbage collect to reduce memory usage after mount/3
    :erlang.garbage_collect(socket.transport_pid)
    :erlang.garbage_collect(self())
    {:noreply, socket}
  end

  def handle_event("toggle_filter_open", _, socket) do
    {:noreply, assign(socket, filter_expanded: !socket.assigns.filter_expanded)}
  end

  def handle_event("collapse_select", _, socket) do
    {:noreply, assign(socket, filter_expanded: false)}
  end

  def handle_event("select_filter", params, socket) do
    case params["filter"] do
      "all" -> {:noreply, assign(socket, filter: :all, filter_expanded: false)}
      "required" -> {:noreply, assign(socket, filter: :required, filter_expanded: false)}
      _ -> socket
    end
  end

  def render(assigns) do
    ~H"""
    <.top_hero_banner />
    <div class="mx-auto flex w-full max-w-7xl flex-col gap-8 px-4 py-8 md:px-8">
      <.certificate_requirements certificate={@certificate} />
      <.filter_dropdown :if={@certificate} filter={@filter} filter_expanded={@filter_expanded} />

      <.assignments_agenda
        has_scheduled_resources?={@has_scheduled_resources?}
        assignments={@assignments}
        ctx={@ctx}
        section_slug={@section.slug}
        certificate={@certificate}
        filter={@filter}
        preview_mode={@preview_mode}
        sidebar_expanded={@sidebar_expanded}
        instructor_preview_return={assigns[:instructor_preview_return]}
      />
    </div>
    """
  end

  def top_hero_banner(assigns) do
    ~H"""
    <StudentWorkspace.page_header
      title="Assignments"
      eyebrow="Course work"
      subtitle="Every graded assignment in one place, with what is due and how you scored."
    />
    """
  end

  attr :certificate, :map, default: nil

  def certificate_requirements(%{certificate: nil} = assigns) do
    ~H"""
    """
  end

  def certificate_requirements(assigns) do
    ~H"""
    <div
      id="certificate_requirements"
      class="w-full rounded-2xl border border-Border-border-subtle bg-Surface-surface-secondary p-5 shadow-sm"
    >
      <div class="flex flex-col gap-3 text-Text-text-high">
        <div>
          <span class="font-bold">
            This is a Certificate Course.
          </span>
          <span class="font-normal">
            Complete all required assignments (
          </span>
          <span class="text-xl font-normal text-Text-text-danger">*</span>
          <span class="font-normal">
            ) and follow these scoring guidelines:
          </span>
        </div>
        <div class="flex flex-col gap-1">
          <div>
            <span class="text-sm font-bold">
              Certificate of Completion:
            </span>
            <span class="text-sm font-normal"> Earn </span>
            <span class="text-sm font-bold text-Text-text-accent-green">
              {format_percentage(@certificate.min_percentage_for_completion)}
            </span>
            <span class="text-sm font-normal">or above on all required assignments</span>
          </div>
          <div>
            <span class="text-sm font-bold">
              Certificate with Distinction:
            </span>
            <span class="text-sm font-bold"></span><span class="text-sm font-normal">Earn</span>
            <span class="text-sm font-bold text-Text-text-accent-green">
              {format_percentage(@certificate.min_percentage_for_distinction)}
            </span>
            <span class="text-sm font-normal"></span><span class="text-sm font-normal">or above on all required assignments</span>
          </div>
        </div>
      </div>
    </div>
    """
  end

  attr :assignments, :list, required: true
  attr :ctx, SessionContext, required: true
  attr :section_slug, :string, required: true
  attr :certificate, :map, required: true
  attr :filter, :atom, required: true
  attr :has_scheduled_resources?, :boolean, required: true
  attr :preview_mode, :boolean, default: false
  attr :sidebar_expanded, :boolean, default: true
  attr :instructor_preview_return, :map, default: nil

  def assignments_agenda(assigns) do
    ~H"""
    <div class="flex w-full flex-col items-start rounded-2xl border border-Border-border-subtle bg-Surface-surface-secondary px-2 shadow-sm">
      <div
        role="assignments header"
        class="w-full flex-col justify-between items-center border-b border-Border-border-subtle px-3 pt-3 text-sm font-medium leading-none text-Text-text-low"
      >
        <ComponentsUtils.timezone_info timezone={
          OliWeb.Common.FormatDateTime.tz_preference_or_default(
            @ctx.author,
            @ctx.user,
            @ctx.browser_timezone
          )
        } />
        <div class="flex w-full h-11 justify-between items-center inline-flex">
          <div class="justify-end items-center gap-2 flex">
            <div class="w-5 h-5 relative"><Icons.check /></div>
            <span>
              {completed_assignments_count(@assignments, @certificate, @filter)} of {total_assignments_count(
                @assignments,
                @certificate,
                @filter
              )} Assignments
            </span>
          </div>
          <DeliveryUtils.toggle_visibility_button
            :if={@assignments != []}
            target_selector={~s{div[role="assignment detail"][data-completed="true"]}}
          />
        </div>
      </div>
      <div role="assignments details" class="flex w-full flex-col gap-2 px-3 py-4">
        <.assignment
          :for={assignment <- @assignments}
          :if={@assignments != []}
          filter={@filter}
          assignment={assignment}
          ctx={@ctx}
          target={
            Utils.lesson_live_path(
              @section_slug,
              assignment.slug,
              build_assignment_link_params(
                @section_slug,
                @preview_mode,
                @sidebar_expanded,
                assigns[:instructor_preview_return]
              )
            )
          }
          required={assignment_required_for_certificate(assignment, @certificate)}
          has_scheduled_resources?={@has_scheduled_resources?}
        />
        <span :if={@assignments == []}>There are no assignments</span>
      </div>
    </div>
    """
  end

  defp total_assignments_count(assignments, certificate, filter)
       when is_nil(certificate) or filter == :all,
       do: Enum.count(assignments)

  defp total_assignments_count(assignments, certificate, :required),
    do: Enum.count(assignments, &assignment_required_for_certificate(&1, certificate))

  defp completed_assignments_count(assignments, certificate, filter)
       when is_nil(certificate) or filter == :all,
       do: Enum.count(assignments, &(!is_nil(&1.raw_avg_score)))

  defp completed_assignments_count(assignments, certificate, :required),
    do:
      Enum.count(
        assignments,
        &(!is_nil(&1.raw_avg_score) and assignment_required_for_certificate(&1, certificate))
      )

  attr :assignment, :map, required: true
  attr :ctx, SessionContext, required: true
  attr :target, :string, required: true, doc: "The target URL for the assignment"

  attr :required, :boolean,
    default: false,
    doc: "Whether the assignment is required for the certificate"

  attr :filter, :atom, required: true
  attr :has_scheduled_resources?, :boolean, required: true

  def assignment(assigns) do
    assigns =
      assign(
        assigns,
        :tracker_group,
        WorkspaceData.tracker_group(assigns.assignment, Oli.DateTime.utc_now())
      )

    ~H"""
    <div
      :if={@filter == :all or (@filter == :required and @required)}
      role="assignment detail"
      id={"assignment_#{@assignment.id}"}
      data-completed={"#{!is_nil(@assignment.raw_avg_score)}"}
      class="flex min-h-14 items-center rounded-xl px-3 py-2 hover:bg-Surface-surface-secondary-hover"
    >
      <div role="page icon" class="w-6 h-6 flex justify-center items-center">
        <.page_icon
          purpose={@assignment.purpose}
          completed={!is_nil(@assignment.raw_avg_score)}
          required={@required}
        />
      </div>
      <div class="ml-4 flex h-6 w-10 items-center text-left text-sm font-semibold leading-none text-Text-text-low">
        {@assignment.numbering_index}
      </div>
      <div class="mr-6 flex min-w-0 flex-1 flex-col justify-between gap-1">
        <.link
          navigate={@target}
          class="h-6 truncate whitespace-nowrap text-base font-semibold leading-normal text-Text-text-high hover:text-Text-text-button hover:no-underline"
        >
          {@assignment.title}
        </.link>
        <span
          role="assignment schedule details"
          class="truncate whitespace-nowrap text-xs font-semibold leading-3 text-Text-text-low"
        >
          <span>
            Available: {ScheduleDisplay.available_date(@assignment.start_date, @ctx)}
          </span>
          <span class="ml-6">
            {Utils.label_for_scheduling_type(@assignment.scheduling_type)}
            {format_date(@assignment.end_date, @ctx, "{WDshort} {Mshort} {D}, {YYYY}")}
          </span>
        </span>
      </div>
      <div class="mx-4 hidden items-center sm:flex">
        <StudentWorkspace.status_chip group={@tracker_group} />
      </div>
      <div :if={@assignment.raw_avg_score} class="ml-auto h-12 flex flex-col justify-between">
        <%= if @assignment.score_as_you_go do %>
          <span class="h-6 ml-auto text-Text-text-low-alpha text-xs font-semibold leading-3 whitespace-nowrap">
            Score as you go
          </span>
        <% else %>
          <span class="h-6 ml-auto text-Text-text-low-alpha text-xs font-semibold leading-3 whitespace-nowrap">
            Attempt {@assignment.attempts} of {max_attempts(@assignment.max_attempts)}
          </span>
        <% end %>
        <div class="flex ml-auto items-center gap-1.5">
          <div class={[
            "inline-flex w-4 h-4 shrink-0 items-center justify-center text-Icon-icon-accent-green-bold",
            if(@assignment.score_as_you_go and @assignment.can_start, do: "-translate-y-px")
          ]}>
            <%= if @assignment.score_as_you_go and @assignment.can_start do %>
              <Icons.score_as_you_go color="text-Icon-icon-accent-green-bold" />
            <% else %>
              <Icons.star />
            <% end %>
          </div>

          <span class={[
            "flex gap-1 text-base font-bold leading-none whitespace-nowrap text-Text-text-accent-green",
            if(@assignment.score_as_you_go and @assignment.can_start, do: "-translate-y-px")
          ]}>
            {Utils.parse_score(@assignment.raw_avg_score.score)} / {Utils.parse_score(
              @assignment.raw_avg_score.out_of
            )}
          </span>
        </div>
      </div>
      <div :if={is_nil(@assignment.raw_avg_score)} class="ml-auto h-12 flex flex-col justify-between">
        <span class="h-6 ml-auto text-xs font-semibold leading-3 whitespace-nowrap text-Text-text-low">
          --
        </span>
      </div>
    </div>
    """
  end

  _docp = """
  Returns a list of assignments by querying the section resources form the SectionResourceDepot
  and merging the results with the combined settings and metrics for the current user.

  Only required fields needed for render/1 are returned (to reduce memory usage).
  """

  defp get_assignments(section, current_user_id),
    do: WorkspaceData.load_assignments(section, current_user_id)

  defp max_attempts(0), do: "∞"
  defp max_attempts(max_attempts), do: max_attempts

  defp build_assignment_link_params(
         section_slug,
         preview_mode,
         sidebar_expanded,
         instructor_preview_return
       ) do
    %{
      request_path:
        Utils.assignments_live_path(
          section_slug,
          request_path_params(
            preview_mode,
            sidebar_expanded,
            instructor_preview_return
          )
        ),
      preview_mode: preview_mode
    }
    |> maybe_put_return_to(preview_mode, instructor_preview_return)
  end

  defp request_path_params(preview_mode, sidebar_expanded, %{path: return_to})
       when preview_mode and is_binary(return_to) and return_to != "" do
    [
      preview_mode: true,
      sidebar_expanded: sidebar_expanded,
      return_to: return_to
    ]
  end

  defp request_path_params(preview_mode, sidebar_expanded, _instructor_preview_return) do
    [
      preview_mode: preview_mode,
      sidebar_expanded: sidebar_expanded
    ]
  end

  defp maybe_put_return_to(params, true, %{path: return_to})
       when is_binary(return_to) and return_to != "" do
    Map.put(params, :return_to, return_to)
  end

  defp maybe_put_return_to(params, _preview_mode, _instructor_preview_return), do: params

  attr :completed, :boolean, required: true
  attr :purpose, :atom, required: true
  attr :required, :boolean, required: true

  defp page_icon(assigns) do
    ~H"""
    <%= cond do %>
      <% @purpose == :application -> %>
        <span class="text-[#9a40a8] dark:text-[#ebaaf2]"><Icons.world /></span>
      <% @completed -> %>
        <Icons.square_checked class="fill-[#218358] dark:fill-[#39e581]" />
      <% @required -> %>
        <Icons.asterisk />
      <% true -> %>
        <Icons.flag fill_class="fill-[#fa8d3e] dark:fill-[#ff9040]" />
    <% end %>
    """
  end

  attr :filter, :atom, required: true
  attr :filter_expanded, :boolean, default: false

  defp filter_dropdown(assigns) do
    ~H"""
    <div class="flex relative justify-end mb-6" phx-click-away="collapse_select">
      <button
        class={[
          "h-6 px-2 py-[3px] bg-black/10 dark:bg-white/10 rounded-xl justify-start items-center gap-2 overflow-hidden hover:cursor-pointer hover:bg-black/20 hover:dark:bg-white/20",
          if(@filter == :all, do: "w-[180px]", else: "w-[210px]")
        ]}
        phx-click="toggle_filter_open"
      >
        <div class="pl-1 justify-start items-center gap-2.5 flex">
          <%= case @filter do %>
            <% :all -> %>
              <Icons.transparent_flag class="dark:stroke-white" />
              <div class="text-[13px] font-semibold">
                All Assignments
              </div>
            <% :required -> %>
              <Icons.asterisk class="dark:fill-white" />
              <div class="text-[13px] font-semibold">
                Required Assignments
              </div>
          <% end %>

          <Icons.chevron_down
            width="16"
            height="16"
            class={if @filter_expanded, do: "-rotate-180 ml-auto", else: "ml-auto"}
          />
        </div>
      </button>
      <div
        :if={@filter_expanded}
        class={[
          "h-13 absolute top-8 flex flex-col rounded-lg border border-black/20 dark:border-[#3B3740] justify-start items-center overflow-hidden divide-y divide-black/20 dark:divide-white/20",
          if(@filter == :all, do: "w-[180px]", else: "w-[210px]")
        ]}
      >
        <% opts = if @filter == :all, do: [:required, :all], else: [:all, :required] %>
        <.filter_option :for={opt <- opts} option={opt} />
      </div>
    </div>
    """
  end

  def filter_option(%{option: :all} = assigns) do
    ~H"""
    <button
      id="select_all_option"
      class="w-full h-6 p-3 justify-start items-center gap-2.5 flex hover:cursor-pointer bg-black/10 dark:bg-white/10 hover:bg-black/20 hover:dark:bg-white/20"
      phx-click="select_filter"
      phx-value-filter="all"
    >
      <Icons.transparent_flag class="dark:stroke-white" />
      <div class="text-[13px] font-semibold">
        All
      </div>
    </button>
    """
  end

  def filter_option(%{option: :required} = assigns) do
    ~H"""
    <button
      id="select_required_option"
      class="w-full h-6 p-3 justify-start items-center gap-2.5 flex hover:cursor-pointer bg-black/10 dark:bg-white/10 hover:bg-black/20 hover:dark:bg-white/20"
      phx-click="select_filter"
      phx-value-filter="required"
    >
      <Icons.asterisk class="dark:fill-white" />
      <div class="text-[13px] font-semibold pl-1.5">
        Required
      </div>
    </button>
    """
  end

  defp format_percentage(percentage) do
    "#{trunc(percentage)}%"
  end

  defp assignment_required_for_certificate(_assignment, nil), do: false

  defp assignment_required_for_certificate(assignment, certificate),
    do:
      certificate.assessments_apply_to == :all or
        assignment.id in certificate.custom_assessments

  defp format_date(date, ctx, _format),
    do: ScheduleDisplay.due_date(date, ctx)
end
