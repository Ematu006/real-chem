defmodule OliWeb.Delivery.Student.WorkspaceDataTest do
  use ExUnit.Case, async: true

  alias OliWeb.Delivery.Student.WorkspaceData

  @now ~U[2026-11-30 12:00:00Z]

  defp assignment(id, end_date, opts \\ []) do
    %{
      id: id,
      title: "Assignment #{id}",
      numbering_index: id,
      slug: "assignment_#{id}",
      scheduling_type: :due_by,
      end_date: end_date,
      raw_avg_score: Keyword.get(opts, :score)
    }
  end

  describe "tracker_group/2" do
    test "a scored assignment is completed even when its due date has passed" do
      past = DateTime.add(@now, -3, :day)

      assert :completed ==
               WorkspaceData.tracker_group(
                 assignment(1, past, score: %{score: 5.0, out_of: 10.0}),
                 @now
               )
    end

    test "an unfinished assignment past its end date is overdue" do
      assert :overdue ==
               WorkspaceData.tracker_group(assignment(1, DateTime.add(@now, -1, :hour)), @now)
    end

    test "an unfinished assignment due within seven days is due soon" do
      assert :due_soon ==
               WorkspaceData.tracker_group(assignment(1, DateTime.add(@now, 2, :day)), @now)

      assert :due_soon ==
               WorkspaceData.tracker_group(assignment(2, DateTime.add(@now, 7, :day)), @now)
    end

    test "an unfinished assignment due later than seven days, or undated, is upcoming" do
      assert :upcoming ==
               WorkspaceData.tracker_group(assignment(1, DateTime.add(@now, 8, :day)), @now)

      assert :upcoming == WorkspaceData.tracker_group(assignment(2, nil), @now)
    end
  end

  describe "group_assignments/2" do
    test "buckets assignments and orders each bucket by nearest deadline" do
      assignments = [
        assignment(1, DateTime.add(@now, 20, :day)),
        assignment(2, DateTime.add(@now, 3, :day)),
        assignment(3, DateTime.add(@now, -1, :day)),
        assignment(4, DateTime.add(@now, -5, :day)),
        assignment(5, DateTime.add(@now, 1, :day)),
        assignment(6, nil),
        assignment(7, DateTime.add(@now, -9, :day), score: %{score: 1.0, out_of: 2.0}),
        assignment(8, DateTime.add(@now, -2, :day), score: %{score: 2.0, out_of: 2.0})
      ]

      grouped = WorkspaceData.group_assignments(assignments, @now)

      assert Enum.map(grouped.overdue, & &1.id) == [4, 3]
      assert Enum.map(grouped.due_soon, & &1.id) == [5, 2]
      # undated assignments go last in the upcoming bucket
      assert Enum.map(grouped.upcoming, & &1.id) == [1, 6]
      # most recently due first
      assert Enum.map(grouped.completed, & &1.id) == [8, 7]

      assert WorkspaceData.group_counts(grouped) == %{
               overdue: 2,
               due_soon: 2,
               upcoming: 2,
               completed: 2
             }
    end

    test "always returns all four buckets" do
      assert %{overdue: [], due_soon: [], upcoming: [], completed: []} ==
               WorkspaceData.group_assignments([], @now)
    end
  end

  describe "percent helpers" do
    test "to_percent/1 clamps and rounds progress fractions" do
      assert WorkspaceData.to_percent(nil) == 0
      assert WorkspaceData.to_percent(0.0) == 0
      assert WorkspaceData.to_percent(0.456) == 46
      assert WorkspaceData.to_percent(1) == 100
      assert WorkspaceData.to_percent(1.7) == 100
      assert WorkspaceData.to_percent(Decimal.new("0.5")) == 50
    end

    test "mastery_percent/1 is nil until there is something to measure" do
      assert WorkspaceData.mastery_percent(nil) == nil
      assert WorkspaceData.mastery_percent(%{score: 0.0, out_of: 0.0}) == nil
      assert WorkspaceData.mastery_percent(%{score: 3.0, out_of: 4.0}) == 75
      assert WorkspaceData.mastery_percent(%{score: 9.0, out_of: 4.0}) == 100
    end
  end

  describe "question_bank_unit_href/2" do
    test "adds the unit number for CHEM 8C units 1-7" do
      assert WorkspaceData.question_bank_unit_href("/sections/s/question_bank", 3) ==
               "/sections/s/question_bank?unit=3"

      assert WorkspaceData.question_bank_unit_href(
               "/sections/s/question_bank?sidebar_expanded=true",
               7
             ) == "/sections/s/question_bank?sidebar_expanded=true&unit=7"
    end

    test "falls back to the plain URL when the unit number is unknown or out of range" do
      base = "/sections/s/question_bank"
      assert WorkspaceData.question_bank_unit_href(base, nil) == base
      assert WorkspaceData.question_bank_unit_href(base, 0) == base
      assert WorkspaceData.question_bank_unit_href(base, 8) == base
    end
  end

  describe "build_unit_summaries/4 appendices" do
    test "leaves appendix containers out of the unit cards" do
      units = [
        %{"resource_id" => 1, "title" => "Amines", "numbering" => %{"index" => 3, "level" => 1}},
        %{
          "resource_id" => 2,
          "title" => "Appendix A: Textbook Chapters Outside CHEM 8C",
          "numbering" => %{"index" => 8, "level" => 1}
        }
      ]

      assert [%{resource_id: 1}] = WorkspaceData.build_unit_summaries(units, %{}, %{}, nil)
    end
  end

  describe "build_unit_summaries/4" do
    test "builds one card summary per unit with progress, mastery and page count" do
      units = [
        %{
          "resource_id" => 10,
          "title" => "Unit One Title",
          "numbering" => %{"index" => 1, "level" => 1},
          "section_resource" => %{contained_page_count: 6}
        },
        %{
          "resource_id" => 20,
          "title" => "Unit Two Title",
          "numbering" => %{"index" => 2, "level" => 1}
        }
      ]

      summaries =
        WorkspaceData.build_unit_summaries(
          units,
          %{10 => 0.5},
          %{10 => %{score: 8.0, out_of: 10.0}},
          nil
        )

      assert [first, second] = summaries

      assert %{
               resource_id: 10,
               title: "Unit One Title",
               label: "Unit 1",
               page_count: 6,
               progress: 50,
               mastery: 80
             } = first

      assert %{
               resource_id: 20,
               label: "Unit 2",
               page_count: nil,
               progress: 0,
               mastery: nil
             } = second
    end
  end
end
