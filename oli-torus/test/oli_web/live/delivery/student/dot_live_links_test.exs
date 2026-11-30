defmodule OliWeb.Delivery.Student.DotLiveLinksTest do
  # Switches the Question Bank flag and DOT's profile provider: global application config.
  use OliWeb.ConnCase, async: false

  import Phoenix.LiveViewTest

  alias Lti_1p3.Roles.ContextRoles
  alias Oli.Delivery.Sections
  alias Oli.Dot.QuestionSearch
  alias Oli.DotTestCourse
  alias Oli.QuestionBank.{Profile, ProfileRecord, Response}
  alias Oli.Repo

  setup do
    previous_qb = Application.get_env(:oli, Oli.QuestionBank)
    previous_profiles = Application.get_env(:oli, :dot_profiles)

    Application.put_env(:oli, Oli.QuestionBank, enabled: true)
    Application.put_env(:oli, :dot_profiles, Oli.Dot.Profiles.QuestionBank)

    on_exit(fn ->
      restore(Oli.QuestionBank, previous_qb)
      restore(:dot_profiles, previous_profiles)
    end)
  end

  defp restore(key, nil), do: Application.delete_env(:oli, key)
  defp restore(key, value), do: Application.put_env(:oli, key, value)

  defp enroll(%{user: user, section: section}) do
    Sections.enroll(user.id, section.id, [ContextRoles.get_role(:context_learner)])
    Sections.mark_section_visited_for_student(section, user)
    :ok
  end

  # The reply streams in over a few hundred milliseconds; poll until it has landed and the
  # stream has ended (while it streams, the text is shown raw, without links).
  defp await_html(view, fragment, attempts \\ 40) do
    html = render(view)

    cond do
      html =~ fragment and html =~ ~s|data-streaming="false"| ->
        html

      attempts == 0 ->
        flunk("expected page to eventually contain #{inspect(fragment)}")

      true ->
        Process.sleep(100)
        await_html(view, fragment, attempts - 1)
    end
  end

  # A student who has missed every aldol question.
  defp seed_aldol_history(user, section) do
    now = DateTime.utc_now() |> DateTime.truncate(:second)

    profile =
      Enum.reduce(1..5, Profile.new(), fn _, acc ->
        Profile.record_response(
          acc,
          %{concept: "bank_aldol", correct: false, kind: "concept", seconds: 20},
          now
        )
      end)

    Repo.insert!(%ProfileRecord{
      user_id: user.id,
      section_id: section.id,
      data: Profile.to_map(profile),
      session: %{}
    })

    for entry <- QuestionSearch.for_concept("bank_aldol", limit: 10) do
      Repo.insert!(%Response{
        user_id: user.id,
        section_id: section.id,
        unit: entry.unit,
        phase: "practice",
        concept: entry.concept,
        question_key: entry.id,
        correct: false
      })
    end
  end

  describe "enrolled student" do
    setup [:user_conn]

    setup context do
      course = DotTestCourse.create()
      context = Map.merge(context, course)
      enroll(context)
      course
    end

    test "weaknesses and learning style come from the real history, with clickable links", %{
      conn: conn,
      user: user,
      section: section,
      pages: pages
    } do
      seed_aldol_history(user, section)
      {:ok, view, _html} = live(conn, ~p"/sections/#{section.slug}/dot")

      view
      |> form("#dot-form", dot: %{message: "Where am I weak and how do I learn?"})
      |> render_submit()

      html = await_html(view, "Where you are struggling")

      assert html =~ "aldol"
      assert html =~ "mastery over 5 tries"
      assert html =~ "How you learn"
      assert html =~ "You tend to answer quickly."

      lesson = ~s|a[href="/sections/#{section.slug}/lesson/#{pages.aldol.slug}"]|
      practice = ~s|a[href="/sections/#{section.slug}/question_bank?unit=2"]|

      assert has_element?(view, lesson, "Aldol Reactions")
      assert has_element?(view, practice)

      # in-app navigation, not a new tab
      assert has_element?(view, ~s|#{lesson}[data-phx-link="redirect"]|)
      refute has_element?(view, ~s|a[target="_blank"]|, "Aldol Reactions")
    end

    test "a student with no Question Bank history is told so and pointed at the diagnostic", %{
      conn: conn,
      section: section
    } do
      {:ok, view, _html} = live(conn, ~p"/sections/#{section.slug}/dot")

      view |> form("#dot-form", dot: %{message: "Where am I weak?"}) |> render_submit()

      html = await_html(view, "Question Bank history")

      assert html =~ "tell where you are weak"
      refute html =~ "mastery"
      assert has_element?(view, ~s|a[href="/sections/#{section.slug}/question_bank"]|)
    end

    test "a topic question shows matching course pages and practice problems as links", %{
      conn: conn,
      section: section,
      pages: pages
    } do
      {:ok, view, _html} = live(conn, ~p"/sections/#{section.slug}/dot")

      view |> form("#dot-form", dot: %{message: "help me with aldol"}) |> render_submit()

      html = await_html(view, "I found CHEM 8C material")

      assert html =~ "CHEM 8C pages on this topic"
      assert html =~ "Practice in the Question Bank"

      assert has_element?(
               view,
               ~s|a[href="/sections/#{section.slug}/lesson/#{pages.aldol.slug}"]|,
               "Aldol Reactions"
             )

      assert has_element?(view, ~s|a[href="/sections/#{section.slug}/question_bank?unit=2"]|)
      refute has_element?(view, ~s|a[target="_blank"]|, "Aldol Reactions")
    end

    test "the links are saved with the thread and survive a reload", %{
      conn: conn,
      section: section,
      pages: pages
    } do
      {:ok, view, _html} = live(conn, ~p"/sections/#{section.slug}/dot")
      view |> form("#dot-form", dot: %{message: "help me with aldol"}) |> render_submit()
      await_html(view, "I found CHEM 8C material")

      {:ok, reloaded, _html} = live(conn, ~p"/sections/#{section.slug}/dot")

      reloaded
      |> element("#dot-threads button[phx-click='open_thread']")
      |> render_click()

      assert has_element?(
               reloaded,
               ~s|a[href="/sections/#{section.slug}/lesson/#{pages.aldol.slug}"]|,
               "Aldol Reactions"
             )
    end
  end
end
