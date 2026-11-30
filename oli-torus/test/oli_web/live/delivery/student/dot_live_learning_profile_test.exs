defmodule OliWeb.Delivery.Student.DotLiveLearningProfileTest do
  # Switches the Question Bank on through application config, so it cannot run async.
  use ExUnit.Case, async: false
  use OliWeb.ConnCase

  import Phoenix.LiveViewTest
  import Oli.Factory

  alias Lti_1p3.Roles.ContextRoles
  alias Oli.Delivery.Sections
  alias Oli.QuestionBank
  alias Oli.QuestionBank.Profile
  alias Oli.Resources.ResourceType

  defp create_section(_) do
    author = insert(:author)
    project = insert(:project, authors: [author])

    page =
      insert(:revision,
        resource_type_id: ResourceType.get_id_by_type("page"),
        title: "Periodic Trends Page",
        duration_minutes: 10
      )

    container =
      insert(:revision, %{
        resource_type_id: ResourceType.get_id_by_type("container"),
        children: [page.resource_id],
        title: "Root Container"
      })

    Enum.each([page, container], fn revision ->
      insert(:project_resource, %{project_id: project.id, resource_id: revision.resource_id})
    end)

    publication =
      insert(:publication, %{project: project, root_resource_id: container.resource_id})

    Enum.each([page, container], fn revision ->
      insert(:published_resource, %{
        publication: publication,
        resource: revision.resource,
        revision: revision,
        author: author
      })
    end)

    section =
      insert(:section,
        base_project: project,
        title: "General Chemistry",
        start_date: ~U[2023-10-30 20:00:00Z],
        analytics_version: :v2,
        open_and_free: true,
        lti_1p3_deployment: nil,
        lti_1p3_deployment_id: nil
      )

    {:ok, section} = Sections.create_section_resources(section, publication)
    {:ok, _} = Sections.rebuild_contained_pages(section)
    section = Oli.Delivery.Sections.PostProcessing.apply(section, :all)

    %{section: section}
  end

  defp enroll(%{user: user, section: section}) do
    Sections.enroll(user.id, section.id, [ContextRoles.get_role(:context_learner)])
    Sections.mark_section_visited_for_student(section, user)
    :ok
  end

  # The reply streams in over a few hundred milliseconds; poll until it lands.
  defp await_html(view, fragment, attempts \\ 40) do
    html = render(view)

    cond do
      html =~ fragment ->
        html

      attempts == 0 ->
        flunk("expected page to eventually contain #{inspect(fragment)}")

      true ->
        Process.sleep(100)
        await_html(view, fragment, attempts - 1)
    end
  end

  defp enable_question_bank(_) do
    previous = Application.get_env(:oli, Oli.QuestionBank, [])
    Application.put_env(:oli, Oli.QuestionBank, Keyword.put(previous, :enabled, true))
    on_exit(fn -> Application.put_env(:oli, Oli.QuestionBank, previous) end)
    :ok
  end

  defp learning(user, section),
    do: user.id |> QuestionBank.get_profile(section.id) |> Profile.learning()

  describe "with the Question Bank on" do
    setup [:user_conn, :create_section, :enable_question_bank]

    setup context do
      enroll(context)
      :ok
    end

    test "shows the learning profile, collapsed, above the chat", %{conn: conn, section: section} do
      {:ok, view, _html} = live(conn, ~p"/sections/#{section.slug}/dot")

      assert has_element?(view, "#dot-learning-profile")
      assert has_element?(view, "#dot-learning-profile-toggle", "Show")
      refute has_element?(view, "#dot-learning-profile-body")

      view |> element("#dot-learning-profile-toggle") |> render_click()
      assert has_element?(view, "#dot-learning-profile-customize", "Customize learning style")
      assert has_element?(view, "#dot-form")
    end

    test "every student message is written back to their learning profile", %{
      conn: conn,
      user: user,
      section: section
    } do
      {:ok, view, _html} = live(conn, ~p"/sections/#{section.slug}/dot")

      view
      |> form("#dot-form",
        dot: %{message: "I'm confused about the aldol reaction, can you draw it in 3D?"}
      )
      |> render_submit()

      await_html(view, "confused about the aldol reaction")

      lp = learning(user, section)
      assert lp.source_counts["dot_chat"] == 1
      assert lp.type_cues["visual_spatial"] > 0.9
      assert [%{"struggle" => true} = signal] = lp.chat_signals
      refute inspect(signal) =~ "can you draw it"

      # and the card on the page reflects it without a reload
      view |> element("#dot-learning-profile-toggle") |> render_click()
      assert has_element?(view, "#dot-learning-profile-sources", "DOT chats: 1")
    end

    test "a student can customize their style from the chat page", %{
      conn: conn,
      user: user,
      section: section
    } do
      {:ok, view, _html} = live(conn, ~p"/sections/#{section.slug}/dot")

      view |> element("#dot-learning-profile-toggle") |> render_click()
      view |> element("#dot-learning-profile-customize") |> render_click()
      view |> element("#dot-learning-profile-pick-primary-rule_theory") |> render_click()
      view |> element("#dot-learning-profile-save") |> render_click()

      assert has_element?(
               view,
               "#dot-learning-profile-primary",
               "First-Principles & Rule Analyst"
             )

      assert learning(user, section).override["primary"] == "rule_theory"
    end

    test "a message with no profile cues still gets a normal reply", %{
      conn: conn,
      section: section
    } do
      {:ok, view, _html} = live(conn, ~p"/sections/#{section.slug}/dot")

      view
      |> form("#dot-form", dot: %{message: "Why does atomic radius decrease across a period?"})
      |> render_submit()

      html = await_html(view, "Revisit these RealChem problems")
      assert html =~ "Why does atomic radius decrease across a period?"
    end
  end

  describe "with the Question Bank off" do
    setup [:user_conn, :create_section]

    setup context do
      enroll(context)
      :ok
    end

    test "there is no learning profile card and nothing is written", %{
      conn: conn,
      user: user,
      section: section
    } do
      {:ok, view, _html} = live(conn, ~p"/sections/#{section.slug}/dot")
      refute has_element?(view, "#dot-learning-profile")

      view
      |> form("#dot-form", dot: %{message: "I'm confused about aldol"})
      |> render_submit()

      await_html(view, "confused about aldol")
      assert Oli.Repo.get_by(Oli.QuestionBank.ProfileRecord, user_id: user.id) == nil
    end
  end
end
