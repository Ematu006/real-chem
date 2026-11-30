defmodule OliWeb.Components.Delivery.LearnUnitsTest do
  use ExUnit.Case, async: true

  import Phoenix.LiveViewTest

  alias Oli.QuestionBank.Profile
  alias Oli.Resources.ResourceType
  alias OliWeb.Components.Delivery.LearnUnits
  alias OliWeb.Delivery.Student.LearnUnitData

  defp page(id, title, opts \\ []) do
    %{
      "resource_id" => id,
      "title" => title,
      "slug" => "page_#{id}",
      "resource_type_id" => ResourceType.id_for_page(),
      "graded" => Keyword.get(opts, :graded, false),
      "completed" => Keyword.get(opts, :completed, false),
      "visited" => Keyword.get(opts, :visited, false),
      "duration_minutes" => Keyword.get(opts, :duration),
      "children" => []
    }
  end

  defp container(id, title, children, extra \\ %{}) do
    Map.merge(
      %{
        "resource_id" => id,
        "title" => title,
        "resource_type_id" => ResourceType.id_for_container(),
        "numbering" => %{"level" => 1, "index" => id},
        "children" => children
      },
      extra
    )
  end

  defp lesson_href, do: fn page -> "/lesson/#{page["slug"]}" end

  defp unit_one(extra \\ %{}) do
    container(
      1,
      "Carboxylic Acids",
      [
        page(11, "Introduction to Carboxylic Acids", visited: true),
        container(12, "Chapter 20", [
          page(13, "Lesson A", completed: true, duration: 12),
          page(14, "Lesson B", graded: true)
        ]),
        container(15, "Chapter 21", [container(16, "Nested Section", [page(17, "Deep Lesson")])]),
        page(18, "Unit 1 Unit Checkpoint", graded: true)
      ],
      extra
    )
  end

  defp qb(profile, session \\ %{}) do
    %{
      enabled?: true,
      questions_by_unit: %{"1" => Enum.map(["bank_a", "bank_b"], &%{concept: &1})},
      profile: profile,
      session: session
    }
  end

  defp render_breakdown(opts \\ []) do
    unit = Keyword.get(opts, :unit, unit_one())
    top = %{course_intro: nil, units: [unit], appendices: []}

    view =
      LearnUnitData.build_view(top, unit["resource_id"],
        progress: %{unit["resource_id"] => 0.18},
        qb: Keyword.get(opts, :qb, %{enabled?: false})
      )

    render_component(&LearnUnits.unit_breakdown/1, %{
      view: view,
      section_slug: "chem",
      section_id: 7,
      lesson_href: lesson_href(),
      due_date_for: Keyword.get(opts, :due_date_for),
      scores: Keyword.get(opts, :scores, %{}),
      expanded: Keyword.get(opts, :expanded, MapSet.new()),
      dot_href: "/sections/chem/dot"
    })
  end

  defp doc(html), do: Floki.parse_fragment!(html)

  defp text(html, selector) do
    html |> doc() |> Floki.find(selector) |> Floki.text() |> squish()
  end

  defp squish(string), do: string |> String.replace(~r/\s+/, " ") |> String.trim()

  defp present?(html, selector), do: html |> doc() |> Floki.find(selector) |> Enum.any?()

  describe "learn_header/1" do
    test "shows a subtle Course Introduction link only when there is one" do
      with_link =
        render_component(&LearnUnits.learn_header/1, %{
          course_intro_href: "/lesson/intro",
          actions: [%{__slot__: :actions, inner_block: fn _, _ -> "VIEW-SELECTOR" end}]
        })

      assert text(with_link, "h1") == "Learn"
      assert text(with_link, "#learn-course-intro") =~ "Course Introduction"
      assert with_link =~ "VIEW-SELECTOR"

      without = render_component(&LearnUnits.learn_header/1, %{})
      refute present?(without, "#learn-course-intro")
    end
  end

  describe "unit_banner/1" do
    defp tiles(count, status \\ nil) do
      for n <- 1..count do
        %{
          resource_id: n * 100,
          numbering_index: n,
          label: "Unit #{n}",
          title: "Title #{n}",
          progress: n * 10,
          diagnostic_status: status
        }
      end
    end

    test "renders one tile per unit with label, title, progress and click wiring" do
      html = render_component(&LearnUnits.unit_banner/1, %{tiles: tiles(7), selected_id: 200})

      assert present?(html, "nav#learn-unit-banner")
      assert html |> doc() |> Floki.find("#learn-unit-banner button") |> length() == 7
      assert html =~ "xl:grid-cols-7"

      tile = html |> doc() |> Floki.find("#learn-unit-tile-300")
      assert Floki.attribute(tile, "phx-click") == ["select_unit"]
      assert Floki.attribute(tile, "phx-value-unit_id") == ["300"]
      assert Floki.text(tile) =~ "Unit 3"
      assert Floki.text(tile) =~ "Title 3"
      assert Floki.text(tile) =~ "30%"
    end

    test "marks only the selected tile as pressed" do
      html = render_component(&LearnUnits.unit_banner/1, %{tiles: tiles(3), selected_id: 200})

      assert present?(html, "#learn-unit-tile-200[aria-pressed='true'][data-selected='true']")
      assert present?(html, "#learn-unit-tile-100[aria-pressed='false'][data-selected='false']")
      assert html |> doc() |> Floki.find("[aria-pressed='true']") |> length() == 1
    end

    test "falls back to a wrapping strip for more than seven units" do
      html = render_component(&LearnUnits.unit_banner/1, %{tiles: tiles(9), selected_id: 100})
      assert html =~ "flex-wrap"
      refute html =~ "xl:grid-cols-7"
    end

    test "shows the diagnostic status dot only when the Question Bank applies" do
      with_dot =
        render_component(&LearnUnits.unit_banner/1, %{
          tiles: tiles(2, :diagnostic_done),
          selected_id: 100
        })

      assert present?(with_dot, "[data-diagnostic-status='diagnostic_done']")

      without = render_component(&LearnUnits.unit_banner/1, %{tiles: tiles(2), selected_id: 100})
      refute present?(without, "[data-diagnostic-status]")
    end

    test "renders nothing without units" do
      refute present?(
               render_component(&LearnUnits.unit_banner/1, %{tiles: [], selected_id: nil}),
               "#learn-unit-banner"
             )
    end
  end

  describe "unit_breakdown/1 step order" do
    test "Introduction, Mini Practice Diagnostic, Chapters, Checkpoint in that order" do
      html = render_breakdown(qb: qb(Profile.new()))

      steps =
        html
        |> doc()
        |> Floki.find("[data-step]")
        |> Enum.map(&(&1 |> Floki.attribute("data-step") |> hd()))

      assert steps == ["intro", "diagnostic", "chapters", "checkpoint"]

      labels = html |> doc() |> Floki.find("[data-step] > p") |> Enum.map(&Floki.text/1)

      assert Enum.map(labels, &squish/1) == [
               "Step 1 · Introduction",
               "Step 2 · Mini Practice Diagnostic",
               "Step 3 · Chapters & Modules",
               "Step 4 · Unit Checkpoint"
             ]

      assert text(html, "#learn-unit-breakdown h2") == "Carboxylic Acids"
      assert text(html, "#learn-unit-progress-value") == "18%"
      assert present?(html, "#learn-ask-dot[href='/sections/chem/dot']")
    end

    test "omits the diagnostic cleanly and renumbers the remaining steps" do
      html = render_breakdown()

      refute present?(html, "#learn-step-diagnostic")

      labels =
        html
        |> doc()
        |> Floki.find("[data-step] > p")
        |> Enum.map(&(&1 |> Floki.text() |> squish()))

      assert labels == [
               "Step 1 · Introduction",
               "Step 2 · Chapters & Modules",
               "Step 3 · Unit Checkpoint"
             ]
    end
  end

  describe "step 1 introduction" do
    test "links the intro page, shows its status and the unit's orientation text" do
      unit =
        unit_one(%{
          "intro_content" => %{"children" => [%{"text" => "You will learn about acids."}]},
          "intro_video" => "https://example.com/v.mp4"
        })

      html = render_breakdown(unit: unit)

      assert text(html, "#learn-step-intro h3") =~ "Introduction to Carboxylic Acids"
      assert text(html, "#learn-step-intro") =~ "You will learn about acids."
      assert text(html, "#learn-step-intro [data-status-badge]") == "Visited"
      assert present?(html, "#learn-intro-cta-11[href='/lesson/page_11']")
      assert text(html, "#learn-intro-cta-11") =~ "Start introduction"
      assert present?(html, "#learn-intro-video-1[phx-click='play_video']")
    end
  end

  describe "step 2 mini practice diagnostic" do
    test "not started explains the test and opens practice inline" do
      html = render_breakdown(qb: qb(Profile.new()))

      assert text(html, "#learn-step-diagnostic h3") == "2-question mini diagnostic"
      assert text(html, "#learn-step-diagnostic") =~ "strengths and gaps"
      assert text(html, "#learn-diagnostic-cta") =~ "Start Mini Practice Test"
      assert present?(html, "#learn-diagnostic-cta[phx-click='open_unit_practice']")
      refute html =~ "/question_bank"
    end

    test "in progress shows answered over total and resumes" do
      session = %{"phase" => "diagnostic", "queue" => ["a", "b", "c", "d"], "pos" => 3}
      html = render_breakdown(qb: qb(Profile.new(), session))

      assert text(html, "#learn-step-diagnostic h3") =~ "In progress · 3/4 answered"
      assert present?(html, "#learn-step-diagnostic [role='progressbar'][aria-valuenow='3']")
      assert text(html, "#learn-diagnostic-cta") =~ "Resume Mini Practice Test"
      assert present?(html, "#learn-diagnostic-cta[phx-click='open_unit_practice']")
      refute html =~ "/question_bank"
    end

    test "completed shows the score, the unit outlook and both CTAs" do
      now = ~U[2026-11-30 12:00:00Z]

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
          |> Profile.record_response(event.("bank_a", false), now)
          |> Profile.record_response(event.("bank_b", true), now)
        end)
        |> Profile.set_diagnostic("1", 0.65)

      html = render_breakdown(qb: qb(profile))

      assert text(html, "#learn-step-diagnostic h3") == "Diagnostic score: 65%"
      assert text(html, "#learn-focus-concepts") =~ "A"
      assert text(html, "#learn-focus-concepts") =~ ~r/\d+%/
      assert text(html, "#learn-strong-concepts") =~ "B"
      assert text(html, "#learn-step-diagnostic") =~ "How the rest of this unit goes"
      assert text(html, "#learn-diagnostic-cta") =~ "Continue Adaptive Practice"
      assert present?(html, "#learn-diagnostic-cta[phx-click='open_unit_practice']")
      refute html =~ "/question_bank"
      assert text(html, "#learn-diagnostic-dot") =~ "Ask DOT About Weak Spots"
      assert present?(html, "#learn-diagnostic-dot[href='/sections/chem/dot']")
    end
  end

  describe "step 3 chapters and modules" do
    test "modules are collapsed by default with lesson and completed counts" do
      html = render_breakdown()

      card = html |> doc() |> Floki.find("#learn-module-12")
      assert Floki.attribute(card, "data-expanded") == ["false"]
      assert Floki.text(card) =~ "Chapter 20"
      assert Floki.text(card) =~ "2 lessons · 1 completed"
      assert present?(html, "#learn-module-12 button[phx-click='toggle_units_module']")
      assert present?(html, "#learn-module-12 [phx-value-module_id='12']")
      refute present?(html, "#learn-lesson-13")
    end

    test "an expanded module lists its lessons in order with status, graded pill and duration" do
      html = render_breakdown(expanded: MapSet.new([12]))

      assert present?(html, "#learn-module-12[data-expanded='true']")

      ids =
        html
        |> doc()
        |> Floki.find("#learn-module-12-lessons a")
        |> Enum.map(&(&1 |> Floki.attribute("id") |> hd()))

      assert ids == ["learn-lesson-13", "learn-lesson-14"]
      assert present?(html, "#learn-lesson-13[href='/lesson/page_13'][data-status='completed']")
      assert text(html, "#learn-lesson-13") =~ "12 min"
      assert text(html, "#learn-lesson-14") =~ "Graded"
    end

    test "nested sections recurse and expand independently" do
      collapsed = render_breakdown(expanded: MapSet.new([15]))
      assert present?(collapsed, "#learn-module-16[data-expanded='false']")
      refute present?(collapsed, "#learn-lesson-17")

      open = render_breakdown(expanded: MapSet.new([15, 16]))
      assert present?(open, "#learn-lesson-17[href='/lesson/page_17']")
    end
  end

  describe "step 4 unit checkpoint" do
    test "shows graded badge, due date and a launch button" do
      html = render_breakdown(due_date_for: fn _page -> "Fri, Dec 4, 2026" end)

      assert text(html, "#learn-step-checkpoint h3") == "Unit 1 Unit Checkpoint"
      assert text(html, "#learn-step-checkpoint") =~ "Graded"
      assert text(html, "#learn-checkpoint-due") == "Due Fri, Dec 4, 2026"
      assert present?(html, "#learn-checkpoint-cta-18[href='/lesson/page_18']")
      assert text(html, "#learn-checkpoint-cta-18") =~ "Start checkpoint"
    end

    test "shows the score once the student has one" do
      scores = %{18 => %{score: 9.0, out_of: 10.0}}
      html = render_breakdown(scores: scores)

      assert text(html, "#learn-checkpoint-score") == "Score 90%"
    end
  end

  describe "appendices_section/1" do
    defp appendices do
      [
        container(30, "Appendix A: Textbook Chapters", [container(31, "Ch 1", [page(32, "Page")])]),
        container(40, "Appendix B: Preface", [page(41, "Preface")])
      ]
    end

    test "is collapsed by default behind a single toggle" do
      html =
        render_component(&LearnUnits.appendices_section/1, %{
          appendices: appendices(),
          open?: false,
          expanded: MapSet.new(),
          lesson_href: lesson_href()
        })

      assert text(html, "#learn-appendices-toggle") =~ "Textbook Reference & Appendices (2)"
      assert present?(html, "#learn-appendices-toggle[phx-click='toggle_appendices']")
      refute present?(html, "#learn-appendices-body")
    end

    test "opens to expandable appendix cards" do
      html =
        render_component(&LearnUnits.appendices_section/1, %{
          appendices: appendices(),
          open?: true,
          expanded: MapSet.new([30]),
          lesson_href: lesson_href()
        })

      assert present?(html, "#learn-appendices-body #learn-module-30[data-expanded='true']")
      assert present?(html, "#learn-module-40[data-expanded='false']")
      assert present?(html, "#learn-module-31")
    end

    test "renders nothing when there are no appendices" do
      html =
        render_component(&LearnUnits.appendices_section/1, %{
          appendices: [],
          open?: false,
          expanded: MapSet.new(),
          lesson_href: lesson_href()
        })

      refute present?(html, "#learn-appendices")
    end
  end
end
