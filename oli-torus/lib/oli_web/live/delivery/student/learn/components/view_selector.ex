defmodule OliWeb.Delivery.Student.Learn.Components.ViewSelector do
  use OliWeb, :live_component

  @view_options [:units, :outline, :gallery]

  def mount(socket) do
    {:ok, assign(socket, view_options: @view_options, expanded: false)}
  end

  attr :selected_view, :atom

  def render(%{expanded: true} = assigns) do
    ~H"""
    <div id={@id} class="relative w-48" phx-click-away="collapse_select" phx-target={@myself}>
      <button
        id="select_view_button"
        phx-click="collapse_select"
        phx-target={@myself}
        class="h-[36px] w-full justify-center items-center gap-2 inline-flex"
      >
        <div class="w-[114px] h-[36px] pl-2.5 pr-[7px] py-2.5 justify-center items-center gap-2.5 flex">
          <div class="dark:text-white text-base font-normal">View page as</div>
        </div>
        <div class="w-8 h-[36px] py-2.5 px-2.5 justify-center items-center flex gap-2.5 rotate-180">
          <.chevron_icon />
        </div>
      </button>

      <div class="absolute w-[171px] flex flex-col -ml-2 mt-2 bg-white shadow-lg dark:bg-black rounded-[5px] divide-y divide-gray-300 dark:divide-white/20 overflow-hidden">
        <button
          :for={option <- @view_options}
          phx-click={
            JS.push("change_selected_view") |> JS.dispatch("click", to: "#select_view_button")
          }
          phx-value-selected_view={option}
          class="flex gap-2 items-center h-[42px] px-[11px] w-full hover:bg-gray-300 hover:dark:bg-[#262626]"
        >
          <div class="w-6 flex items-center justify-center">
            <.view_icon option={option} />
          </div>
          <div class="dark:text-white text-base font-normal">
            {to_capitalized_string(option)}
          </div>
        </button>
      </div>
    </div>
    """
  end

  def render(%{expanded: false} = assigns) do
    ~H"""
    <div id={@id}>
      <.mobile_view_selector selected_view={@selected_view} />
      <div class="hidden sm:block w-48">
        <button
          phx-click="expand_select"
          phx-target={@myself}
          class="h-[36px] justify-center items-center gap-2 inline-flex"
        >
          <div class="h-[36px] pl-2.5 pr-[7px] py-2.5 justify-center items-center gap-[5px] flex">
            <div class="justify-center items-center flex"><.view_icon option={@selected_view} /></div>
            <div class="ml-1 dark:text-white text-base font-normal">
              {to_capitalized_string(@selected_view)} View
            </div>
          </div>
          <div class="w-8 h-[36px] py-2.5 px-2.5 justify-center items-center gap-[5px] flex">
            <.chevron_icon />
          </div>
        </button>
      </div>
    </div>
    """
  end

  attr :selected_view, :atom

  def mobile_view_selector(assigns) do
    ~H"""
    <div class="sm:hidden w-full inline-flex justify-start items-center">
      <button
        :for={{option, position} <- mobile_options()}
        phx-click="change_selected_view"
        phx-value-selected_view={option}
        data-side={position}
        aria-selected={@selected_view == option}
        aria-label={"#{to_capitalized_string(option)} View"}
        class={[
          "flex-1 px-2 py-3 border-t border-b flex justify-center items-center gap-1.5",
          mobile_rounding(position),
          if(@selected_view == option,
            do: "bg-Fill-Buttons-fill-primary border-Fill-Buttons-fill-primary",
            else: "border-Specialty-Tokens-Border-border-input-focused"
          )
        ]}
      >
        <div class="flex justify-start items-center gap-1.5">
          <div class={[
            "w-5 h-5 flex items-center justify-center",
            if(@selected_view == option, do: "text-Text-text-white", else: "text-Text-text-low")
          ]}>
            <.view_icon option={option} />
          </div>
          <div class={[
            "text-center justify-center text-sm font-semibold font-['Open_Sans'] leading-4",
            if(@selected_view == option, do: "text-Text-text-white", else: "text-Text-text-low")
          ]}>
            {to_capitalized_string(option)}
          </div>
        </div>
      </button>
    </div>
    """
  end

  # Each option with its position in the segmented control.
  defp mobile_options do
    last = length(@view_options) - 1

    @view_options
    |> Enum.with_index()
    |> Enum.map(fn
      {option, 0} -> {option, "Left"}
      {option, ^last} -> {option, "Right"}
      {option, _} -> {option, "Middle"}
    end)
  end

  defp mobile_rounding("Left"), do: "rounded-tl-lg rounded-bl-lg border-l"
  defp mobile_rounding("Right"), do: "rounded-tr-lg rounded-br-lg border-r"
  defp mobile_rounding(_), do: ""

  def handle_event("expand_select", _, socket) do
    {:noreply, assign(socket, expanded: true)}
  end

  def handle_event("collapse_select", _, socket) do
    {:noreply, assign(socket, expanded: false)}
  end

  defp chevron_icon(assigns) do
    ~H"""
    <svg width="14" height="9" viewBox="0 0 14 9" fill="none" xmlns="http://www.w3.org/2000/svg">
      <path
        d="M1 1.5L7 7.5L13 1.5"
        stroke-width="2"
        stroke-linecap="round"
        stroke-linejoin="round"
        class="stroke-black/60 dark:stroke-white"
      />
    </svg>
    """
  end

  attr :option, :atom, required: true

  defp view_icon(%{option: :units} = assigns) do
    ~H"""
    <i class="ti ti-layout-navbar"></i>
    """
  end

  defp view_icon(%{option: :outline} = assigns) do
    ~H"""
    <i class="ti ti-list"></i>
    """
  end

  defp view_icon(%{option: :gallery} = assigns) do
    ~H"""
    <i class="ti ti-layout-grid"></i>
    """
  end

  defp to_capitalized_string(atom) do
    atom
    |> Atom.to_string()
    |> String.capitalize()
  end
end
