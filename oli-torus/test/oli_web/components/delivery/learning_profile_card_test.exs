defmodule OliWeb.Components.Delivery.LearningProfileCardTest do
  use OliWeb.ConnCase

  import Oli.Factory
  import Phoenix.LiveViewTest

  alias Oli.QuestionBank
  alias Oli.QuestionBank.{LearningProfile, Profile}
  alias OliWeb.Components.Delivery.LearningProfileCard

  # A tiny page that hosts the card, the way a student page would.
  defmodule HostLive do
    use Phoenix.LiveView

    def mount(_params, %{"user_id" => user_id, "section_id" => section_id} = session, socket) do
      {:ok,
       assign(socket,
         user_id: user_id,
         section_id: section_id,
         compact: session["compact"] || false,
         tailoring: session["tailoring"]
       )}
    end

    def render(assigns) do
      ~H"""
      <.live_component
        module={OliWeb.Components.Delivery.LearningProfileCard}
        id="card"
        user_id={@user_id}
        section_id={@section_id}
        compact={@compact}
        tailoring={@tailoring}
      />
      """
    end
  end

  @now ~U[2026-11-30 12:00:00Z]

  setup do
    %{user: insert(:user), section: insert(:section)}
  end

  defp seed(ctx, fun \\ & &1) do
    QuestionBank.update_profile(ctx.user.id, ctx.section.id, fn _ ->
      profile =
        Enum.reduce(1..8, Profile.new(), fn n, acc ->
          Profile.record_response(
            acc,
            %{
              concept: if(n <= 3, do: "bank_aldol", else: "bank_claisen"),
              correct: n > 3,
              kind: "mechanism",
              learning_types: ["arrow_mechanism", "visual_spatial"]
            },
            @now
          )
        end)

      fun.(profile)
    end)
  end

  defp host(conn, ctx, extra \\ %{}) do
    live_isolated(conn, HostLive,
      session: Map.merge(%{"user_id" => ctx.user.id, "section_id" => ctx.section.id}, extra)
    )
  end

  defp learning(ctx),
    do: ctx.user.id |> QuestionBank.get_profile(ctx.section.id) |> Profile.learning()

  describe "rendering" do
    test "an empty profile invites the student to practice, and still offers customizing",
         %{
           conn: conn
         } = ctx do
      {:ok, view, html} = host(conn, ctx)

      assert html =~ "Your learning profile"
      assert html =~ "Not enough evidence yet"
      refute has_element?(view, "#card-primary")
      assert has_element?(view, "#card-customize", "Customize learning style")
      assert has_element?(view, "#card-sources", "Quizzes:")
    end

    test "shows primary and secondary types, the auto-detect tag, focus and strengths",
         %{
           conn: conn
         } = ctx do
      seed(ctx)
      {:ok, view, _html} = host(conn, ctx)

      assert has_element?(view, "#card-mode", "AI auto-detect")
      assert has_element?(view, "#card-primary", "Arrow-Pushing Mechanist")
      assert has_element?(view, "#card-secondary-visual_spatial", "Visual & Spatial Mapper")
      assert has_element?(view, "#card-primary", "curved arrows")

      # bank_aldol was missed 3 times: it is the focus; bank_claisen was aced
      assert has_element?(view, "#card-focus", "Aldol")
      refute has_element?(view, "#card-focus", "Claisen")
      assert has_element?(view, "#card-strengths", "Claisen")
      assert has_element?(view, "#card-focus", "%")
      assert has_element?(view, "#card-strengths", "%")
    end

    test "shows the source counters: quizzes, DOT chats and graded lessons",
         %{conn: conn} = ctx do
      seed(ctx, fn profile ->
        lp = profile |> Profile.learning() |> LearningProfile.add_source("dot_chat", 3)
        lp = LearningProfile.add_source(lp, "course_graded", 2)
        %{profile | learning_profile: lp}
      end)

      {:ok, view, _html} = host(conn, ctx)

      assert has_element?(view, "#card-sources li", "Quizzes: 8")
      assert has_element?(view, "#card-sources li", "DOT chats: 3")
      assert has_element?(view, "#card-sources li", "Graded lessons: 2")
    end

    test "lists concepts DOT noticed confusion about, even with no quiz history",
         %{conn: conn} = ctx do
      QuestionBank.update_profile(ctx.user.id, ctx.section.id, fn profile ->
        Profile.record_chat(profile, %{"struggle" => true, "concepts" => ["bank_michael"]})
      end)

      {:ok, view, _html} = host(conn, ctx)
      assert has_element?(view, "#card-focus", "Michael")
      assert has_element?(view, "#card-focus", "from chat")
      assert has_element?(view, "#card-focus", "You asked DOT about this 1 time.")
    end

    test "the live mid-set tailoring badge appears only when there is one", %{conn: conn} = ctx do
      seed(ctx)
      {:ok, view, _html} = host(conn, ctx)
      refute has_element?(view, "#card-tailoring")

      {:ok, view, _html} =
        host(conn, ctx, %{
          "tailoring" => "Tailored next questions toward Aldol (Arrow-Pushing Mechanist)"
        })

      assert has_element?(
               view,
               "#card-tailoring",
               "Tailored next questions toward Aldol (Arrow-Pushing Mechanist)"
             )
    end

    test "compact mode starts collapsed and expands on demand", %{conn: conn} = ctx do
      seed(ctx)
      {:ok, view, _html} = host(conn, ctx, %{"compact" => true})

      assert has_element?(view, "#card-toggle", "Show")
      refute has_element?(view, "#card-body")

      view |> element("#card-toggle") |> render_click()
      assert has_element?(view, "#card-body")
      assert has_element?(view, "#card-toggle", "Hide")

      view |> element("#card-toggle") |> render_click()
      refute has_element?(view, "#card-body")
    end

    test "uses design tokens only, so light and dark follow the theme", %{conn: conn} = ctx do
      seed(ctx)
      {:ok, _view, html} = host(conn, ctx)

      assert html =~ "bg-Surface-surface-primary"
      assert html =~ "border-Border-border-subtle"
      assert html =~ "text-Text-text-high"
      assert html =~ "bg-Fill-Chip-Green"
      refute html =~ "bg-white"
      refute html =~ "bg-gray-"
    end

    test "renders on its own with render_component", %{} = ctx do
      seed(ctx)

      html =
        render_component(LearningProfileCard,
          id: "solo",
          user_id: ctx.user.id,
          section_id: ctx.section.id
        )

      assert html =~ "Arrow-Pushing Mechanist"
      assert html =~ ~s(id="solo")
    end
  end

  describe "customizing the learning style" do
    test "choose a primary and two secondary types, save, and the profile follows",
         %{conn: conn} = ctx do
      seed(ctx)
      {:ok, view, _html} = host(conn, ctx)

      refute has_element?(view, "#card-editor")
      view |> element("#card-customize") |> render_click()
      assert has_element?(view, "#card-editor")

      # all ten types are on offer
      for id <- LearningProfile.type_ids() do
        assert has_element?(view, "#card-pick-primary-#{id}")
        assert has_element?(view, "#card-pick-secondary-#{id}")
      end

      view |> element("#card-pick-primary-worked_example") |> render_click()
      # the editor opens on the AI's pick (visual_spatial is secondary): drop it first
      view |> element("#card-pick-secondary-visual_spatial") |> render_click()
      view |> element("#card-pick-secondary-rule_theory") |> render_click()
      view |> element("#card-pick-secondary-error_spotter") |> render_click()
      view |> element("#card-save") |> render_click()

      refute has_element?(view, "#card-editor")
      assert has_element?(view, "#card-mode", "Custom")
      assert has_element?(view, "#card-primary", "Worked-Example Learner")
      assert has_element?(view, "#card-secondary-rule_theory", "First-Principles & Rule Analyst")
      assert has_element?(view, "#card-secondary-error_spotter", "Error-Spotter")
      assert has_element?(view, "#card-reset", "Reset to AI Auto-Detect")

      lp = learning(ctx)

      assert lp.override == %{
               "mode" => "custom",
               "primary" => "worked_example",
               "secondary" => ["rule_theory", "error_spotter"]
             }

      # the AI read underneath is untouched and still collecting
      assert lp.primary_type == "arrow_mechanism"
    end

    test "only two secondary types, and the primary cannot also be secondary",
         %{conn: conn} = ctx do
      seed(ctx)
      {:ok, view, _html} = host(conn, ctx)
      view |> element("#card-customize") |> render_click()

      view |> element("#card-pick-primary-rule_theory") |> render_click()
      # visual_spatial is already a secondary pick (the AI's); add one more, then a third
      view |> element("#card-pick-secondary-worked_example") |> render_click()

      html = view |> element("#card-pick-secondary-error_spotter") |> render_click()
      assert html =~ "Pick up to two secondary types."

      # the primary's own secondary button is disabled
      assert has_element?(view, "#card-pick-secondary-rule_theory[disabled]")

      view |> element("#card-save") |> render_click()
      assert learning(ctx).override["secondary"] == ["visual_spatial", "worked_example"]
    end

    test "moving a type to primary drops it from the secondary list", %{conn: conn} = ctx do
      {:ok, view, _html} = host(conn, ctx)
      view |> element("#card-customize") |> render_click()

      view |> element("#card-pick-primary-rule_theory") |> render_click()
      view |> element("#card-pick-secondary-worked_example") |> render_click()
      view |> element("#card-pick-primary-worked_example") |> render_click()
      view |> element("#card-save") |> render_click()

      assert learning(ctx).override == %{
               "mode" => "custom",
               "primary" => "worked_example",
               "secondary" => []
             }
    end

    test "saving without a primary shows a message and changes nothing", %{conn: conn} = ctx do
      {:ok, view, _html} = host(conn, ctx)
      view |> element("#card-customize") |> render_click()

      html = view |> element("#card-save") |> render_click()
      assert html =~ "Pick a primary learning type first."
      assert has_element?(view, "#card-editor")
      refute LearningProfile.custom?(learning(ctx))
    end

    test "Cancel closes the editor without saving", %{conn: conn} = ctx do
      {:ok, view, _html} = host(conn, ctx)
      view |> element("#card-customize") |> render_click()
      view |> element("#card-pick-primary-rule_theory") |> render_click()
      view |> element("#card-cancel") |> render_click()

      refute has_element?(view, "#card-editor")
      refute LearningProfile.custom?(learning(ctx))
    end

    test "the editor opens on the types already in force", %{conn: conn} = ctx do
      seed(ctx)
      {:ok, view, _html} = host(conn, ctx)
      view |> element("#card-customize") |> render_click()

      assert has_element?(view, ~s|#card-pick-primary-arrow_mechanism[aria-pressed="true"]|)
      assert has_element?(view, ~s|#card-pick-secondary-visual_spatial[aria-pressed="true"]|)
      assert has_element?(view, ~s|#card-pick-primary-rule_theory[aria-pressed="false"]|)
    end

    test "Reset to AI Auto-Detect goes back to what the AI found", %{conn: conn} = ctx do
      seed(ctx)

      {:ok, _} =
        QuestionBank.set_learning_type_override(
          ctx.user.id,
          ctx.section.id,
          "exam_application",
          []
        )

      {:ok, view, _html} = host(conn, ctx)
      assert has_element?(view, "#card-mode", "Custom")
      assert has_element?(view, "#card-primary", "Exam-Style Integrator")

      view |> element("#card-reset") |> render_click()

      assert has_element?(view, "#card-mode", "AI auto-detect")
      assert has_element?(view, "#card-primary", "Arrow-Pushing Mechanist")
      refute has_element?(view, "#card-reset")
      refute LearningProfile.custom?(learning(ctx))
    end

    test "can choose a style before there is any evidence", %{conn: conn} = ctx do
      {:ok, view, _html} = host(conn, ctx)
      view |> element("#card-customize") |> render_click()
      view |> element("#card-pick-primary-visual_spatial") |> render_click()
      view |> element("#card-save") |> render_click()

      assert has_element?(view, "#card-primary", "Visual & Spatial Mapper")
      assert has_element?(view, "#card-mode", "Custom")
    end

    test "a forged or unknown type id is ignored", %{conn: conn} = ctx do
      {:ok, view, _html} = host(conn, ctx)
      view |> element("#card-customize") |> render_click()

      view |> element("#card-pick-primary-rule_theory") |> render_click(%{"type" => "<script>"})
      view |> element("#card-pick-secondary-rule_theory") |> render_click(%{"type" => "nope"})

      html = view |> element("#card-save") |> render_click()
      assert html =~ "Pick a primary learning type first."
    end
  end
end
