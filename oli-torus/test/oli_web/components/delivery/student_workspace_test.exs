defmodule OliWeb.Components.Delivery.StudentWorkspaceTest do
  use ExUnit.Case, async: true

  import Phoenix.LiveViewTest

  alias OliWeb.Common.SessionContext
  alias OliWeb.Components.Delivery.StudentWorkspace
  alias OliWeb.Delivery.Student.WorkspaceData

  @now ~U[2026-11-30 12:00:00Z]

  defp ctx do
    %SessionContext{
      browser_timezone: "Etc/UTC",
      local_tz: "Etc/UTC",
      author: nil,
      user: nil,
      is_liveview: true
    }
  end

  defp assignment(id, end_date, score \\ nil) do
    %{
      id: id,
      title: "Quiz #{id}",
      numbering_index: id,
      slug: "quiz_#{id}",
      scheduling_type: :due_by,
      end_date: end_date,
      raw_avg_score: score
    }
  end

  describe "assignment_tracker/1" do
    test "renders the four buckets with counts and links each assignment" do
      grouped =
        WorkspaceData.group_assignments(
          [
            assignment(1, DateTime.add(@now, -2, :day)),
            assignment(2, DateTime.add(@now, 2, :day)),
            assignment(3, DateTime.add(@now, 30, :day)),
            assignment(4, DateTime.add(@now, -9, :day), %{score: 5.0, out_of: 10.0})
          ],
          @now
        )

      html =
        render_component(&StudentWorkspace.assignment_tracker/1, %{
          grouped: grouped,
          ctx: ctx(),
          lesson_href: fn slug -> "/lesson/#{slug}" end,
          assignments_href: "/assignments"
        })

      for group <- ~w(overdue due_soon upcoming completed) do
        assert html =~ ~s(id="tracker-group-#{group}")
      end

      for label <- ["Overdue", "Due Soon", "Upcoming", "Completed"] do
        assert html =~ label
      end

      assert html =~ ~s(id="tracker-item-1")
      assert html =~ ~s(href="/lesson/quiz_2")
      assert html =~ "Score 5 / 10"
    end

    test "shows friendly empty states and caps long buckets" do
      many =
        for id <- 1..5 do
          assignment(id, DateTime.add(@now, -id, :day))
        end

      html =
        render_component(&StudentWorkspace.assignment_tracker/1, %{
          grouped: WorkspaceData.group_assignments(many, @now),
          ctx: ctx(),
          lesson_href: fn slug -> "/lesson/#{slug}" end,
          assignments_href: "/assignments",
          max_items: 3
        })

      assert html =~ "+2 more"
      assert html =~ "Nothing due in the next 7 days."
      refute html =~ ~s(id="tracker-item-1")
    end
  end

  describe "unit_progress_cards/1" do
    @units [
      %{
        resource_id: 10,
        title: "Substitution Reactions",
        label: "Unit 1",
        numbering_index: 1,
        page_count: 6,
        progress: 40,
        mastery: 75
      },
      %{
        resource_id: 20,
        title: "Carbonyl Chemistry",
        label: "Unit 2",
        numbering_index: 2,
        page_count: 1,
        progress: 100,
        mastery: nil
      }
    ]

    test "renders a card per unit with progress, mastery and quick launch buttons" do
      html =
        render_component(&StudentWorkspace.unit_progress_cards/1, %{
          units: @units,
          learn_href: fn id -> "/learn?target_resource_id=#{id}" end,
          learn_all_href: "/learn",
          question_bank_href: "/question_bank"
        })

      assert html =~ ~s(id="unit-card-10")
      assert html =~ ~s(id="unit-card-20")
      assert html =~ "Substitution Reactions"
      assert html =~ ~s(href="/learn?target_resource_id=10")
      assert html =~ "Open unit"
      assert html =~ "Question Bank"
      assert html =~ ~s(href="/question_bank?unit=1")
      assert html =~ ~s(href="/question_bank?unit=2")
      assert html =~ "6 pages"
      assert html =~ "1 page"
      assert html =~ "Not started"
      assert html =~ "Done"
    end

    test "omits the Question Bank button when the feature is unavailable" do
      html =
        render_component(&StudentWorkspace.unit_progress_cards/1, %{
          units: @units,
          learn_href: fn id -> "/learn?target_resource_id=#{id}" end,
          learn_all_href: "/learn"
        })

      refute html =~ "Question Bank"
      assert html =~ "Open unit"
    end

    test "renders nothing when the course has no units" do
      html =
        render_component(&StudentWorkspace.unit_progress_cards/1, %{
          units: [],
          learn_href: fn id -> "/learn?target_resource_id=#{id}" end,
          learn_all_href: "/learn"
        })

      refute html =~ "home-unit-progress"
    end
  end

  describe "page_header/1" do
    test "renders the title as the page h1" do
      html =
        render_component(&StudentWorkspace.page_header/1, %{
          title: "Assignments",
          subtitle: "All of it"
        })

      assert html =~ ~r/<h1[^>]*>\s*Assignments\s*<\/h1>/
      assert html =~ "All of it"
    end
  end
end
