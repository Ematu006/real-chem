defmodule OliWeb.Delivery.Student.LearnLiveUnitsTest do
  # Not async: it switches the Question Bank and the default Learn view through app config.
  use ExUnit.Case, async: false
  use OliWeb.ConnCase

  import Phoenix.LiveViewTest
  import Oli.Factory

  alias Lti_1p3.Roles.ContextRoles
  alias Oli.Delivery.Attempts.Core
  alias Oli.Delivery.Sections
  alias Oli.QuestionBank.{Profile, ProfileRecord, Question}
  alias Oli.Repo
  alias Oli.Resources.{Legacy, ResourceType}

  # --- fixtures -------------------------------------------------------------

  defp paragraph(text),
    do: %{
      "type" => "p",
      "id" => "p-#{System.unique_integer([:positive])}",
      "children" => [%{"text" => text}]
    }

  defp multiple_choice_model do
    %{
      "stem" => %{"id" => "stem", "content" => [paragraph("What is 2 + 2?")]},
      "choices" => [
        %{"id" => "choiceR", "content" => [paragraph("Four")]},
        %{"id" => "choiceW", "content" => [paragraph("Five")]}
      ],
      "authoring" => %{
        "parts" => [
          %{
            "id" => "1",
            "responses" => [
              %{
                "id" => "r1",
                "rule" => "input like {choiceR}",
                "score" => 1,
                "correct" => true,
                "feedback" => %{"id" => "f1", "content" => [paragraph("Correct.")]}
              },
              %{
                "id" => "r2",
                "rule" => "input like {.*}",
                "score" => 0,
                "feedback" => %{"id" => "f2", "content" => []}
              }
            ]
          }
        ]
      }
    }
  end

  defp unit_one_questions do
    Question.question_map()["questions"]
    |> Enum.filter(fn {_key, meta} -> meta["unit"] == 1 end)
    |> Enum.sort_by(&elem(&1, 0))
    |> Enum.take(12)
  end

  defp page_rev(title, opts \\ []) do
    insert(:revision,
      resource_type_id: ResourceType.get_id_by_type("page"),
      title: title,
      graded: Keyword.get(opts, :graded, false),
      duration_minutes: Keyword.get(opts, :duration)
    )
  end

  defp container_rev(title, children, opts \\ []) do
    insert(:revision,
      resource_type_id: ResourceType.get_id_by_type("container"),
      title: title,
      children: Enum.map(children, & &1.resource_id),
      intro_content: Keyword.get(opts, :intro_content)
    )
  end

  # Root > [Introduction to CHEM, Unit 1 (intro, Chapter 20 (2 pages), Chapter 21 (1 page),
  # checkpoint), Unit 2 (intro, checkpoint), Appendix A (chapter > page), Appendix B]
  defp create_section(_) do
    author = insert(:author)
    project = insert(:project, authors: [author])

    activities =
      Enum.map(unit_one_questions(), fn {key, _meta} ->
        insert(:revision,
          resource_type_id: ResourceType.get_id_by_type("activity"),
          title: key,
          content: multiple_choice_model(),
          legacy: %Legacy{id: key}
        )
      end)

    course_intro = page_rev("Introduction to CHEM 8C")
    u1_intro = page_rev("Introduction to Carboxylic Acids")
    lesson_a = page_rev("Acid Lesson A", duration: 12)
    lesson_b = page_rev("Acid Lesson B", graded: true)
    lesson_c = page_rev("Derivative Lesson C")
    u1_checkpoint = page_rev("Carboxylic Unit Checkpoint", graded: true)
    chapter_20 = container_rev("Carboxylic Acids and Nitriles (Ch. 20)", [lesson_a, lesson_b])
    chapter_21 = container_rev("Carboxylic Acid Derivatives (Ch. 21)", [lesson_c])

    unit_1 =
      container_rev(
        "Carboxylic Acids",
        [u1_intro, chapter_20, chapter_21, u1_checkpoint],
        intro_content: %{"children" => [paragraph("Acids are everywhere in biology.")]}
      )

    u2_intro = page_rev("Introduction to Amines")
    u2_lesson = page_rev("Amine Lesson")
    u2_checkpoint = page_rev("Amines Unit Checkpoint", graded: true)
    unit_2 = container_rev("Amines", [u2_intro, u2_lesson, u2_checkpoint])

    appendix_page = page_rev("Textbook Chapter 1 Page")
    appendix_chapter = container_rev("Textbook Chapter 1", [appendix_page])

    appendix_a =
      container_rev("Appendix A: Textbook Chapters Outside CHEM 8C", [appendix_chapter])

    preface = page_rev("Preface")
    appendix_b = container_rev("Appendix B: Textbook Preface and Appendices", [preface])

    root = container_rev("Root Container", [course_intro, unit_1, unit_2, appendix_a, appendix_b])

    all =
      activities ++
        [course_intro, u1_intro, lesson_a, lesson_b, lesson_c, u1_checkpoint, chapter_20] ++
        [chapter_21, unit_1, u2_intro, u2_lesson, u2_checkpoint, unit_2, appendix_page] ++
        [appendix_chapter, appendix_a, preface, appendix_b, root]

    Enum.each(all, fn rev ->
      insert(:project_resource, %{project_id: project.id, resource_id: rev.resource_id})
    end)

    publication = insert(:publication, %{project: project, root_resource_id: root.resource_id})

    Enum.each(all, fn rev ->
      insert(:published_resource, %{
        publication: publication,
        resource: rev.resource,
        revision: rev,
        author: author
      })
    end)

    section =
      insert(:section,
        base_project: project,
        title: "CHEM 8C",
        start_date: ~U[2023-10-30 20:00:00Z],
        analytics_version: :v2,
        open_and_free: true,
        lti_1p3_deployment: nil,
        lti_1p3_deployment_id: nil
      )

    {:ok, section} = Sections.create_section_resources(section, publication)
    {:ok, _} = Sections.rebuild_contained_pages(section)
    section = Oli.Delivery.Sections.PostProcessing.apply(section, :all)

    %{
      section: section,
      unit_1: unit_1,
      unit_2: unit_2,
      chapter_20: chapter_20,
      chapter_21: chapter_21,
      lesson_a: lesson_a,
      lesson_c: lesson_c,
      course_intro: course_intro,
      u1_intro: u1_intro,
      u1_checkpoint: u1_checkpoint,
      u2_intro: u2_intro,
      appendix_a: appendix_a,
      appendix_page: appendix_page,
      appendix_chapter: appendix_chapter
    }
  end

  defp enroll(%{user: user, section: section}) do
    Sections.enroll(user.id, section.id, [ContextRoles.get_role(:context_learner)])
    Sections.mark_section_visited_for_student(section, user)
    :ok
  end

  defp put_qb_enabled(enabled, opts \\ []) do
    previous = Application.get_env(:oli, Oli.QuestionBank, [])

    updated =
      if enabled do
        variants = Keyword.get(opts, :variants, false)
        previous |> Keyword.put(:enabled, true) |> Keyword.put(:variants, variants)
      else
        Keyword.put(previous, :enabled, false)
      end

    Application.put_env(:oli, Oli.QuestionBank, updated)
    on_exit(fn -> Application.put_env(:oli, Oli.QuestionBank, previous) end)
  end

  defp enable_question_bank(_) do
    put_qb_enabled(true)
    :ok
  end

  defp disable_question_bank(_) do
    put_qb_enabled(false)
    :ok
  end

  defp units_view(_) do
    previous = Application.get_env(:oli, :learn_default_view)
    Application.put_env(:oli, :learn_default_view, :units)

    on_exit(fn ->
      case previous do
        nil -> Application.delete_env(:oli, :learn_default_view)
        view -> Application.put_env(:oli, :learn_default_view, view)
      end
    end)

    :ok
  end

  # The student metrics arrive asynchronously; wait until they have been applied.
  defp wait_for(view, selector, tries \\ 40) do
    cond do
      has_element?(view, selector) ->
        :ok

      tries == 0 ->
        flunk("expected #{selector} in:\n#{render(view)}")

      true ->
        Process.sleep(50)
        wait_for(view, selector, tries - 1)
    end
  end

  defp learn(conn, section, params \\ []) do
    live(conn, ~p"/sections/#{section.slug}/learn?#{params}")
  end

  defp step_order(view) do
    view
    |> render()
    |> Floki.parse_document!()
    |> Floki.find("#learn-unit-breakdown [data-step]")
    |> Enum.map(&(&1 |> Floki.attribute("data-step") |> hd()))
  end

  # --- tests ----------------------------------------------------------------

  describe "default view" do
    setup [:user_conn, :create_section, :enroll, :disable_question_bank]

    test "the test environment keeps the gallery as the default", %{conn: conn, section: section} do
      assert Application.get_env(:oli, :learn_default_view) == :gallery

      {:ok, view, _html} = learn(conn, section)
      refute has_element?(view, "#learn-unit-banner")
    end

    test "with :learn_default_view :units the Learn page opens on the Units view", ctx do
      %{conn: conn, section: section} = ctx
      units_view(ctx)

      {:ok, view, _html} = learn(conn, section)
      assert has_element?(view, "#learn-unit-banner")
      assert has_element?(view, "#view_selector")
    end

    test "the Units view stays reachable when the default is gallery", %{
      conn: conn,
      section: section
    } do
      {:ok, view, _html} = learn(conn, section, selected_view: :units)
      assert has_element?(view, "#learn-unit-banner")
    end

    test "gallery and outline remain reachable from the Units view", ctx do
      %{conn: conn, section: section} = ctx
      units_view(ctx)

      {:ok, view, _html} = learn(conn, section, selected_view: :gallery)
      refute has_element?(view, "#learn-unit-banner")

      {:ok, view, _html} = learn(conn, section, selected_view: :outline)
      refute has_element?(view, "#learn-unit-banner")
    end

    test "the view selector patches to the other views", ctx do
      %{conn: conn, section: section} = ctx
      units_view(ctx)

      {:ok, view, _html} = learn(conn, section)
      render_hook(view, "change_selected_view", %{"selected_view" => "outline"})
      assert assert_patch(view) =~ "selected_view=outline"
      refute has_element?(view, "#learn-unit-banner")
    end
  end

  describe "units view" do
    setup [:user_conn, :create_section, :enroll, :units_view, :disable_question_bank]

    test "banner shows only the primary units, never appendices", ctx do
      %{conn: conn, section: section, unit_1: unit_1, unit_2: unit_2} = ctx
      {:ok, view, _html} = learn(conn, section)

      assert has_element?(view, "#learn-unit-banner button", "Carboxylic Acids")
      assert has_element?(view, "#learn-unit-banner button", "Amines")
      assert has_element?(view, "#learn-unit-tile-#{unit_1.resource_id}", "Unit 1")
      assert has_element?(view, "#learn-unit-tile-#{unit_2.resource_id}", "Unit 2")
      refute has_element?(view, "#learn-unit-banner", "Appendix")
    end

    test "defaults to the first unit with its breakdown directly below", ctx do
      %{conn: conn, section: section, unit_1: unit_1} = ctx
      {:ok, view, _html} = learn(conn, section)

      assert has_element?(
               view,
               "#learn-unit-tile-#{unit_1.resource_id}[aria-pressed='true']"
             )

      assert has_element?(view, "#learn-unit-breakdown h2", "Carboxylic Acids")
    end

    test "course introduction link appears in the header", %{
      conn: conn,
      section: section,
      course_intro: course_intro
    } do
      {:ok, view, _html} = learn(conn, section)
      assert has_element?(view, "#learn-course-intro", "Course Introduction")

      html = view |> element("#learn-course-intro") |> render()
      assert html =~ "/lesson/#{course_intro.slug}"
    end

    test "clicking a unit switches the breakdown and keeps the URL on ?unit=", ctx do
      %{conn: conn, section: section, unit_1: unit_1, unit_2: unit_2} = ctx
      {:ok, view, _html} = learn(conn, section)

      view |> element("#learn-unit-tile-#{unit_2.resource_id}") |> render_click()
      assert_patch(view, ~p"/sections/#{section.slug}/learn?#{%{unit: unit_2.resource_id}}")

      assert has_element?(view, "#learn-unit-tile-#{unit_2.resource_id}[aria-pressed='true']")
      assert has_element?(view, "#learn-unit-tile-#{unit_1.resource_id}[aria-pressed='false']")
      assert has_element?(view, "#learn-unit-breakdown h2", "Amines")
      refute has_element?(view, "#learn-unit-breakdown", "Acid Lesson A")
    end

    test "?unit= accepts a resource id or a 1-based numbering index", ctx do
      %{conn: conn, section: section, unit_2: unit_2} = ctx

      {:ok, view, _html} = learn(conn, section, unit: unit_2.resource_id)
      assert has_element?(view, "#learn-unit-breakdown h2", "Amines")

      {:ok, view, _html} = learn(conn, section, unit: 2)
      assert has_element?(view, "#learn-unit-breakdown h2", "Amines")
    end

    test "steps run Introduction, Chapters & Modules, Checkpoint (no Question Bank)", ctx do
      %{conn: conn, section: section} = ctx
      {:ok, view, _html} = learn(conn, section)

      assert step_order(view) == ["intro", "chapters", "checkpoint"]
      refute has_element?(view, "#learn-step-diagnostic")
      assert has_element?(view, "#learn-step-intro", "Introduction to Carboxylic Acids")
      assert has_element?(view, "#learn-step-intro", "Acids are everywhere in biology.")
      assert has_element?(view, "#learn-step-intro", "Step 1")
      assert has_element?(view, "#learn-step-chapters", "Step 2")
      assert has_element?(view, "#learn-step-checkpoint", "Step 3")
    end

    test "the intro and checkpoint CTAs open the lesson and return to this unit", ctx do
      %{conn: conn, section: section, u1_intro: u1_intro, u1_checkpoint: checkpoint} = ctx
      {:ok, view, _html} = learn(conn, section)

      intro_html = view |> element("#learn-intro-cta-#{u1_intro.resource_id}") |> render()
      assert intro_html =~ "/sections/#{section.slug}/lesson/#{u1_intro.slug}"
      assert intro_html =~ "request_path="
      assert intro_html =~ "target_resource_id%3D#{u1_intro.resource_id}"
      assert intro_html =~ "selected_view%3Dunits"

      assert has_element?(view, "#learn-step-checkpoint", "Carboxylic Unit Checkpoint")
      assert has_element?(view, "#learn-step-checkpoint", "Graded")

      assert view
             |> element("#learn-checkpoint-cta-#{checkpoint.resource_id}")
             |> render() =~ "/lesson/#{checkpoint.slug}"
    end

    test "modules start collapsed and expand and collapse on click", ctx do
      %{conn: conn, section: section, chapter_20: chapter_20, lesson_a: lesson_a} = ctx
      {:ok, view, _html} = learn(conn, section)

      assert has_element?(
               view,
               "#learn-module-#{chapter_20.resource_id}[data-expanded='false']",
               "2 lessons"
             )

      refute has_element?(view, "#learn-lesson-#{lesson_a.resource_id}")

      view |> element("#learn-module-#{chapter_20.resource_id} button") |> render_click()

      assert has_element?(view, "#learn-module-#{chapter_20.resource_id}[data-expanded='true']")
      assert has_element?(view, "#learn-lesson-#{lesson_a.resource_id}", "Acid Lesson A")
      assert has_element?(view, "#learn-lesson-#{lesson_a.resource_id}", "12 min")

      view |> element("#learn-module-#{chapter_20.resource_id} button") |> render_click()
      refute has_element?(view, "#learn-lesson-#{lesson_a.resource_id}")
    end

    test "target_resource_id selects the owning unit and expands the module", ctx do
      %{conn: conn, section: section, unit_2: unit_2, chapter_21: chapter_21, lesson_c: lesson_c} =
        ctx

      {:ok, view, _html} = learn(conn, section, target_resource_id: lesson_c.resource_id)

      assert has_element?(view, "#learn-module-#{chapter_21.resource_id}[data-expanded='true']")
      assert has_element?(view, "#learn-lesson-#{lesson_c.resource_id}")

      {:ok, view, _html} = learn(conn, section, target_resource_id: unit_2.resource_id)
      assert has_element?(view, "#learn-unit-tile-#{unit_2.resource_id}[aria-pressed='true']")

      {:ok, view, _html} = learn(conn, section, target_resource_id: chapter_21.resource_id)
      assert has_element?(view, "#learn-module-#{chapter_21.resource_id}[data-expanded='true']")
    end

    test "appendices stay collapsed until asked for", ctx do
      %{conn: conn, section: section, appendix_a: appendix_a, appendix_page: appendix_page} = ctx
      {:ok, view, _html} = learn(conn, section)

      assert has_element?(view, "#learn-appendices-toggle", "Textbook Reference & Appendices (2)")
      refute has_element?(view, "#learn-appendices-body")

      view |> element("#learn-appendices-toggle") |> render_click()
      assert has_element?(view, "#learn-appendices-body", "Appendix A")
      assert has_element?(view, "#learn-appendices-body", "Appendix B")
      assert has_element?(view, "#learn-module-#{appendix_a.resource_id}[data-expanded='false']")

      view |> element("#learn-module-#{appendix_a.resource_id} button") |> render_click()
      refute has_element?(view, "#learn-lesson-#{appendix_page.resource_id}")
      assert has_element?(view, "#learn-appendices-body", "Textbook Chapter 1")

      view |> element("#learn-appendices-toggle") |> render_click()
      refute has_element?(view, "#learn-appendices-body")
    end

    test "a target inside an appendix opens the appendices", ctx do
      %{conn: conn, section: section, appendix_page: appendix_page, appendix_chapter: chapter} =
        ctx

      {:ok, view, _html} = learn(conn, section, target_resource_id: appendix_page.resource_id)

      assert has_element?(view, "#learn-appendices-body")
      assert has_element?(view, "#learn-module-#{chapter.resource_id}[data-expanded='true']")
      assert has_element?(view, "#learn-lesson-#{appendix_page.resource_id}")
    end

    test "student progress shows once the metrics arrive", ctx do
      %{conn: conn, user: user, section: section, unit_1: unit_1, u1_intro: u1_intro} = ctx

      resource_access = Core.track_access(u1_intro.resource_id, section.id, user.id)
      {:ok, resource_access} = Core.update_resource_access(resource_access, %{progress: 1.0})

      insert(:resource_attempt, %{
        resource_access: resource_access,
        revision: u1_intro,
        lifecycle_state: :evaluated
      })

      {:ok, view, _html} = learn(conn, section)

      wait_for(view, "#learn-step-intro [data-status-badge='completed']")
      assert has_element?(view, "#learn-step-intro [data-status-badge]", "Completed")
      assert has_element?(view, "#learn-unit-tile-#{unit_1.resource_id}")
    end
  end

  describe "units view with the Question Bank on" do
    setup [:user_conn, :create_section, :enroll, :units_view, :enable_question_bank]

    test "Step 2 sits directly below the introduction, not started", ctx do
      %{conn: conn, section: section} = ctx
      {:ok, view, _html} = learn(conn, section)

      assert step_order(view) == ["intro", "diagnostic", "chapters", "checkpoint"]
      assert has_element?(view, "#learn-step-diagnostic", "Step 2")
      assert has_element?(view, "#learn-step-diagnostic", "10-question mini diagnostic")
      assert has_element?(view, "#learn-step-chapters", "Step 3")
      assert has_element?(view, "#learn-step-checkpoint", "Step 4")

      html = view |> element("#learn-diagnostic-cta") |> render()
      assert html =~ "Start Mini Practice Test"
      assert html =~ ~s(phx-click="open_unit_practice")
      refute html =~ "/question_bank"
    end

    test "viewing the page never creates a Question Bank row", %{
      conn: conn,
      user: user,
      section: section
    } do
      {:ok, _view, _html} = learn(conn, section)
      assert Repo.get_by(ProfileRecord, user_id: user.id, section_id: section.id) == nil
    end

    test "units with no mapped questions leave Step 2 out", ctx do
      %{conn: conn, section: section, unit_2: unit_2} = ctx
      {:ok, view, _html} = learn(conn, section, unit: unit_2.resource_id)

      assert step_order(view) == ["intro", "chapters", "checkpoint"]
      assert has_element?(view, "#learn-step-chapters", "Step 2")
    end

    test "the banner tile carries the diagnostic status", ctx do
      %{conn: conn, section: section, unit_1: unit_1, unit_2: unit_2} = ctx
      {:ok, view, _html} = learn(conn, section)

      assert has_element?(
               view,
               "#learn-unit-tile-#{unit_1.resource_id} [data-diagnostic-status='not_started']"
             )

      refute has_element?(view, "#learn-unit-tile-#{unit_2.resource_id} [data-diagnostic-status]")
    end

    test "in progress shows answered over total and a resume button", ctx do
      %{conn: conn, user: user, section: section} = ctx

      Repo.insert!(%ProfileRecord{
        user_id: user.id,
        section_id: section.id,
        data: Profile.to_map(Profile.new()),
        session: %{
          "units" => %{
            "1" => %{
              "unit" => "1",
              "phase" => "diagnostic",
              "queue" => ["a", "b", "c", "d", "e"],
              "pos" => 2,
              "right" => 1,
              "set_no" => 1,
              "recent" => [],
              "log" => []
            }
          },
          "last_unit" => "1"
        }
      })

      {:ok, view, _html} = learn(conn, section)

      assert has_element?(view, "#learn-step-diagnostic", "In progress · 2/5 answered")
      assert view |> element("#learn-diagnostic-cta") |> render() =~ "Resume Mini Practice Test"
    end

    test "completed shows the score, weak concepts and the DOT shortcut", ctx do
      %{conn: conn, user: user, section: section} = ctx

      [{_key, %{"concept" => weak}}, {_, %{"concept" => other}} | _] =
        unit_one_questions() |> Enum.uniq_by(fn {_k, meta} -> meta["concept"] end)

      now = DateTime.utc_now()

      event = fn concept, correct ->
        %{
          concept: concept,
          correct: correct,
          kind: nil,
          attempts: 1,
          hints_used: 0,
          seconds: nil,
          read_first: nil
        }
      end

      profile =
        Enum.reduce(1..5, Profile.new(), fn _, acc ->
          acc
          |> Profile.record_response(event.(weak, false), now)
          |> Profile.record_response(event.(other, true), now)
        end)
        |> Profile.set_diagnostic("1", 0.6)

      Repo.insert!(%ProfileRecord{
        user_id: user.id,
        section_id: section.id,
        data: Profile.to_map(profile),
        session: %{}
      })

      {:ok, view, _html} = learn(conn, section)

      assert has_element?(view, "#learn-step-diagnostic", "Diagnostic score: 60%")
      assert has_element?(view, "#learn-focus-concepts li")
      assert has_element?(view, "#learn-strong-concepts li")
      assert has_element?(view, "#learn-step-diagnostic", "How the rest of this unit goes")

      cta = view |> element("#learn-diagnostic-cta") |> render()
      assert cta =~ "Continue Adaptive Practice"
      assert cta =~ ~s(phx-click="open_unit_practice")

      dot = view |> element("#learn-diagnostic-dot") |> render()
      assert dot =~ "Ask DOT About Weak Spots"
      assert dot =~ "/sections/#{section.slug}/dot"
    end
  end

  describe "inline practice in Step 2" do
    setup [:user_conn, :create_section, :enroll, :units_view, :enable_question_bank]

    defp practice_record(user, section),
      do: Repo.get_by(ProfileRecord, user_id: user.id, section_id: section.id)

    test "the CTA opens practice inside Step 2 and Hide Practice closes it", ctx do
      %{conn: conn, user: user, section: section} = ctx
      {:ok, view, _html} = learn(conn, section)

      refute has_element?(view, "#unit-practice-1")

      view |> element("#learn-diagnostic-cta") |> render_click()

      assert has_element?(
               view,
               "#learn-step-diagnostic #unit-practice-1[data-practice-mode='student']"
             )

      assert has_element?(view, "#unit-practice-1-phase", "Unit diagnostic")
      assert render(view) =~ ~r/Question 1 of \d+/
      assert has_element?(view, "#learn-diagnostic-cta", "Hide Practice")
      assert %ProfileRecord{} = practice_record(user, section)

      view |> element("#learn-diagnostic-cta") |> render_click()

      refute has_element?(view, "#unit-practice-1")
      assert has_element?(view, "#learn-step-diagnostic[data-practice-open='false']")
    end

    test "answering keeps the Step 2 overview in sync", ctx do
      %{conn: conn, user: user, section: section} = ctx
      {:ok, view, _html} = learn(conn, section)

      view |> element("#learn-diagnostic-cta") |> render_click()
      view |> element("#unit-practice-1-choice-choiceR") |> render_click()

      # the parent re-read the snapshot: the diagnostic is now in progress, 1 answered
      assert render(view) =~ "1/"

      %ProfileRecord{session: %{"units" => %{"1" => session}}} = practice_record(user, section)
      assert session["pos"] == 1
      assert has_element?(view, "#learn-step-diagnostic", "In progress · 1/")
    end

    test "the Close practice button inside the card collapses Step 2 back to the overview", ctx do
      %{conn: conn, section: section} = ctx
      {:ok, view, _html} = learn(conn, section)

      view |> element("#learn-diagnostic-cta") |> render_click()
      view |> element("#unit-practice-1-close") |> render_click()

      refute has_element?(view, "#unit-practice-1")
      assert has_element?(view, "#learn-step-diagnostic", "Resume Mini Practice Test")
    end

    test "?practice=1 opens practice on load and switching units closes it", ctx do
      %{conn: conn, section: section, unit_1: unit_1, unit_2: unit_2} = ctx
      {:ok, view, _html} = learn(conn, section, unit: unit_1.resource_id, practice: 1)

      assert has_element?(view, "#learn-step-diagnostic #unit-practice-1")

      view |> element("#learn-unit-tile-#{unit_2.resource_id}") |> render_click()
      refute has_element?(view, "#unit-practice-1")

      view |> element("#learn-unit-tile-#{unit_1.resource_id}") |> render_click()
      refute has_element?(view, "#unit-practice-1")
      assert has_element?(view, "#learn-step-diagnostic[data-practice-open='false']")
    end

    test "?practice=1 on a unit without questions opens nothing", ctx do
      %{conn: conn, section: section, unit_2: unit_2} = ctx
      {:ok, view, _html} = learn(conn, section, unit: unit_2.resource_id, practice: 1)

      refute has_element?(view, "[id^='unit-practice-']")
    end

    test "answers a question cleanly when learning-type variants are enabled", ctx do
      %{conn: conn, user: user, section: section} = ctx
      put_qb_enabled(true, variants: true)

      {:ok, view, _html} = learn(conn, section)
      view |> element("#learn-diagnostic-cta") |> render_click()

      assert has_element?(view, "#unit-practice-1-phase", "Unit diagnostic")

      view
      |> element("#unit-practice-1 [id^='unit-practice-1-choice-']:first-of-type")
      |> render_click()

      assert %ProfileRecord{session: %{"units" => %{"1" => %{"pos" => 1}}}} =
               practice_record(user, section)

      assert has_element?(view, "#learn-step-diagnostic", "In progress · 1/")
    end
  end

  describe "units view with QUESTION_BANK_ENABLED=false" do
    setup [:user_conn, :create_section, :enroll, :units_view, :disable_question_bank]

    test "has no diagnostic step, no status dots and a clean step order", ctx do
      %{conn: conn, section: section} = ctx
      {:ok, view, _html} = learn(conn, section)

      assert step_order(view) == ["intro", "chapters", "checkpoint"]
      refute has_element?(view, "[data-diagnostic-status]")
      refute has_element?(view, "#learn-diagnostic-cta")
    end

    test "?practice=1 opens nothing", ctx do
      %{conn: conn, section: section} = ctx
      {:ok, view, _html} = learn(conn, section, practice: 1)

      refute has_element?(view, "[id^='unit-practice-']")
    end
  end
end
