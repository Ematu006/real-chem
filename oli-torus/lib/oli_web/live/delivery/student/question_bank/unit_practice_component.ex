defmodule OliWeb.Delivery.Student.QuestionBank.UnitPracticeComponent do
  @moduledoc """
  The interactive Question Bank for one unit, embedded in Step 2 of the Learn page.

  It runs the same flow as `OliWeb.Delivery.Student.QuestionBankLive` (diagnostic, practice
  sets of 5, unit re-check) without leaving Learn. Answers are ungraded practice: they update
  the student's profile only. Nothing is ever written in instructor preview or without a
  signed-in user; those render a calm read-only note instead.

  Assigns from the parent: `id`, `section`, `current_user`, `unit` (`"1"`..`"7"`),
  `questions` (the unit's `%Oli.QuestionBank.Question{}` list), `preview_mode` and `active`
  (whether the inline session is open).

  After every answer, new set or re-check the component sends `{:question_bank_updated, unit}`
  to the parent LiveView so the unit banner and the Step 2 overview stay in sync. Closing sends
  `{:question_bank_closed, unit}`.
  """

  use OliWeb, :live_component

  alias Oli.QuestionBank
  alias Oli.QuestionBank.Question
  alias Oli.Rendering.Content
  alias OliWeb.Delivery.Student.QuestionBankLive

  @phase_titles %{
    "diagnostic" => "Unit diagnostic",
    "practice" => "Practice set",
    "recheck" => "Unit re-check"
  }

  @passed_keys [:id, :section, :current_user, :unit, :questions, :preview_mode, :active]

  def mount(socket) do
    {:ok,
     assign(socket,
       active: false,
       preview_mode: false,
       questions: [],
       started_unit: nil,
       profile: nil,
       session: %{},
       question: nil,
       feedback: nil,
       shown_at: nil,
       set_results: [],
       recommendation: nil
     )}
  end

  def update(assigns, socket) do
    socket =
      socket
      |> assign(Map.take(assigns, @passed_keys))
      |> maybe_reset_for_other_unit()
      |> maybe_start()

    {:ok, socket}
  end

  # --- events ---------------------------------------------------------------

  def handle_event("start_inline_practice", _params, socket) do
    {:noreply, socket |> assign(active: true) |> maybe_start()}
  end

  def handle_event(
        "answer",
        %{"choice" => choice},
        %{assigns: %{question: %Question{} = question, feedback: nil}} = socket
      ) do
    case writable?(socket) do
      true -> {:noreply, answer(socket, question, choice)}
      false -> {:noreply, socket}
    end
  end

  def handle_event("answer", _params, socket), do: {:noreply, socket}

  def handle_event("next", _params, socket) do
    {:noreply, socket |> assign(feedback: nil) |> load_current()}
  end

  def handle_event("next_set", _params, socket) do
    case writable?(socket) do
      true ->
        {profile, session} =
          QuestionBank.next_set(
            user_id(socket),
            section_id(socket),
            unit(socket),
            questions(socket)
          )

        {:noreply, restart_set(socket, profile, session)}

      false ->
        {:noreply, socket}
    end
  end

  def handle_event("recheck", _params, socket) do
    case writable?(socket) do
      true ->
        {profile, session} =
          QuestionBank.start_recheck(
            user_id(socket),
            section_id(socket),
            unit(socket),
            questions(socket)
          )

        {:noreply, restart_set(socket, profile, session)}

      false ->
        {:noreply, socket}
    end
  end

  def handle_event("close_practice", _params, socket) do
    send(self(), {:question_bank_closed, unit(socket)})

    {:noreply,
     assign(socket,
       active: false,
       started_unit: nil,
       question: nil,
       feedback: nil,
       set_results: []
     )}
  end

  # --- state helpers --------------------------------------------------------

  defp unit(socket), do: socket.assigns.unit
  defp questions(socket), do: socket.assigns.questions
  defp user_id(socket), do: socket.assigns.current_user.id
  defp section_id(socket), do: socket.assigns.section.id

  # Only a signed-in student, outside instructor preview, may write to the profile.
  defp writable?(%{assigns: assigns}) do
    QuestionBank.enabled?() and assigns.preview_mode != true and not is_nil(assigns.current_user) and
      assigns.questions != []
  end

  defp mode(%{assigns: assigns}) do
    cond do
      not QuestionBank.enabled?() -> :disabled
      assigns.preview_mode == true or is_nil(assigns.current_user) -> :preview
      true -> :student
    end
  end

  defp maybe_reset_for_other_unit(%{assigns: %{started_unit: started, unit: unit}} = socket)
       when not is_nil(started) and started != unit do
    assign(socket, started_unit: nil, question: nil, feedback: nil, set_results: [])
  end

  defp maybe_reset_for_other_unit(socket), do: socket

  defp maybe_start(%{assigns: %{active: true, started_unit: nil}} = socket) do
    case writable?(socket) do
      true -> start_session(socket)
      false -> socket
    end
  end

  defp maybe_start(socket), do: socket

  defp start_session(socket) do
    {profile, session} =
      QuestionBank.start_unit(
        user_id(socket),
        section_id(socket),
        unit(socket),
        questions(socket)
      )

    socket
    |> assign(
      started_unit: unit(socket),
      profile: profile,
      session: session,
      feedback: nil,
      set_results: []
    )
    |> load_current()
    |> notify_parent()
  end

  defp answer(socket, question, choice) do
    seconds = div(System.monotonic_time(:millisecond) - socket.assigns.shown_at, 1000)

    case QuestionBank.answer(
           user_id(socket),
           section_id(socket),
           unit(socket),
           question,
           choice,
           seconds: seconds
         ) do
      {:ok, result} ->
        feedback = Map.put(result, :chosen, choice)

        socket
        |> assign(
          profile: result.profile,
          session: result.session,
          feedback: feedback,
          set_results: socket.assigns.set_results ++ [feedback]
        )
        |> notify_parent()

      {:error, _reason} ->
        resync(socket)
    end
  end

  defp restart_set(socket, profile, session) do
    socket
    |> assign(profile: profile, session: session, feedback: nil, set_results: [])
    |> load_current()
    |> notify_parent()
  end

  # The stored session and what is on screen disagreed (a second tab, a stale page).
  defp resync(socket) do
    {profile, session} = QuestionBank.get_state(user_id(socket), section_id(socket), unit(socket))

    socket
    |> assign(profile: profile, session: session, feedback: nil)
    |> load_current()
    |> notify_parent()
  end

  # Show the session's current question, or none when the set is finished. The
  # recommendation can call an AI model, so it is computed when a set ends, never in render.
  defp load_current(socket) do
    key = QuestionBank.current_key(socket.assigns.session)
    question = key && Enum.find(questions(socket), &(&1.id == key))

    recommendation =
      case question do
        nil -> QuestionBank.recommendation(socket.assigns.profile, unit(socket))
        _ -> nil
      end

    assign(socket,
      question: question,
      shown_at: System.monotonic_time(:millisecond),
      recommendation: recommendation
    )
  end

  defp notify_parent(socket) do
    send(self(), {:question_bank_updated, unit(socket)})
    socket
  end

  # --- view helpers ---------------------------------------------------------

  defp render_nodes(nodes) do
    Content.render(
      %Oli.Rendering.Context{render_opts: %{render_errors: true, render_point_markers: false}},
      nodes,
      Content.Html
    )
    |> raw()
  end

  defp phase_title(session), do: Map.get(@phase_titles, session["phase"], "Question set")

  defp pct(nil), do: nil
  defp pct(score), do: round(score * 100)

  defp set_score(session), do: session["right"] / max(length(session["queue"] || []), 1)

  defp explain_now?(profile),
    do: QuestionBank.Strategy.knobs(profile.strategy).explain_timing == "immediate"

  defp primary_button,
    do:
      "inline-flex h-9 shrink-0 items-center justify-center rounded-lg bg-Fill-Buttons-fill-primary px-4 text-sm font-semibold text-Text-text-white hover:bg-Fill-Buttons-fill-primary-hover"

  defp secondary_button,
    do:
      "inline-flex h-9 shrink-0 items-center justify-center rounded-lg border border-Border-border-default px-4 text-sm font-semibold text-Text-text-high hover:bg-Surface-surface-secondary-hover"

  # --- render ---------------------------------------------------------------

  def render(%{active: false} = assigns) do
    ~H"""
    <div
      id={@id}
      data-unit-practice={@unit}
      data-practice-active="false"
      class="flex flex-col gap-2 rounded-xl border border-Border-border-subtle bg-Surface-surface-primary p-4"
    >
      <p class="text-sm text-Text-text-low">Practice this unit without leaving the page.</p>

      <div>
        <button
          type="button"
          id={"#{@id}-start"}
          phx-click="start_inline_practice"
          phx-target={@myself}
          class={primary_button()}
        >
          Start practice
        </button>
      </div>
    </div>
    """
  end

  def render(assigns) do
    assigns = assign(assigns, :mode, mode(%{assigns: assigns}))

    ~H"""
    <div
      id={@id}
      data-unit-practice={@unit}
      data-practice-active="true"
      data-practice-mode={@mode}
      class="flex flex-col gap-4 rounded-xl border border-Border-border-subtle bg-Surface-surface-primary p-4 md:p-5"
    >
      <div :if={@mode == :disabled} id={"#{@id}-disabled"} role="alert">
        <p class="text-sm text-Text-text-low">Practice is not available for this course yet.</p>
      </div>

      <div
        :if={@mode == :preview}
        id={"#{@id}-preview-note"}
        role="status"
        class="flex flex-col gap-3"
      >
        <p class="text-sm text-Text-text-low">
          Practice is personal to each student: it builds a learning profile from their own
          answers. Instructor preview shows it here read-only, and nothing is recorded.
        </p>

        <div>
          <button
            type="button"
            id={"#{@id}-close"}
            phx-click="close_practice"
            phx-target={@myself}
            class={secondary_button()}
          >
            Close practice
          </button>
        </div>
      </div>

      <.student_body
        :if={@mode == :student and @profile != nil}
        id={@id}
        myself={@myself}
        unit={@unit}
        profile={@profile}
        session={@session}
        question={@question}
        feedback={@feedback}
        set_results={@set_results}
        recommendation={@recommendation}
      />
    </div>
    """
  end

  defp student_body(assigns) do
    ~H"""
    <%!-- A question --%>
    <div
      :if={@question}
      id={"#{@id}-question-#{QuestionBankLive.dom_key(@question.id)}"}
      phx-hook="EvaluateMathJaxExpressions"
      class="flex flex-col gap-4"
    >
      <div class="flex flex-row justify-between gap-3 text-sm text-Text-text-low">
        <span id={"#{@id}-phase"} class="font-semibold">{phase_title(@session)}</span>
        <span id={"#{@id}-counter"}>
          Question {@session["pos"] + if(@feedback, do: 0, else: 1)} of {length(@session["queue"])}
        </span>
      </div>

      <div class="text-Text-text-high">{render_nodes(@question.stem)}</div>

      <div class="flex flex-col gap-2">
        <button
          :for={choice <- @question.choices}
          type="button"
          id={"#{@id}-choice-#{choice.id}"}
          phx-click="answer"
          phx-target={@myself}
          phx-value-choice={choice.id}
          disabled={@feedback != nil}
          class={[
            "rounded-lg border border-Border-border-subtle bg-Surface-surface-secondary p-3 text-left text-Text-text-high",
            QuestionBankLive.choice_class(@feedback, choice.id, explain_now?(@profile))
          ]}
        >
          {render_nodes(choice.content)}
        </button>
      </div>

      <div
        :if={@feedback}
        id={"#{@id}-feedback-#{QuestionBankLive.dom_key(@question.id)}"}
        phx-hook="EvaluateMathJaxExpressions"
        class="flex flex-col gap-2"
      >
        <p :if={explain_now?(@profile)} class="font-semibold text-Text-text-high">
          {if @feedback.correct, do: "Correct.", else: "Not quite."}
        </p>

        <div :if={explain_now?(@profile)} class="text-Text-text-high">
          {render_nodes(@question.feedback)}
        </div>

        <p :if={not explain_now?(@profile)} class="text-sm text-Text-text-low">
          Answer recorded. Explanations come at the end of the set.
        </p>

        <p :if={explain_now?(@profile)} class="text-sm italic text-Text-text-low">{@feedback.note}</p>

        <div>
          <button
            type="button"
            id={"#{@id}-next"}
            phx-click="next"
            phx-target={@myself}
            class={primary_button()}
          >
            {if QuestionBank.in_progress?(@session), do: "Next question", else: "Finish set"}
          </button>
        </div>
      </div>
    </div>
    <%!-- A finished set --%>
    <div
      :if={is_nil(@question)}
      id={"#{@id}-summary-#{@session["phase"]}-#{@session["set_no"]}"}
      phx-hook="EvaluateMathJaxExpressions"
      class="flex flex-col gap-3"
    >
      <h4 class="text-lg font-semibold text-Text-text-high">{phase_title(@session)} complete</h4>

      <p class="text-Text-text-high">
        You answered {@session["right"]} of {length(@session["queue"] || [])} correctly ({pct(
          set_score(@session)
        )}%).
      </p>

      <p :if={@session["phase"] == "diagnostic"} class="text-sm text-Text-text-low">
        That sets your starting point for this unit. Practice sets now focus on what the
        diagnostic found.
      </p>

      <p
        :if={@session["phase"] == "recheck" && @profile.unit_history[@unit]["gain"]}
        class="text-sm text-Text-text-low"
      >
        Compared with your diagnostic ({pct(@profile.unit_history[@unit]["diagnostic"])}%), that is
        a change of {pct(@profile.unit_history[@unit]["gain"])} points.
      </p>

      <p :if={@recommendation} id={"#{@id}-recommendation"} class="text-sm text-Text-text-low">
        {@recommendation}
      </p>

      <div :if={not explain_now?(@profile) and @set_results != []} class="flex flex-col gap-3">
        <div
          :for={r <- @set_results}
          class="border-t border-Border-border-subtle pt-3 text-Text-text-high"
        >
          <p class="font-semibold">{if r.correct, do: "Correct", else: "Missed"}</p>
          {render_nodes(r.question.feedback)}
        </div>
      </div>

      <div class="flex flex-row flex-wrap gap-3">
        <button
          type="button"
          id={"#{@id}-next-set"}
          phx-click="next_set"
          phx-target={@myself}
          class={primary_button()}
        >
          {if @session["phase"] == "diagnostic", do: "Start practice", else: "Next practice set"}
        </button>
        <button
          :if={@session["phase"] != "diagnostic"}
          type="button"
          id={"#{@id}-recheck"}
          phx-click="recheck"
          phx-target={@myself}
          class={secondary_button()}
        >
          Take the unit re-check
        </button>
      </div>
    </div>

    <div class="flex justify-end">
      <button
        type="button"
        id={"#{@id}-close"}
        phx-click="close_practice"
        phx-target={@myself}
        class={secondary_button()}
      >
        Close practice
      </button>
    </div>
    """
  end
end
