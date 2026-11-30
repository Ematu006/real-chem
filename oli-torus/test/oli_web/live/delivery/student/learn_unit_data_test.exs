defmodule OliWeb.Delivery.Student.LearnUnitDataTest do
  use ExUnit.Case, async: true

  alias Oli.QuestionBank.{Mastery, Profile}
  alias Oli.Resources.ResourceType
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
      "children" => []
    }
  end

  defp container(id, title, children, index \\ nil) do
    %{
      "resource_id" => id,
      "title" => title,
      "resource_type_id" => ResourceType.id_for_container(),
      "numbering" => %{"level" => 1, "index" => index},
      "children" => children
    }
  end

  defp hierarchy do
    unit_1 =
      container(
        10,
        "Carboxylic Acids",
        [
          page(11, "Introduction to Carboxylic Acids"),
          container(12, "Chapter 20", [
            page(13, "Lesson A", completed: true),
            page(14, "Lesson B")
          ]),
          container(15, "Chapter 21", [
            container(16, "Nested Section", [page(17, "Deep Lesson")])
          ]),
          page(18, "Extra Reading"),
          page(19, "Unit 1 Unit Checkpoint", graded: true)
        ],
        1
      )

    unit_2 =
      container(
        20,
        "Amines",
        [page(21, "Warm up"), page(22, "Amines Unit Checkpoint", graded: true)],
        2
      )

    appendix =
      container(30, "Appendix A: Textbook Chapters", [container(31, "Ch 1", [page(32, "P")])])

    %{
      "children" => [
        page(1, "Introduction to CHEM 8C"),
        unit_1,
        unit_2,
        appendix,
        container(40, "Appendix B: Preface", [page(41, "Preface")])
      ]
    }
  end

  describe "top_level/1" do
    test "keeps appendices out of the units and finds the course introduction" do
      top = LearnUnitData.top_level(hierarchy())

      assert Enum.map(top.units, & &1["resource_id"]) == [10, 20]
      assert Enum.map(top.appendices, & &1["resource_id"]) == [30, 40]
      assert top.course_intro["resource_id"] == 1
    end

    test "has no course intro when the root has no introduction page" do
      top = LearnUnitData.top_level(%{"children" => [page(1, "Welcome"), container(2, "U", [])]})
      assert top.course_intro == nil
      assert LearnUnitData.top_level(nil).units == []
    end
  end

  describe "locate/2" do
    setup do: %{top: LearnUnitData.top_level(hierarchy())}

    test "defaults to the first unit", %{top: top} do
      assert %{unit_id: 10, expanded: [], appendices_open?: false} =
               LearnUnitData.locate(top, %{})
    end

    test "selects by unit param, resource id or 1-based numbering index", %{top: top} do
      assert LearnUnitData.locate(top, %{"unit" => "20"}).unit_id == 20
      assert LearnUnitData.locate(top, %{"unit" => "2"}).unit_id == 20
      assert LearnUnitData.locate(top, %{"unit" => "999"}).unit_id == 10
      assert LearnUnitData.locate(top, %{"unit" => "nope"}).unit_id == 10
    end

    test "target_resource_id resolves a unit, module and nested page", %{top: top} do
      assert %{unit_id: 20, expanded: []} =
               LearnUnitData.locate(top, %{"target_resource_id" => "20"})

      assert %{unit_id: 10, expanded: [12]} =
               LearnUnitData.locate(top, %{"target_resource_id" => "12"})

      assert %{unit_id: 10, expanded: [12]} =
               LearnUnitData.locate(top, %{"target_resource_id" => "14"})

      assert %{unit_id: 10, expanded: [15, 16]} =
               LearnUnitData.locate(top, %{"target_resource_id" => "17"})
    end

    test "target wins over the unit param, and an appendix target opens the appendices", %{
      top: top
    } do
      assert LearnUnitData.locate(top, %{"target_resource_id" => "22", "unit" => "1"}).unit_id ==
               20

      assert %{unit_id: 10, expanded: [30, 31], appendices_open?: true} =
               LearnUnitData.locate(top, %{"target_resource_id" => "32"})
    end

    test "no units at all selects nothing" do
      top = LearnUnitData.top_level(%{"children" => [container(30, "Appendix A", [])]})
      assert LearnUnitData.locate(top, %{}).unit_id == nil
    end
  end

  describe "breakdown/1" do
    test "orders intro, modules and loose pages, checkpoint" do
      [unit_1, unit_2] = LearnUnitData.top_level(hierarchy()).units

      one = LearnUnitData.breakdown(unit_1)
      assert one.intro["resource_id"] == 11
      assert one.checkpoint["resource_id"] == 19

      assert Enum.map(one.items, fn {kind, node} -> {kind, node["resource_id"]} end) == [
               {:module, 12},
               {:module, 15},
               {:page, 18}
             ]

      # No page mentions an introduction, so the first ungraded page before any container leads
      two = LearnUnitData.breakdown(unit_2)
      assert two.intro["resource_id"] == 21
      assert two.checkpoint["resource_id"] == 22
      assert two.items == []
    end

    test "a unit with nothing special has no intro or checkpoint" do
      breakdown = LearnUnitData.breakdown(container(1, "U", [container(2, "M", [page(3, "P")])]))
      assert breakdown.intro == nil
      assert breakdown.checkpoint == nil
      assert [{:module, _}] = breakdown.items
    end
  end

  describe "counts and statuses" do
    test "page_counts/1 recurses through nested sections" do
      [unit_1 | _] = LearnUnitData.top_level(hierarchy()).units
      assert LearnUnitData.page_counts(unit_1) == {6, 1}
      assert LearnUnitData.completion_percent(unit_1) == 17
      assert LearnUnitData.page_counts(page(1, "x", completed: true)) == {1, 1}
    end

    test "page_status/1" do
      assert LearnUnitData.page_status(page(1, "a", completed: true)) == :completed
      assert LearnUnitData.page_status(page(1, "a", visited: true)) == :visited
      assert LearnUnitData.page_status(page(1, "a")) == :not_started
    end

    test "score_percent/2" do
      assert LearnUnitData.score_percent(page(5, "a"), %{5 => %{score: 4.0, out_of: 5.0}}) == 80
      assert LearnUnitData.score_percent(page(5, "a"), %{}) == nil
    end

    test "intro_text/1 flattens and truncates rich content" do
      node = %{
        "intro_content" => %{
          "children" => [
            %{"type" => "p", "children" => [%{"text" => "Hello"}, %{"text" => "world"}]}
          ]
        }
      }

      assert LearnUnitData.intro_text(node) == "Hello world"
      assert LearnUnitData.intro_text(%{}) == nil

      long = %{"intro_content" => %{"children" => [%{"text" => String.duplicate("a", 500)}]}}
      assert String.length(LearnUnitData.intro_text(long)) == 221
    end
  end

  describe "diagnostic_plan/2" do
    defp questions(concepts), do: Enum.map(concepts, &%{concept: &1})

    defp qb(profile \\ Profile.new(), session \\ %{}, concepts \\ ["bank_a", "bank_b", "bank_c"]) do
      %{
        enabled?: true,
        questions_by_unit: %{"1" => questions(concepts)},
        profile: profile,
        session: session
      }
    end

    defp event(concept, correct) do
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

    defp answered(profile, concept, right, wrong) do
      now = ~U[2026-11-30 12:00:00Z]

      events =
        List.duplicate(true, right) ++ List.duplicate(false, wrong)

      Enum.reduce(events, profile, fn correct, acc ->
        Profile.record_response(acc, event(concept, correct), now)
      end)
    end

    test "is omitted when the Question Bank is off or the unit has no questions" do
      assert LearnUnitData.diagnostic_plan(1, %{enabled?: false}) == nil
      assert LearnUnitData.diagnostic_plan(2, qb()) == nil
      assert LearnUnitData.diagnostic_plan(nil, qb()) == nil
    end

    test "not started shows min(10, question count)" do
      assert %{state: :not_started, diagnostic_size: 3, question_count: 3} =
               LearnUnitData.diagnostic_plan(1, qb())

      many = qb(Profile.new(), %{}, Enum.map(1..14, &"bank_#{&1}"))
      assert %{diagnostic_size: 10, question_count: 14} = LearnUnitData.diagnostic_plan(1, many)
    end

    test "in progress reports answered over total" do
      session = %{"phase" => "diagnostic", "queue" => ["a", "b", "c", "d"], "pos" => 1}

      assert %{state: :in_progress, answered: 1, total: 4} =
               LearnUnitData.diagnostic_plan(1, qb(Profile.new(), session))
    end

    test "completed lists the weakest and strongest concepts of this unit only" do
      profile =
        Profile.new()
        |> answered("bank_a", 0, 5)
        |> answered("bank_b", 6, 0)
        |> answered("bank_other_unit", 0, 5)
        |> Profile.set_diagnostic("1", 0.6)

      plan = LearnUnitData.diagnostic_plan(1, qb(profile))

      assert %{state: :completed, score_pct: 60, rechecked?: false} = plan
      assert Enum.map(plan.focus, & &1.concept) == ["bank_a"]
      assert Enum.map(plan.strong, & &1.concept) == ["bank_b"]
      assert hd(plan.focus).label == "A"
      assert hd(plan.focus).mastery_pct < 30
      assert hd(plan.strong).mastery_pct >= 70
    end

    test "completed with a re-check carries the checkpoint score and gain" do
      profile =
        Profile.new()
        |> Profile.begin_unit("1")
        |> Profile.set_diagnostic("1", 0.4)
        |> Profile.finish_unit("1", 0.9)

      assert %{rechecked?: true, score_pct: 40, recheck_pct: 90, gain_pct: 50} =
               LearnUnitData.diagnostic_plan(1, qb(profile))
    end

    test "diagnostic_status/2 feeds the banner dot" do
      unit = container(10, "U", [], 1)
      assert LearnUnitData.diagnostic_status(unit, qb()) == :not_started

      done = Profile.set_diagnostic(Profile.new(), "1", 0.5)
      assert LearnUnitData.diagnostic_status(unit, qb(done)) == :diagnostic_done
      assert LearnUnitData.diagnostic_status(container(20, "U2", [], 2), qb()) == nil
      assert LearnUnitData.diagnostic_status(unit, %{enabled?: false}) == nil
    end

    test "mastery structs are what the outlook reads" do
      assert %Mastery{} = Mastery.new()
    end
  end

  describe "build_view/3" do
    test "assembles tiles, the selected breakdown and the appendices" do
      top = LearnUnitData.top_level(hierarchy())

      view =
        LearnUnitData.build_view(top, 10,
          customizations: nil,
          progress: %{10 => 0.18, 20 => 1.0},
          qb: qb()
        )

      assert [%{label: "Unit 1", progress: 18}, %{label: "Unit 2", progress: 100}] = view.tiles
      assert view.selected["resource_id"] == 10
      assert view.selected_tile.resource_id == 10
      assert view.plan.state == :not_started
      assert length(view.appendices) == 2
      assert view.course_intro["resource_id"] == 1
    end
  end
end
