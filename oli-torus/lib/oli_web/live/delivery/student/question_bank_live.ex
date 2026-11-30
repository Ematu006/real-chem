defmodule OliWeb.Delivery.Student.QuestionBankLive do
  @moduledoc """
  The student's adaptive Question Bank.

  Pick a unit, take a 10-question diagnostic, then practice in sets of 10 that
  follow your learning profile, and finish with a unit re-check. See
  `Oli.QuestionBank` for the flow and `docs/question-bank-algorithm.md` for
  the algorithm.

  Answers here are ungraded practice: they update the student's profile but
  do not touch Torus attempts or the gradebook. Instructor preview shows an
  explanation only and writes nothing.
  """

  use OliWeb, :live_view

  alias Oli.QuestionBank
  alias Oli.QuestionBank.{CourseSync, Mastery, Question, Strategy, Style}
  alias Oli.QuestionBank.Advisor.Heuristic
  alias Oli.Rendering.Content
  alias OliWeb.Components.Delivery.LearningProfileCard

  @phase_titles %{
    "diagnostic" => "Unit diagnostic",
    "practice" => "Practice set",
    "recheck" => "Unit re-check"
  }

  def mount(_params, _session, socket) do
    user = socket.assigns.ctx.user

    cond do
      not QuestionBank.enabled?() ->
        {:ok, assign(socket, active_tab: :question_bank, mode: :disabled)}

      socket.assigns[:preview_mode] == true or is_nil(user) ->
        {:ok, assign(socket, active_tab: :question_bank, mode: :preview)}

      true ->
        mount_student(socket, user)
    end
  end

  defp mount_student(socket, user) do
    section = socket.assigns.section

    # Pull in graded Torus work so the profile is current when the page opens.
    if connected?(socket), do: CourseSync.safe_sync(user.id, section.id)

    {profile, session} = QuestionBank.get_state(user.id, section.id)

    {:ok,
     assign(socket,
       active_tab: :question_bank,
       mode: :student,
       questions_by_unit: QuestionBank.questions_by_unit(section),
       titles: Question.unit_titles(),
       profile: profile,
       session: session,
       recommendation: nil,
       unit: nil,
       question: nil,
       feedback: nil,
       shown_at: nil,
       set_results: []
     )}
  end

  # `?unit=n` (the links DOT and the course give out) opens that unit directly. Anything
  # else, including an unknown unit, a unit with no questions here, an unavailable question bank or the unit already
  # open, is ignored and leaves the unit picker as it was.
  def handle_params(
        %{"unit" => unit},
        _uri,
        %{assigns: %{mode: :student, unit: current, titles: titles}} = socket
      )
      when is_binary(unit) and unit != current do
    case Map.has_key?(titles, unit) and unit_questions(socket, unit) != [] do
      true -> {:noreply, start_unit(socket, unit)}
      false -> {:noreply, socket}
    end
  end

  def handle_params(_params, _uri, socket), do: {:noreply, socket}

  # --- events ---------------------------------------------------------------

  def handle_event("pick_unit", %{"unit" => unit}, %{assigns: %{mode: :student}} = socket) do
    {:noreply, start_unit(socket, unit)}
  end

  def handle_event(
        "answer",
        %{"choice" => choice},
        %{assigns: %{question: %Question{} = q, feedback: nil}} = socket
      ) do
    seconds = div(System.monotonic_time(:millisecond) - socket.assigns.shown_at, 1000)

    case QuestionBank.answer(user_id(socket), section_id(socket), socket.assigns.unit, q, choice,
           seconds: seconds,
           questions: unit_questions(socket, socket.assigns.unit)
         ) do
      {:ok, result} ->
        {:noreply,
         socket
         |> assign(
           profile: result.profile,
           session: result.session,
           feedback: Map.put(result, :chosen, choice),
           set_results: socket.assigns.set_results ++ [Map.put(result, :chosen, choice)]
         )
         |> assign_recommendation()}

      {:error, _reason} ->
        {:noreply, resync(socket)}
    end
  end

  def handle_event("answer", _params, socket), do: {:noreply, socket}

  def handle_event("next", _params, socket) do
    {:noreply, socket |> assign(feedback: nil) |> load_current()}
  end

  def handle_event("next_set", _params, socket) do
    unit = socket.assigns.unit

    {profile, session} =
      QuestionBank.next_set(
        user_id(socket),
        section_id(socket),
        unit,
        unit_questions(socket, unit)
      )

    {:noreply,
     socket
     |> assign(profile: profile, session: session, feedback: nil, set_results: [])
     |> assign_recommendation()
     |> load_current()}
  end

  def handle_event("recheck", _params, socket) do
    unit = socket.assigns.unit

    {profile, session} =
      QuestionBank.start_recheck(
        user_id(socket),
        section_id(socket),
        unit,
        unit_questions(socket, unit)
      )

    {:noreply,
     socket
     |> assign(profile: profile, session: session, feedback: nil, set_results: [])
     |> assign_recommendation()
     |> load_current()}
  end

  def handle_event("back", _params, socket) do
    {:noreply, assign(socket, unit: nil, question: nil, feedback: nil, set_results: [])}
  end

  # --- state helpers --------------------------------------------------------

  defp user_id(socket), do: socket.assigns.ctx.user.id
  defp section_id(socket), do: socket.assigns.section.id
  defp unit_questions(socket, unit), do: Map.get(socket.assigns.questions_by_unit, unit, [])

  defp start_unit(socket, unit) do
    {profile, session} =
      QuestionBank.start_unit(
        user_id(socket),
        section_id(socket),
        unit,
        unit_questions(socket, unit)
      )

    socket
    |> assign(unit: unit, profile: profile, session: session, feedback: nil, set_results: [])
    |> assign_recommendation()
    |> load_current()
  end

  # Show the session's current question, or none when the set is finished.
  defp load_current(socket) do
    key = QuestionBank.current_key(socket.assigns.session)
    question = key && Enum.find(unit_questions(socket, socket.assigns.unit), &(&1.id == key))

    assign(socket, question: question, shown_at: System.monotonic_time(:millisecond))
  end

  # The stored session and what is on screen disagreed (second tab, stale page).
  defp resync(socket) do
    {profile, session} =
      QuestionBank.get_state(user_id(socket), section_id(socket), socket.assigns.unit)

    socket
    |> assign(profile: profile, session: session, feedback: nil)
    |> assign_recommendation()
    |> load_current()
  end

  # The recommendation can call an AI model, so it is computed here, when the
  # profile changes, and never inside `render/1`, which runs on every update.
  defp assign_recommendation(%{assigns: %{unit: nil}} = socket),
    do: assign(socket, recommendation: nil)

  defp assign_recommendation(socket) do
    assign(socket,
      recommendation: QuestionBank.recommendation(socket.assigns.profile, socket.assigns.unit)
    )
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

  defp pct(nil), do: nil
  defp pct(score), do: round(score * 100)

  @doc false
  # Question ids look like `qb:bank_aldol:some-slug`. Colons are legal in an
  # HTML id but awkward in CSS selectors, so DOM ids use a normalized form.
  def dom_key(id), do: String.replace(id, ~r/[^A-Za-z0-9_-]/, "-")

  defp unit_title(titles, unit), do: Map.get(titles, unit, "Unit #{unit}")

  defp unit_status(profile, unit) do
    case QuestionBank.unit_state(profile, unit) do
      :not_started -> "Not started"
      :diagnostic_done -> "Diagnostic done, #{pct(profile.unit_history[unit]["diagnostic"])}%"
      :rechecked -> "Re-checked, #{pct(profile.unit_history[unit]["checkpoint"])}%"
    end
  end

  defp sorted_units(questions_by_unit) do
    questions_by_unit |> Map.keys() |> Enum.sort_by(&String.to_integer/1)
  end

  defp phase_title(session), do: Map.get(@phase_titles, session["phase"], "Question set")

  defp set_score(session), do: session["right"] / max(length(session["queue"] || []), 1)

  # The unit's concepts, weakest first, for the "your profile" panel.
  defp concept_rows(profile, questions) do
    questions
    |> Enum.map(& &1.concept)
    |> Enum.uniq()
    |> Enum.map(fn concept ->
      m = Map.get(profile.concepts, concept, Mastery.new())
      %{label: Heuristic.label(concept), seen: m.seen, mean: Mastery.mean(m)}
    end)
    |> Enum.sort_by(& &1.mean)
  end

  defp style_lines(profile) do
    s = Style.summary(profile.style)

    [
      s[:pace] == :fast && "You tend to answer quickly.",
      s[:pace] == :deliberate && "You take your time on each question.",
      is_binary(s[:strongest_kind]) && "Strongest type: #{s.strongest_kind}.",
      is_binary(s[:weakest_kind]) && "Weakest type: #{s.weakest_kind}.",
      s[:reading_helps] == true && "You do better after reading the lesson first."
    ]
    |> Enum.filter(&is_binary/1)
  end

  defp explain_now?(profile) do
    Strategy.knobs(profile.strategy).explain_timing == "immediate"
  end

  @doc false
  # Styling for one answer choice. With explanations deferred to the end of the
  # set (`explain_now?` false) the chosen choice is marked neutrally, so the
  # colors do not give away right and wrong before the summary.
  def choice_class(feedback, choice_id, explain_now?) do
    cond do
      is_nil(feedback) ->
        "hover:bg-black/10 dark:hover:bg-white/10 cursor-pointer"

      not explain_now? and choice_id == feedback.chosen ->
        "bg-black/10 dark:bg-white/10 border-current"

      not explain_now? ->
        "opacity-60"

      choice_id == feedback.question.correct_choice ->
        "bg-green-600/20 border-green-600"

      choice_id == feedback.chosen ->
        "bg-red-600/20 border-red-600"

      true ->
        "opacity-60"
    end
  end

  def render(%{mode: :disabled} = assigns) do
    ~H"""
    <.hero_banner class="bg-practice">
      <h1 class="text-4xl md:text-6xl mb-8 text-Text-text-white">Question Bank</h1>
    </.hero_banner>

    <div class="container mx-auto mt-6 px-3 md:px-16" role="alert">
      <p>The Question Bank is not available for this course yet.</p>
    </div>
    """
  end

  def render(%{mode: :preview} = assigns) do
    ~H"""
    <.hero_banner class="bg-practice">
      <h1 class="text-4xl md:text-6xl mb-8 text-Text-text-white">Question Bank</h1>
    </.hero_banner>

    <div class="container mx-auto mt-6 px-3 md:px-16" role="status">
      <p>
        The Question Bank is personal to each student: it builds a learning profile from their
        answers. Instructor preview shows this page only; nothing is recorded.
      </p>
    </div>
    """
  end

  def render(assigns) do
    ~H"""
    <.hero_banner class="bg-practice">
      <h1 class="text-4xl md:text-6xl mb-8 text-Text-text-white">Question Bank</h1>
    </.hero_banner>

    <div class="container mx-auto flex flex-col mt-6 px-3 md:px-16 pb-12 gap-6">
      <%!-- Unit picker --%>
      <div :if={is_nil(@unit)}>
        <p class="mb-6">
          Pick a unit. A short diagnostic finds what you already know, then practice adapts to you
          and gets more personal the longer you use it.
        </p>

        <div :if={@questions_by_unit == %{}} role="alert" class="text-center">
          <h6>There are no Question Bank questions in this course yet</h6>
        </div>

        <div
          :for={unit <- sorted_units(@questions_by_unit)}
          class="flex flex-row items-center justify-between rounded-lg bg-black/5 dark:bg-white/5 mb-4 p-6"
        >
          <div>
            <h5 class="text-xl font-bold">Unit {unit}: {unit_title(@titles, unit)}</h5>

            <p class="text-sm">
              {length(@questions_by_unit[unit])} questions · {unit_status(@profile, unit)}
            </p>
          </div>

          <button
            id={"qb-unit-#{unit}"}
            phx-click="pick_unit"
            phx-value-unit={unit}
            class="rounded px-4 py-2 bg-Fill-Buttons-fill-primary hover:bg-Fill-Buttons-fill-primary-hover text-Text-text-white"
          >
            {if @profile.unit_history[unit], do: "Continue", else: "Start"}
          </button>
        </div>
      </div>
      <%!-- A question --%>
      <div
        :if={@unit && @question}
        id={"qb-question-#{dom_key(@question.id)}"}
        phx-hook="EvaluateMathJaxExpressions"
        class="rounded-lg bg-black/5 dark:bg-white/5 p-6"
      >
        <div class="flex flex-row justify-between text-sm mb-4">
          <span>Unit {@unit} · {phase_title(@session)}</span>
          <span>
            Question {@session["pos"] + if(@feedback, do: 0, else: 1)} of {length(@session["queue"])}
          </span>
        </div>

        <div class="mb-4">{render_nodes(@question.stem)}</div>

        <div class="flex flex-col gap-2">
          <button
            :for={choice <- @question.choices}
            id={"qb-choice-#{choice.id}"}
            phx-click="answer"
            phx-value-choice={choice.id}
            disabled={@feedback != nil}
            class={[
              "text-left rounded border border-transparent p-3 bg-black/5 dark:bg-white/5",
              choice_class(@feedback, choice.id, explain_now?(@profile))
            ]}
          >
            {render_nodes(choice.content)}
          </button>
        </div>

        <div
          :if={@feedback}
          id={"qb-feedback-#{dom_key(@question.id)}"}
          phx-hook="EvaluateMathJaxExpressions"
          class="mt-6"
        >
          <p :if={explain_now?(@profile)}>
            <strong>{if @feedback.correct, do: "Correct.", else: "Not quite."}</strong>
          </p>

          <div :if={explain_now?(@profile)} class="my-2">{render_nodes(@question.feedback)}</div>

          <p :if={not explain_now?(@profile)} class="text-sm">
            Answer recorded. Explanations come at the end of the set.
          </p>

          <p :if={explain_now?(@profile)} class="text-sm italic">{@feedback.note}</p>

          <button
            id="qb-next"
            phx-click="next"
            class="mt-4 rounded px-4 py-2 bg-Fill-Buttons-fill-primary hover:bg-Fill-Buttons-fill-primary-hover text-Text-text-white"
          >
            {if QuestionBank.in_progress?(@session), do: "Next question", else: "Finish set"}
          </button>
        </div>
      </div>
      <%!-- A finished set --%>
      <div
        :if={@unit && is_nil(@question)}
        id={"qb-summary-#{@session["phase"]}-#{@session["set_no"]}"}
        phx-hook="EvaluateMathJaxExpressions"
        class="rounded-lg bg-black/5 dark:bg-white/5 p-6"
      >
        <h5 class="text-2xl font-bold mb-2">{phase_title(@session)} complete</h5>

        <p class="mb-4">
          You answered {@session["right"]} of {length(@session["queue"])} correctly ({pct(
            set_score(@session)
          )}%).
        </p>

        <p :if={@session["phase"] == "diagnostic"} class="mb-4">
          That sets your starting point for this unit. Practice sets now focus on what the
          diagnostic found.
        </p>

        <p :if={@session["phase"] == "recheck" && @profile.unit_history[@unit]["gain"]} class="mb-4">
          Compared with your diagnostic ({pct(@profile.unit_history[@unit]["diagnostic"])}%), that is
          a change of {pct(@profile.unit_history[@unit]["gain"])} points. The course uses this to
          tune how it adapts to you in the next unit.
        </p>

        <div :if={not explain_now?(@profile) and @set_results != []} class="mb-4">
          <div
            :for={r <- @set_results}
            class="mb-3 border-t border-black/10 dark:border-white/10 pt-3"
          >
            <p class="font-semibold">{if r.correct, do: "Correct", else: "Missed"}</p>
            {render_nodes(r.question.feedback)}
          </div>
        </div>

        <div class="flex flex-row gap-3 flex-wrap">
          <button
            id="qb-next-set"
            phx-click="next_set"
            class="rounded px-4 py-2 bg-Fill-Buttons-fill-primary hover:bg-Fill-Buttons-fill-primary-hover text-Text-text-white"
          >
            {if @session["phase"] == "diagnostic", do: "Start practice", else: "Next practice set"}
          </button>

          <button
            :if={@session["phase"] != "diagnostic"}
            id="qb-recheck"
            phx-click="recheck"
            class="rounded px-4 py-2 border border-current"
          >
            Take the unit re-check
          </button>

          <button id="qb-back" phx-click="back" class="rounded px-4 py-2 border border-current">
            Back to units
          </button>
        </div>
      </div>
      <%!-- The learning profile: types, focus, sources and the customize panel --%>
      <.live_component
        module={LearningProfileCard}
        id="qb-learning-profile"
        user_id={@ctx.user.id}
        section_id={@section.id}
        tailoring={@unit && @session["rebalanced_reason"]}
        version={{@session["set_no"], @session["pos"]}}
      />
      <%!-- The student's profile for this unit --%>
      <div :if={@unit} id="qb-profile" class="rounded-lg bg-black/5 dark:bg-white/5 p-6">
        <h5 class="text-xl font-bold mb-3">Your learning profile</h5>

        <p class="mb-4 text-sm">{@recommendation}</p>

        <div
          :for={row <- concept_rows(@profile, unit_questions_for(@questions_by_unit, @unit))}
          class="mb-2"
        >
          <div class="flex flex-row justify-between text-sm">
            <span>{row.label}</span>
            <span>{if row.seen == 0, do: "not seen yet", else: "#{pct(row.mean)}%"}</span>
          </div>

          <div class="h-2 rounded bg-black/10 dark:bg-white/10">
            <div
              class="h-2 rounded bg-Fill-Buttons-fill-primary"
              style={"width: #{if row.seen == 0, do: 0, else: pct(row.mean)}%"}
            >
            </div>
          </div>
        </div>

        <ul :if={style_lines(@profile) != []} class="mt-4 text-sm list-disc pl-5">
          <li :for={line <- style_lines(@profile)}>{line}</li>
        </ul>
      </div>
    </div>
    """
  end

  defp unit_questions_for(questions_by_unit, unit), do: Map.get(questions_by_unit, unit, [])
end
