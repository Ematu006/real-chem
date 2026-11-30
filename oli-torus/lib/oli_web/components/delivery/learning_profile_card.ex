defmodule OliWeb.Components.Delivery.LearningProfileCard do
  @moduledoc """
  The student's visible, tweakable learning profile.

  Shows

    * the primary and secondary learning types (badge, short description and an
      "AI auto-detect" or "Custom" tag),
    * top focus concepts (lowest mastery, plus what the student voiced confusion
      about in DOT chat) and strengths with mastery %,
    * how much evidence the profile rests on: Quizzes, DOT chats, Graded lessons,
    * a **Customize learning style** panel: pick a primary and up to two secondary
      types from the ten, or **Reset to AI auto-detect**.

  Self-contained: it loads the profile itself from `Oli.QuestionBank`, so it can be
  dropped into any student page. Assigns:

    * `id` (required), `user_id` (required), `section_id` (required)
    * `compact` - start as a one-line header that expands (DOT); default `false`
    * `version` - any term; change it when the profile may have changed so the card reloads
    * `tailoring` - optional text of the live mid-set tailoring badge, for example
      `session["rebalanced_reason"]` in the Question Bank

  It uses only Torus design tokens, so light and dark mode follow the theme.
  """

  use OliWeb, :live_component

  alias Oli.QuestionBank
  alias Oli.QuestionBank.{Classifier, LearningProfile, Mastery, Profile}
  alias Oli.QuestionBank.Advisor.Heuristic

  @max_rows 3

  def mount(socket) do
    {:ok,
     assign(socket,
       compact: false,
       tailoring: nil,
       expanded: true,
       customize: false,
       draft_primary: nil,
       draft_secondary: [],
       error: nil
     )}
  end

  def update(assigns, socket) do
    first? = not Map.has_key?(socket.assigns, :profile)

    socket =
      socket
      |> assign(Map.take(assigns, [:id, :user_id, :section_id, :compact, :tailoring, :version]))
      |> load_profile()

    socket =
      case first? do
        true -> assign(socket, expanded: not socket.assigns.compact)
        false -> socket
      end

    {:ok, socket}
  end

  def handle_event("toggle_expand", _params, socket),
    do: {:noreply, assign(socket, expanded: not socket.assigns.expanded)}

  def handle_event("toggle_customize", _params, socket) do
    effective = socket.assigns.effective

    {:noreply,
     assign(socket,
       customize: not socket.assigns.customize,
       draft_primary: effective.primary,
       draft_secondary: effective.secondary,
       error: nil
     )}
  end

  def handle_event("pick_primary", %{"type" => id}, socket) do
    case LearningProfile.valid_type?(id) do
      true ->
        {:noreply,
         assign(socket,
           draft_primary: id,
           draft_secondary: Enum.reject(socket.assigns.draft_secondary, &(&1 == id)),
           error: nil
         )}

      false ->
        {:noreply, socket}
    end
  end

  def handle_event("toggle_secondary", %{"type" => id}, socket) do
    %{draft_primary: primary, draft_secondary: secondary} = socket.assigns

    cond do
      not LearningProfile.valid_type?(id) or id == primary ->
        {:noreply, socket}

      id in secondary ->
        {:noreply, assign(socket, draft_secondary: List.delete(secondary, id), error: nil)}

      length(secondary) >= 2 ->
        {:noreply, assign(socket, error: "Pick up to two secondary types.")}

      true ->
        {:noreply, assign(socket, draft_secondary: secondary ++ [id], error: nil)}
    end
  end

  def handle_event("save_override", _params, socket) do
    %{user_id: user_id, section_id: section_id, draft_primary: primary} = socket.assigns

    case primary do
      nil ->
        {:noreply, assign(socket, error: "Pick a primary learning type first.")}

      _ ->
        case QuestionBank.set_learning_type_override(
               user_id,
               section_id,
               primary,
               socket.assigns.draft_secondary
             ) do
          {:ok, _profile} ->
            {:noreply, socket |> assign(customize: false, error: nil) |> load_profile()}

          {:error, _} ->
            {:noreply, assign(socket, error: "That learning type is not available.")}
        end
    end
  end

  def handle_event("reset_auto", _params, socket) do
    QuestionBank.clear_learning_type_override(socket.assigns.user_id, socket.assigns.section_id)
    {:noreply, socket |> assign(customize: false, error: nil) |> load_profile()}
  end

  defp load_profile(socket) do
    profile = QuestionBank.get_profile(socket.assigns.user_id, socket.assigns.section_id)
    lp = Profile.learning(profile)

    assign(socket,
      profile: profile,
      lp: lp,
      effective: LearningProfile.effective(lp),
      text: Classifier.effective_text(lp),
      focus: focus_rows(profile, lp),
      strengths: strength_rows(profile)
    )
  end

  # --- rows -----------------------------------------------------------------

  defp focus_rows(profile, lp) do
    mastery =
      for {concept, m} <- profile.concepts, m.seen > 0, Mastery.mean(m) < 0.6 do
        %{concept: concept, mean: Mastery.mean(m), chat: Map.get(lp.chat_struggles, concept, 0)}
      end

    chat_only =
      for {concept, count} <- lp.chat_struggles,
          not Enum.any?(mastery, &(&1.concept == concept)),
          do: %{concept: concept, mean: nil, chat: count}

    (mastery ++ chat_only)
    |> Enum.sort_by(&{&1.mean || 0.5, -&1.chat, &1.concept})
    |> Enum.take(@max_rows)
    |> Enum.map(&Map.put(&1, :label, concept_name(&1.concept)))
  end

  defp strength_rows(profile) do
    for {concept, m} <- profile.concepts, m.seen >= 3, Mastery.mean(m) >= 0.75 do
      %{concept: concept, label: concept_name(concept), mean: Mastery.mean(m)}
    end
    |> Enum.sort_by(&{-&1.mean, &1.concept})
    |> Enum.take(@max_rows)
  end

  defp concept_name(concept), do: concept |> Heuristic.label() |> String.capitalize()
  defp pct(nil), do: nil
  defp pct(ratio), do: round(ratio * 100)

  defp type(id), do: LearningProfile.type(id)

  # --- render ---------------------------------------------------------------

  def render(assigns) do
    ~H"""
    <section
      id={@id}
      class="rounded-xl border border-Border-border-subtle bg-Surface-surface-primary text-Text-text-high"
      aria-label="Your learning profile"
    >
      <header class="flex items-center justify-between gap-3 px-4 py-3">
        <div class="flex min-w-0 items-center gap-2">
          <h2 class="text-base font-semibold">Your learning profile</h2>

          <span
            :if={@effective.primary}
            id={"#{@id}-mode"}
            class={[
              "rounded-full px-2 py-0.5 text-xs font-semibold",
              if(@effective.mode == :custom,
                do: "bg-Fill-Chip-Gray text-Text-Chip-Gray",
                else: "bg-Fill-Chip-Green text-Text-Chip-Green"
              )
            ]}
          >
            {if @effective.mode == :custom, do: "Custom", else: "AI auto-detect"}
          </span>
        </div>

        <button
          :if={@compact}
          id={"#{@id}-toggle"}
          type="button"
          phx-click="toggle_expand"
          phx-target={@myself}
          aria-expanded={to_string(@expanded)}
          aria-controls={"#{@id}-body"}
          class="rounded-lg border border-Border-border-default px-3 py-1 text-sm font-semibold text-Text-text-button hover:bg-Surface-surface-secondary-hover"
        >
          {if @expanded, do: "Hide", else: "Show"}
        </button>
      </header>

      <div :if={@tailoring} id={"#{@id}-tailoring"} class="px-4 pb-3" role="status">
        <span class="inline-flex items-center gap-2 rounded-full bg-Fill-Chip-Green px-3 py-1 text-xs font-semibold text-Text-Chip-Green">
          {@tailoring}
        </span>
      </div>

      <div
        :if={@expanded}
        id={"#{@id}-body"}
        class="space-y-4 border-t border-Border-border-subtle p-4"
      >
        <div id={"#{@id}-types"}>
          <p :if={is_nil(@effective.primary)} class="text-sm text-Text-text-low">
            Not enough evidence yet. Answer a few Question Bank questions or chat with DOT and
            your learning types will appear here. You can also choose them yourself below.
          </p>

          <div :if={@effective.primary} class="space-y-2">
            <.type_badge id={"#{@id}-primary"} label="Primary" type={type(@effective.primary)} strong />
            <.type_badge
              :for={id <- @effective.secondary}
              id={"#{@id}-secondary-#{id}"}
              label="Secondary"
              type={type(id)}
            />
            <p :if={@text.summary} class="pt-1 text-sm text-Text-text-low">{@text.summary}</p>
          </div>
        </div>

        <div class="grid gap-4 sm:grid-cols-2">
          <div id={"#{@id}-focus"}>
            <h3 class="mb-2 text-xs font-semibold uppercase tracking-wide text-Text-text-low">
              Top focus concepts
            </h3>

            <p :if={@focus == []} class="text-sm text-Text-text-low">Nothing stands out as weak.</p>
            <.concept_row :for={row <- @focus} row={row} />
          </div>

          <div id={"#{@id}-strengths"}>
            <h3 class="mb-2 text-xs font-semibold uppercase tracking-wide text-Text-text-low">
              Strengths
            </h3>

            <p :if={@strengths == []} class="text-sm text-Text-text-low">
              Strengths show up after a few correct answers.
            </p>
            <.concept_row :for={row <- @strengths} row={row} good />
          </div>
        </div>

        <ul
          id={"#{@id}-sources"}
          class="flex flex-wrap gap-2 text-xs text-Text-text-low"
          aria-label="What this profile is built from"
        >
          <li class="rounded-full bg-Surface-surface-secondary px-3 py-1">
            Quizzes: <strong class="text-Text-text-high">{@lp.source_counts["question_bank"]}</strong>
          </li>

          <li class="rounded-full bg-Surface-surface-secondary px-3 py-1">
            DOT chats: <strong class="text-Text-text-high">{@lp.source_counts["dot_chat"]}</strong>
          </li>

          <li class="rounded-full bg-Surface-surface-secondary px-3 py-1">
            Graded lessons:
            <strong class="text-Text-text-high">{@lp.source_counts["course_graded"]}</strong>
          </li>
        </ul>

        <div class="flex flex-wrap items-center gap-2">
          <button
            id={"#{@id}-customize"}
            type="button"
            phx-click="toggle_customize"
            phx-target={@myself}
            aria-expanded={to_string(@customize)}
            class="rounded-lg border border-Border-border-default px-3 py-1.5 text-sm font-semibold text-Text-text-button hover:bg-Surface-surface-secondary-hover"
          >
            Customize learning style
          </button>
          <button
            :if={@effective.mode == :custom}
            id={"#{@id}-reset"}
            type="button"
            phx-click="reset_auto"
            phx-target={@myself}
            class="rounded-lg px-3 py-1.5 text-sm font-semibold text-Text-text-button hover:bg-Surface-surface-secondary-hover"
          >
            Reset to AI Auto-Detect
          </button>
        </div>

        <div
          :if={@customize}
          id={"#{@id}-editor"}
          class="space-y-3 rounded-lg border border-Border-border-subtle bg-Surface-surface-secondary p-3"
        >
          <p class="text-sm text-Text-text-low">
            Pick the one that fits you best, then up to two backups. DOT and your practice sets
            will follow your choice. The profile keeps learning in the background.
          </p>

          <ul class="grid gap-2 sm:grid-cols-2">
            <li
              :for={t <- LearningProfile.catalog()}
              class="rounded-lg border border-Border-border-subtle bg-Surface-surface-primary p-2"
            >
              <p class="text-sm font-semibold">{t.name}</p>

              <p class="mb-2 text-xs text-Text-text-low">{t.short}</p>

              <div class="flex gap-2">
                <button
                  id={"#{@id}-pick-primary-#{t.id}"}
                  type="button"
                  phx-click="pick_primary"
                  phx-value-type={t.id}
                  phx-target={@myself}
                  aria-pressed={to_string(@draft_primary == t.id)}
                  class={chip_class(@draft_primary == t.id)}
                >
                  Primary
                </button>
                <button
                  id={"#{@id}-pick-secondary-#{t.id}"}
                  type="button"
                  phx-click="toggle_secondary"
                  phx-value-type={t.id}
                  phx-target={@myself}
                  disabled={@draft_primary == t.id}
                  aria-pressed={to_string(t.id in @draft_secondary)}
                  class={[chip_class(t.id in @draft_secondary), "disabled:opacity-40"]}
                >
                  Secondary
                </button>
              </div>
            </li>
          </ul>

          <p :if={@error} class="text-sm text-Text-text-danger" role="alert">{@error}</p>

          <div class="flex gap-2">
            <button
              id={"#{@id}-save"}
              type="button"
              phx-click="save_override"
              phx-target={@myself}
              class="rounded-lg bg-Fill-Buttons-fill-primary px-4 py-2 text-sm font-semibold text-Text-text-white hover:bg-Fill-Buttons-fill-primary-hover"
            >
              Save my learning style
            </button>
            <button
              id={"#{@id}-cancel"}
              type="button"
              phx-click="toggle_customize"
              phx-target={@myself}
              class="rounded-lg border border-Border-border-default px-4 py-2 text-sm font-semibold"
            >
              Cancel
            </button>
          </div>
        </div>
      </div>
    </section>
    """
  end

  defp chip_class(true),
    do:
      "rounded-full border border-Fill-Buttons-fill-primary bg-Fill-Chip-Green px-3 py-0.5 text-xs font-semibold text-Text-Chip-Green"

  defp chip_class(false),
    do:
      "rounded-full border border-Border-border-default px-3 py-0.5 text-xs font-semibold text-Text-text-low hover:bg-Surface-surface-secondary-hover"

  attr :id, :string, required: true
  attr :label, :string, required: true
  attr :type, :map, required: true
  attr :strong, :boolean, default: false

  defp type_badge(assigns) do
    ~H"""
    <div id={@id} class="flex items-start gap-3 rounded-lg bg-Surface-surface-secondary p-3">
      <span class={[
        "mt-0.5 shrink-0 rounded-full px-2 py-0.5 text-xs font-semibold",
        if(@strong,
          do: "bg-Fill-Chip-Green text-Text-Chip-Green",
          else: "bg-Fill-Chip-Gray text-Text-Chip-Gray"
        )
      ]}>
        {@label}
      </span>
      <div class="min-w-0">
        <p class="text-sm font-semibold">{@type.name}</p>

        <p class="text-xs text-Text-text-low">{@type.short}</p>
      </div>
    </div>
    """
  end

  attr :row, :map, required: true
  attr :good, :boolean, default: false

  defp concept_row(assigns) do
    ~H"""
    <div class="mb-2">
      <div class="flex justify-between gap-2 text-sm">
        <span class="truncate">{@row.label}</span>
        <span class="shrink-0 text-Text-text-low">
          {if @row.mean, do: "#{pct(@row.mean)}%", else: "from chat"}
        </span>
      </div>

      <div class="h-1.5 rounded bg-Surface-surface-secondary">
        <div
          class={[
            "h-1.5 rounded",
            if(@good, do: "bg-Fill-fill-progress", else: "bg-Fill-Buttons-fill-primary")
          ]}
          style={"width: #{pct(@row.mean) || 15}%"}
        >
        </div>
      </div>

      <p :if={Map.get(@row, :chat, 0) > 0} class="text-xs text-Text-text-low">
        You asked DOT about this {@row.chat} {if @row.chat == 1, do: "time", else: "times"}.
      </p>
    </div>
    """
  end
end
