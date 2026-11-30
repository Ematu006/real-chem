defmodule OliWeb.Delivery.Student.QuestionBank.UnitPracticeComponentTest do
  # Not async: it switches the Question Bank on through app config.
  use ExUnit.Case, async: false
  use OliWeb.ConnCase

  import Phoenix.LiveViewTest
  import Oli.Factory

  alias Oli.QuestionBank.{ProfileRecord, Question}
  alias Oli.Repo
  alias OliWeb.Delivery.Student.QuestionBank.UnitPracticeComponent

  # A tiny LiveView that hosts the component the way LearnLive does: it passes the same assigns
  # and counts the messages the component sends to its parent.
  defmodule HostLive do
    use Phoenix.LiveView

    alias OliWeb.Delivery.Student.QuestionBank.UnitPracticeComponent

    def mount(_params, session, socket) do
      {:ok,
       assign(socket,
         section: Oli.Repo.get!(Oli.Delivery.Sections.Section, session["section_id"]),
         user: session["user_id"] && Oli.Repo.get!(Oli.Accounts.User, session["user_id"]),
         questions: session["questions"],
         preview: session["preview"],
         active: session["active"],
         updates: 0,
         closed: 0
       )}
    end

    def handle_info({:question_bank_updated, "1"}, socket),
      do: {:noreply, assign(socket, updates: socket.assigns.updates + 1)}

    def handle_info({:question_bank_closed, "1"}, socket),
      do: {:noreply, assign(socket, closed: socket.assigns.closed + 1, active: false)}

    def render(assigns) do
      ~H"""
      <.live_component
        module={UnitPracticeComponent}
        id="unit-practice-1"
        section={@section}
        current_user={@user}
        unit="1"
        questions={@questions}
        preview_mode={@preview}
        active={@active}
      />
      <span id="host-updates">{@updates}</span>
      <span id="host-closed">{@closed}</span>
      """
    end
  end

  defp paragraph(text),
    do: %{"type" => "p", "id" => "p-#{text}", "children" => [%{"text" => text}]}

  defp questions do
    for n <- 1..6 do
      %Question{
        id: "qb:test:q#{n}",
        resource_id: n,
        concept: "bank_concept_#{rem(n, 3)}",
        unit: "1",
        kind: "single_best",
        stem: [paragraph("Stem number #{n}")],
        choices: [
          %{id: "right", content: [paragraph("The right one")]},
          %{id: "wrong", content: [paragraph("The wrong one")]}
        ],
        correct_choice: "right",
        feedback: [paragraph("Because it is.")]
      }
    end
  end

  defp put_qb_enabled(enabled) do
    previous = Application.get_env(:oli, Oli.QuestionBank, [])
    Application.put_env(:oli, Oli.QuestionBank, Keyword.put(previous, :enabled, enabled))
    on_exit(fn -> Application.put_env(:oli, Oli.QuestionBank, previous) end)
  end

  defp host(conn, ctx, opts) do
    session = %{
      "section_id" => ctx.section.id,
      "user_id" => Keyword.get(opts, :user_id, ctx.user.id),
      "questions" => questions(),
      "preview" => Keyword.get(opts, :preview, false),
      "active" => Keyword.get(opts, :active, true)
    }

    live_isolated(conn, HostLive, session: session)
  end

  defp record(%{user: user, section: section}),
    do: Repo.get_by(ProfileRecord, user_id: user.id, section_id: section.id)

  defp answer(view), do: view |> element("#unit-practice-1-choice-right") |> render_click()
  defp next(view), do: view |> element("#unit-practice-1-next") |> render_click()

  # Answers (rightly) every question of the current set, up to its summary.
  defp finish_set(view) do
    cond do
      has_element?(view, "#unit-practice-1-choice-right:not([disabled])") ->
        answer(view)
        finish_set(view)

      has_element?(view, "#unit-practice-1-next") ->
        next(view)
        finish_set(view)

      true ->
        view
    end
  end

  setup do
    put_qb_enabled(true)
    %{user: insert(:user), section: insert(:section)}
  end

  describe "active student session" do
    test "starts the unit when opened and shows the first question", %{conn: conn} = ctx do
      {:ok, view, _html} = host(conn, ctx, [])

      assert has_element?(view, "#unit-practice-1[data-practice-active='true']")
      assert has_element?(view, "#unit-practice-1-phase", "Unit diagnostic")
      assert render(view) =~ ~r/Question 1 of \d+/
      assert has_element?(view, "#unit-practice-1", "Stem number")
      assert has_element?(view, "#unit-practice-1-choice-right", "The right one")
      assert has_element?(view, "#unit-practice-1-choice-wrong", "The wrong one")
      assert has_element?(view, "[phx-hook='EvaluateMathJaxExpressions']")

      assert %ProfileRecord{session: %{"units" => %{"1" => %{"phase" => "diagnostic"}}}} =
               record(ctx)

      # the parent is told the unit changed
      assert render(view) =~ ~s(id="host-updates">1<)
    end

    test "answering records the response and tells the parent", %{conn: conn} = ctx do
      {:ok, view, _html} = host(conn, ctx, [])

      answer(view)

      assert has_element?(view, "#unit-practice-1-next")
      refute has_element?(view, "#unit-practice-1-choice-right:not([disabled])")
      assert %ProfileRecord{session: %{"units" => %{"1" => %{"pos" => 1}}}} = record(ctx)
      assert render(view) =~ ~s(id="host-updates">2<)

      next(view)
      assert render(view) =~ ~r/Question 2 of \d+/
    end

    test "walks the diagnostic, a practice set and the unit re-check", %{conn: conn} = ctx do
      {:ok, view, _html} = host(conn, ctx, [])

      finish_set(view)
      assert has_element?(view, "#unit-practice-1", "Unit diagnostic complete")
      refute has_element?(view, "#unit-practice-1-recheck")

      view |> element("#unit-practice-1-next-set") |> render_click()
      assert has_element?(view, "#unit-practice-1-phase", "Practice set")

      finish_set(view)
      assert has_element?(view, "#unit-practice-1", "Practice set complete")

      view |> element("#unit-practice-1-recheck") |> render_click()
      assert has_element?(view, "#unit-practice-1-phase", "Unit re-check")

      finish_set(view)
      assert has_element?(view, "#unit-practice-1", "Unit re-check complete")
    end

    test "closing collapses the practice and tells the parent", %{conn: conn} = ctx do
      {:ok, view, _html} = host(conn, ctx, [])

      view |> element("#unit-practice-1-close") |> render_click()

      assert render(view) =~ ~s(id="host-closed">1<)
      assert has_element?(view, "#unit-practice-1[data-practice-active='false']")
      refute has_element?(view, "#unit-practice-1-choice-right")
    end
  end

  describe "inactive" do
    test "shows a start button and writes nothing until it is pressed", %{conn: conn} = ctx do
      {:ok, view, _html} = host(conn, ctx, active: false)

      assert has_element?(view, "#unit-practice-1[data-practice-active='false']")
      assert record(ctx) == nil

      view |> element("#unit-practice-1-start") |> render_click()

      assert has_element?(view, "#unit-practice-1[data-practice-active='true']")
      assert render(view) =~ ~r/Question 1 of \d+/
      assert %ProfileRecord{} = record(ctx)
    end
  end

  describe "read-only modes" do
    test "instructor preview shows a calm note and never writes", %{conn: conn} = ctx do
      {:ok, view, _html} = host(conn, ctx, preview: true)

      assert has_element?(view, "#unit-practice-1-preview-note", "nothing is recorded")
      refute has_element?(view, "#unit-practice-1-choice-right")
      assert record(ctx) == nil
    end

    test "no signed-in user shows the same note and never writes", %{conn: conn} = ctx do
      {:ok, view, _html} = host(conn, ctx, user_id: nil)

      assert has_element?(view, "#unit-practice-1-preview-note")
      assert Repo.all(ProfileRecord) == []
    end

    test "a disabled Question Bank shows an unavailable note", %{conn: conn} = ctx do
      put_qb_enabled(false)
      {:ok, view, _html} = host(conn, ctx, [])

      assert has_element?(view, "#unit-practice-1-disabled")
      assert record(ctx) == nil
    end
  end
end
