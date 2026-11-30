defmodule OliWeb.Delivery.Student.DotLiveTest do
  use ExUnit.Case, async: true
  use OliWeb.ConnCase

  import Phoenix.LiveViewTest
  import Oli.Factory

  alias Lti_1p3.Roles.ContextRoles
  alias Oli.Delivery.Sections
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

  describe "logged out" do
    test "redirects to login", %{conn: conn} do
      section =
        insert(:section,
          open_and_free: true,
          requires_enrollment: true,
          lti_1p3_deployment: nil,
          lti_1p3_deployment_id: nil
        )

      assert {:error, {:redirect, %{to: "/users/log_in"}}} =
               live(conn, ~p"/sections/#{section.slug}/dot")
    end
  end

  describe "enrolled student" do
    setup [:user_conn, :create_section]

    setup context do
      enroll(context)
      :ok
    end

    test "sees the chat with an empty state and the sidebar link", %{conn: conn, section: section} do
      {:ok, view, html} = live(conn, ~p"/sections/#{section.slug}/dot")

      assert html =~ "What are you working on?"
      assert has_element?(view, "#dot-form")
      assert has_element?(view, ~s|a[href^="/sections/#{section.slug}/dot"]|)
    end

    test "a message streams in a Socratic, profile-aware reply and is saved", %{
      conn: conn,
      section: section
    } do
      {:ok, view, _html} = live(conn, ~p"/sections/#{section.slug}/dot")

      view
      |> form("#dot-form", dot: %{message: "Why does atomic radius decrease across a period?"})
      |> render_submit()

      html = await_html(view, "Revisit these RealChem problems")

      assert html =~ "Why does atomic radius decrease across a period?"
      assert html =~ "I noticed you missed 3 Periodic Trends problems"
      assert html =~ "Ranking first ionization energy"
      # first rung of the ladder: guiding questions, not the worked answer
      refute html =~ "Worked example"
      assert has_element?(view, "#dot-threads", "Why does atomic radius decrease")
    end

    test "asking again on the same topic moves down the hint ladder", %{
      conn: conn,
      section: section
    } do
      {:ok, view, _html} = live(conn, ~p"/sections/#{section.slug}/dot")

      view |> form("#dot-form", dot: %{message: "explain periodic trends"}) |> render_submit()
      await_html(view, "Revisit these RealChem problems")

      view |> form("#dot-form", dot: %{message: "I'm stuck"}) |> render_submit()
      html = await_html(view, "effective nuclear charge")

      assert html =~ "Hint:"
    end

    test "starter prompts send a message", %{conn: conn, section: section} do
      {:ok, view, _html} = live(conn, ~p"/sections/#{section.slug}/dot")

      view
      |> element("button[phx-click='starter']", "Help me with a limiting reagent problem")
      |> render_click()

      html = await_html(view, "balanced equation")
      assert html =~ "Help me with a limiting reagent problem"
    end

    test "an attached image gets a mechanism reply", %{conn: conn, section: section} do
      {:ok, view, _html} = live(conn, ~p"/sections/#{section.slug}/dot")

      upload =
        file_input(view, "#dot-form", :attachment, [
          %{name: "mechanism.png", content: "not-really-a-png", type: "image/png"}
        ])

      render_upload(upload, "mechanism.png")

      view |> form("#dot-form", dot: %{message: ""}) |> render_submit()

      html = await_html(view, "Thanks for the image")
      assert html =~ "mechanism.png"
    end

    test "patching the route (sidebar toggle) does not crash the page", %{
      conn: conn,
      section: section
    } do
      {:ok, view, _html} = live(conn, ~p"/sections/#{section.slug}/dot")

      render_patch(view, ~p"/sections/#{section.slug}/dot?sidebar_expanded=false")

      assert has_element?(view, "#dot-form")
    end

    test "the mobile chats panel toggles", %{conn: conn, section: section} do
      {:ok, view, _html} = live(conn, ~p"/sections/#{section.slug}/dot")

      refute has_element?(view, "#dot-threads-mobile")

      view |> element("button[phx-click='toggle_threads']") |> render_click()
      assert has_element?(view, "#dot-threads-mobile")

      view |> element("button[phx-click='toggle_threads']") |> render_click()
      refute has_element?(view, "#dot-threads-mobile")
    end

    test "the composer knows when DOT is replying", %{conn: conn, section: section} do
      {:ok, view, _html} = live(conn, ~p"/sections/#{section.slug}/dot")
      assert has_element?(view, ~s|#dot-input[data-streaming="false"]|)

      view |> form("#dot-form", dot: %{message: "explain periodic trends"}) |> render_submit()
      assert has_element?(view, ~s|#dot-input[data-streaming="true"]|)

      await_html(view, "Revisit these RealChem problems")
      assert has_element?(view, ~s|#dot-input[data-streaming="false"]|)
    end

    test "internal problem links navigate, so no new tab", %{conn: conn, section: section} do
      {:ok, view, _html} = live(conn, ~p"/sections/#{section.slug}/dot")
      view |> form("#dot-form", dot: %{message: "explain periodic trends"}) |> render_submit()
      await_html(view, "Revisit these RealChem problems")

      assert has_element?(view, ~s|a[href="/sections/#{section.slug}/learn"]|, "Ranking first")
      refute has_element?(view, ~s|a[target="_blank"]|, "Ranking first")
    end

    test "empty submissions are ignored", %{conn: conn, section: section} do
      {:ok, view, _html} = live(conn, ~p"/sections/#{section.slug}/dot")

      view |> form("#dot-form", dot: %{message: "   "}) |> render_submit()

      assert render(view) =~ "What are you working on?"
    end

    test "saved threads can be reopened after a reload and started fresh", %{
      conn: conn,
      section: section
    } do
      {:ok, view, _html} = live(conn, ~p"/sections/#{section.slug}/dot")
      view |> form("#dot-form", dot: %{message: "How do I balance an equation?"}) |> render_submit()
      await_html(view, "<strong>fewest</strong>")

      {:ok, reloaded, html} = live(conn, ~p"/sections/#{section.slug}/dot")
      assert html =~ "What are you working on?"
      assert has_element?(reloaded, "#dot-threads", "How do I balance an equation?")

      reloaded
      |> element("#dot-threads button[phx-click='open_thread']")
      |> render_click()

      html = render(reloaded)
      assert html =~ "How do I balance an equation?"
      assert html =~ "Start by counting"
      refute html =~ "What are you working on?"

      reloaded |> element("#dot-threads button[phx-click='new_chat']") |> render_click()
      assert render(reloaded) =~ "What are you working on?"
    end

    test "a reply for a thread deleted mid-stream is dropped without crashing", %{
      conn: conn,
      section: section
    } do
      {:ok, view, _html} = live(conn, ~p"/sections/#{section.slug}/dot")
      view |> form("#dot-form", dot: %{message: "explain periodic trends"}) |> render_submit()

      # simulate deleting the thread from another tab while the reply streams
      [conversation] = Oli.Repo.all(Oli.Dot.Conversation)
      Oli.Repo.delete!(conversation)

      html = await_html(view, "no longer available")
      assert html =~ "no longer available"
      assert has_element?(view, ~s|#dot-input[data-streaming="false"]|)
    end

    test "a thread can be deleted", %{conn: conn, section: section} do
      {:ok, view, _html} = live(conn, ~p"/sections/#{section.slug}/dot")
      view |> form("#dot-form", dot: %{message: "How do I balance an equation?"}) |> render_submit()
      await_html(view, "<strong>fewest</strong>")

      view |> element("#dot-threads button[phx-click='delete_thread']") |> render_click()

      refute has_element?(view, "#dot-threads", "How do I balance an equation?")
      assert render(view) =~ "What are you working on?"
    end
  end

  describe "admin previewing a section (no student user)" do
    setup [:admin_conn, :create_section]

    test "can chat but nothing is saved", %{conn: conn, section: section} do
      {:ok, view, _html} = live(conn, ~p"/sections/#{section.slug}/dot")

      assert has_element?(view, "#dot-preview-notice")
      refute has_element?(view, "#dot-threads")

      view |> form("#dot-form", dot: %{message: "explain periodic trends"}) |> render_submit()
      await_html(view, "Revisit these RealChem problems")

      assert Oli.Repo.aggregate(Oli.Dot.Conversation, :count) == 0
      assert Oli.Repo.aggregate(Oli.Dot.Message, :count) == 0
    end
  end
end
