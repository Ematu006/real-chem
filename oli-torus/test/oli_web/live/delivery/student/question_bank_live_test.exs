defmodule OliWeb.Delivery.Student.QuestionBankLiveTest do
  # Not async: it switches the Question Bank on through application config.
  use ExUnit.Case, async: false
  use OliWeb.ConnCase

  import Phoenix.LiveViewTest
  import Oli.Factory

  alias Lti_1p3.Roles.ContextRoles
  alias Oli.Delivery.Sections
  alias Oli.QuestionBank.{Profile, ProfileRecord, Question, Strategy}
  alias Oli.Repo
  alias Oli.Resources.{Legacy, ResourceType}

  defp paragraph(text, marks \\ %{}) do
    %{
      "type" => "p",
      "id" => "p-#{System.unique_integer([:positive])}",
      "children" => [Map.merge(%{"text" => text}, marks)]
    }
  end

  # The multiple-choice shape question-banks/toruspack.py produces.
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
                "feedback" => %{
                  "id" => "f1",
                  "content" => [
                    paragraph("Correct.", %{"strong" => true}),
                    paragraph("Because 2 + 2 is four.")
                  ]
                }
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

  # Real keys from the generated question map, so the activities are recognised
  # as Question Bank questions for unit 1.
  defp unit_one_keys do
    Question.question_map()["questions"]
    |> Enum.filter(fn {_key, meta} -> meta["unit"] == 1 end)
    |> Enum.map(&elem(&1, 0))
    |> Enum.sort()
    |> Enum.take(12)
  end

  defp create_section_with_questions(_) do
    author = insert(:author)
    project = insert(:project, authors: [author])

    activities =
      Enum.map(unit_one_keys(), fn key ->
        insert(:revision,
          resource_type_id: ResourceType.get_id_by_type("activity"),
          title: key,
          content: multiple_choice_model(),
          legacy: %Legacy{id: key}
        )
      end)

    container =
      insert(:revision, %{
        resource_type_id: ResourceType.get_id_by_type("container"),
        children: [],
        title: "Root Container"
      })

    all_revisions = activities ++ [container]

    Enum.each(all_revisions, fn revision ->
      insert(:project_resource, %{project_id: project.id, resource_id: revision.resource_id})
    end)

    publication =
      insert(:publication, %{project: project, root_resource_id: container.resource_id})

    Enum.each(all_revisions, fn revision ->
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

    %{section: section}
  end

  defp enroll(%{user: user, section: section}) do
    Sections.enroll(user.id, section.id, [ContextRoles.get_role(:context_learner)])
    Sections.mark_section_visited_for_student(section, user)
    :ok
  end

  defp enable_question_bank(_) do
    previous = Application.get_env(:oli, Oli.QuestionBank, [])
    # The authored learning-type variants are off here so the tests below can
    # count the twelve seeded Canvas questions; one test turns them back on.
    Application.put_env(
      :oli,
      Oli.QuestionBank,
      previous |> Keyword.put(:enabled, true) |> Keyword.put(:variants, false)
    )

    on_exit(fn -> Application.put_env(:oli, Oli.QuestionBank, previous) end)
    :ok
  end

  # A stored profile whose unit-1 strategy is already chosen, so opening the
  # unit does not pick knobs at random and the feedback timing is known.
  defp seed_profile(user, section, explain_timing) do
    knobs = %{review_ratio: 0.25, difficulty_target: 0.7, explain_timing: explain_timing}

    profile = %{
      Profile.new()
      | strategy: %Strategy{current: knobs},
        unit_history: %{"1" => %{"knobs" => %{}}}
    }

    Repo.insert!(%ProfileRecord{
      user_id: user.id,
      section_id: section.id,
      data: Profile.to_map(profile),
      session: %{}
    })
  end

  defp open_unit_one(conn, section) do
    {:ok, view, _html} = live(conn, ~p"/sections/#{section.slug}/question_bank")
    view |> element("#qb-unit-1") |> render_click()
    view
  end

  # Records when it is asked for a recommendation, to prove render never asks.
  defmodule CountingAdvisor do
    @behaviour Oli.QuestionBank.Advisor

    @impl true
    def explain(_profile, _question, _result), do: {:ok, "a note"}

    @impl true
    def recommend(_profile, unit) do
      pid = Application.get_env(:oli, Oli.QuestionBank)[:test_pid]
      send(pid, {:recommend, unit})
      {:ok, "counting advisor says hello"}
    end
  end

  describe "when the Question Bank is switched off" do
    setup [:user_conn, :create_section_with_questions, :enroll]

    test "says it is not available", %{conn: conn, section: section} do
      {:ok, view, _html} = live(conn, ~p"/sections/#{section.slug}/question_bank")

      assert has_element?(view, "h1", "Question Bank")
      assert has_element?(view, "[role=alert]", "not available")
      refute has_element?(view, "#qb-unit-1")
    end
  end

  describe "instructor preview" do
    setup [:user_conn, :create_section_with_questions, :enroll, :enable_question_bank]

    test "explains the page and records nothing", %{conn: conn, user: user, section: section} do
      {:ok, view, _html} = live(conn, ~p"/sections/#{section.slug}/preview/question_bank")

      assert has_element?(view, "[role=status]", "personal to each student")
      refute has_element?(view, "#qb-unit-1")
      assert Repo.get_by(ProfileRecord, user_id: user.id) == nil
    end
  end

  describe "student" do
    setup [:user_conn, :create_section_with_questions, :enroll, :enable_question_bank]

    test "mounts with the sidebar params the nav link adds (handle_params)", %{
      conn: conn,
      section: section
    } do
      {:ok, view, _html} =
        live(conn, ~p"/sections/#{section.slug}/question_bank?sidebar_expanded=true")

      assert has_element?(view, "h1", "Question Bank")
    end

    test "?unit=n opens that unit directly, as the DOT practice links do", %{
      conn: conn,
      section: section
    } do
      {:ok, view, _html} = live(conn, ~p"/sections/#{section.slug}/question_bank?unit=1")

      assert render(view) =~ "Unit diagnostic"
      assert has_element?(view, "#qb-choice-choiceR")
    end

    test "?unit=n for an unknown unit or one without questions shows the picker", %{
      conn: conn,
      section: section
    } do
      for unit <- ["99", "7", "abc"] do
        {:ok, view, _html} = live(conn, ~p"/sections/#{section.slug}/question_bank?unit=#{unit}")

        assert has_element?(view, "#qb-unit-1", "Start")
        refute render(view) =~ "Unit diagnostic"
      end
    end

    test "?unit=n on the unit already open does not restart it", %{
      conn: conn,
      user: user,
      section: section
    } do
      # Known feedback timing: the knobs are otherwise picked at random.
      seed_profile(user, section, "immediate")
      {:ok, view, _html} = live(conn, ~p"/sections/#{section.slug}/question_bank?unit=1")
      view |> element("#qb-choice-choiceR") |> render_click()

      render_patch(view, ~p"/sections/#{section.slug}/question_bank?unit=1")

      assert render(view) =~ "Correct."
    end

    test "lists the unit that has questions", %{conn: conn, section: section} do
      {:ok, view, _html} = live(conn, ~p"/sections/#{section.slug}/question_bank")

      assert has_element?(view, "#qb-unit-1", "Start")
      assert render(view) =~ "12 questions"
    end

    test "with the learning-type variants on, the unit also offers them", %{
      conn: conn,
      section: section
    } do
      previous = Application.get_env(:oli, Oli.QuestionBank, [])
      Application.put_env(:oli, Oli.QuestionBank, Keyword.delete(previous, :variants))
      on_exit(fn -> Application.put_env(:oli, Oli.QuestionBank, previous) end)

      expected = 12 + length(Enum.filter(Question.variant_questions(), &(&1.unit == "1")))

      {:ok, view, _html} = live(conn, ~p"/sections/#{section.slug}/question_bank")

      assert has_element?(view, "#qb-unit-1", "Start")
      assert render(view) =~ "#{expected} questions"
    end

    test "picking a unit opens the diagnostic with math-aware keyed containers", %{
      conn: conn,
      section: section
    } do
      view = open_unit_one(conn, section)

      assert render(view) =~ "Unit diagnostic"
      assert has_element?(view, "[id^=qb-question-][phx-hook=EvaluateMathJaxExpressions]")
      assert has_element?(view, "#qb-choice-choiceR")
      assert has_element?(view, "#qb-profile", "Your learning profile")
    end

    test "with immediate feedback, the right answer is shown green", %{
      conn: conn,
      user: user,
      section: section
    } do
      seed_profile(user, section, "immediate")
      view = open_unit_one(conn, section)

      view |> element("#qb-choice-choiceR") |> render_click()

      assert has_element?(view, "[id^=qb-feedback-][phx-hook=EvaluateMathJaxExpressions]")
      html = render(view)
      assert html =~ "Correct."
      assert html =~ "Because 2 + 2 is four."
      assert html =~ "bg-green-600/20"
      refute html =~ "bg-red-600/20"
    end

    test "with immediate feedback, a wrong pick is red and the right answer green", %{
      conn: conn,
      user: user,
      section: section
    } do
      seed_profile(user, section, "immediate")
      view = open_unit_one(conn, section)

      view |> element("#qb-choice-choiceW") |> render_click()

      html = render(view)
      assert html =~ "Not quite."
      assert html =~ "bg-red-600/20"
      assert html =~ "bg-green-600/20"
    end

    test "with end-of-set feedback, no right or wrong colors are shown", %{
      conn: conn,
      user: user,
      section: section
    } do
      seed_profile(user, section, "end_of_set")
      view = open_unit_one(conn, section)

      view |> element("#qb-choice-choiceW") |> render_click()

      html = render(view)
      assert html =~ "Answer recorded"
      refute html =~ "Because 2 + 2 is four."
      refute html =~ "bg-green-600/20"
      refute html =~ "bg-red-600/20"
    end

    test "end-of-set feedback is revealed in the set summary", %{
      conn: conn,
      user: user,
      section: section
    } do
      seed_profile(user, section, "end_of_set")
      view = open_unit_one(conn, section)

      # Answer the whole 10-question diagnostic.
      Enum.each(1..10, fn _ ->
        view |> element("#qb-choice-choiceR") |> render_click()
        view |> element("#qb-next") |> render_click()
      end)

      assert has_element?(view, "[id^=qb-summary-][phx-hook=EvaluateMathJaxExpressions]")
      assert render(view) =~ "Because 2 + 2 is four."
    end

    test "the recommendation is computed on events, never during a re-render", %{
      conn: conn,
      user: user,
      section: section
    } do
      previous = Application.get_env(:oli, Oli.QuestionBank, [])

      Application.put_env(
        :oli,
        Oli.QuestionBank,
        previous |> Keyword.put(:advisor, CountingAdvisor) |> Keyword.put(:test_pid, self())
      )

      on_exit(fn -> Application.put_env(:oli, Oli.QuestionBank, previous) end)

      seed_profile(user, section, "immediate")
      view = open_unit_one(conn, section)

      # Opening the unit asked the advisor once.
      assert_received {:recommend, "1"}
      refute_received {:recommend, _}

      # Plain re-renders do not.
      render(view)
      render(view)
      refute_received {:recommend, _}

      # Answering changes the profile, so it asks again.
      view |> element("#qb-choice-choiceR") |> render_click()
      assert_received {:recommend, "1"}
      assert render(view) =~ "counting advisor"
    end

    test "back returns to the unit list", %{
      conn: conn,
      user: user,
      section: section
    } do
      seed_profile(user, section, "immediate")
      view = open_unit_one(conn, section)

      # Finish the diagnostic to reach the summary, where "Back to units" lives.
      Enum.each(1..10, fn _ ->
        view |> element("#qb-choice-choiceR") |> render_click()
        view |> element("#qb-next") |> render_click()
      end)

      view |> element("#qb-back") |> render_click()
      assert has_element?(view, "#qb-unit-1", "Continue")
    end
  end

  describe "learning profile card and live tailoring" do
    setup [:user_conn, :create_section_with_questions, :enroll, :enable_question_bank]

    test "shows the interactive learning profile on the unit list and inside a unit", %{
      conn: conn,
      section: section
    } do
      {:ok, view, _html} = live(conn, ~p"/sections/#{section.slug}/question_bank")

      assert has_element?(view, "#qb-learning-profile")
      assert has_element?(view, "#qb-learning-profile-customize", "Customize learning style")
      assert has_element?(view, "#qb-learning-profile-sources", "Quizzes: 0")

      view |> element("#qb-unit-1") |> render_click()
      assert has_element?(view, "#qb-learning-profile")
    end

    test "a student can pick their own learning style from the page", %{
      conn: conn,
      user: user,
      section: section
    } do
      {:ok, view, _html} = live(conn, ~p"/sections/#{section.slug}/question_bank")

      view |> element("#qb-learning-profile-customize") |> render_click()
      view |> element("#qb-learning-profile-pick-primary-worked_example") |> render_click()
      view |> element("#qb-learning-profile-save") |> render_click()

      assert has_element?(view, "#qb-learning-profile-mode", "Custom")
      assert has_element?(view, "#qb-learning-profile-primary", "Worked-Example Learner")

      learning = user.id |> Oli.QuestionBank.get_profile(section.id) |> Profile.learning()
      assert learning.override["primary"] == "worked_example"

      view |> element("#qb-learning-profile-reset") |> render_click()
      refute has_element?(view, "#qb-learning-profile-mode", "Custom")
      refute has_element?(view, "#qb-learning-profile-reset")
    end

    test "answers count toward the profile sources", %{conn: conn, user: user, section: section} do
      seed_profile(user, section, "immediate")
      view = open_unit_one(conn, section)

      view |> element("#qb-choice-choiceR") |> render_click()
      assert has_element?(view, "#qb-learning-profile-sources", "Quizzes: 1")
    end

    test "practice sets are 10 questions and tell the student when they are re-tailored", %{
      conn: conn,
      user: user,
      section: section
    } do
      seed_profile(user, section, "immediate")
      view = open_unit_one(conn, section)

      # Finish the 10-question diagnostic, missing everything, then start practice.
      Enum.each(1..10, fn _ ->
        view |> element("#qb-choice-choiceW") |> render_click()
        view |> element("#qb-next") |> render_click()
      end)

      view |> element("#qb-next-set") |> render_click()
      assert render(view) =~ "Question 1 of 10"
      refute has_element?(view, "#qb-learning-profile-tailoring")

      view |> element("#qb-choice-choiceW") |> render_click()

      assert has_element?(
               view,
               "#qb-learning-profile-tailoring",
               "Tailored next questions toward"
             )

      assert render(view) =~ "Question 1 of 10"
      view |> element("#qb-next") |> render_click()
      assert render(view) =~ "Question 2 of 10"
    end
  end
end
