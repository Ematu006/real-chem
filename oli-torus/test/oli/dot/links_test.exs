defmodule Oli.Dot.LinksTest do
  # Switches the Question Bank flag, which is global application config.
  use ExUnit.Case, async: false

  alias Oli.Dot.{Links, StudentProfile}

  @section %{slug: "chem"}

  @catalog %{
    units: [
      %{
        number: "2",
        title: "Unit 2: Alpha Carbon Chemistry",
        href: "/sections/chem/learn?target_resource_id=11",
        pages: []
      }
    ],
    pages: [
      %{
        title: "Aldol Reactions",
        unit: "Unit 2: Alpha Carbon Chemistry",
        href: "/sections/chem/lesson/aldol"
      },
      %{
        title: "Enols and Enolates",
        unit: "Unit 2: Alpha Carbon Chemistry",
        href: "/sections/chem/lesson/enols"
      }
    ]
  }

  setup do
    previous = Application.get_env(:oli, Oli.QuestionBank)
    Application.put_env(:oli, Oli.QuestionBank, enabled: true)

    on_exit(fn ->
      case previous do
        nil -> Application.delete_env(:oli, Oli.QuestionBank)
        value -> Application.put_env(:oli, Oli.QuestionBank, value)
      end
    end)
  end

  defp weak_profile do
    %StudentProfile{
      user_id: 1,
      source: :question_bank,
      answered: 9,
      struggling: [
        %{
          topic: "bank_aldol",
          label: "aldol",
          unit: "2",
          unit_title: "Alpha Carbon Chemistry",
          mastery: 0.3,
          seen: 5,
          missed: []
        }
      ]
    }
  end

  defp suggest(message, profile \\ %StudentProfile{}) do
    Links.suggest(@section, profile, message, catalog: @catalog)
  end

  describe "intent/1" do
    test "separates progress questions, practice requests and topics" do
      assert Links.intent("Where am I weak?") == :progress
      assert Links.intent("what are my weaknesses") == :progress
      assert Links.intent("How do I learn best?") == :progress
      assert Links.intent("What should I study next?") == :progress
      assert Links.intent("give me a new problem") == :practice
      assert Links.intent("help with aldol reactions") == :topic
      assert Links.intent(nil) == :topic
    end
  end

  describe "topic messages" do
    test "link matching course pages and Question Bank problems" do
      suggestion = suggest("help me with aldol reactions")

      assert suggestion.intent == :topic

      assert [%{"title" => "Aldol Reactions", "href" => "/sections/chem/lesson/aldol"}] =
               suggestion.pages

      assert [_ | _] = suggestion.practice

      assert Enum.all?(
               suggestion.practice,
               &(&1["href"] =~ ~r{^/sections/chem/question_bank\?unit=\d$})
             )
    end

    test "every href is a relative path inside the section" do
      suggestion = suggest("aldol enols amine")

      for %{"href" => href} <- suggestion.pages ++ suggestion.practice do
        assert String.starts_with?(href, "/sections/chem/")
      end
    end

    test "a topic with no match gives no links" do
      suggestion = suggest("tell me a joke")

      assert suggestion.pages == []
      assert suggestion.practice == []
      assert Links.blocks(suggestion) == []
    end

    test "without the Question Bank there are no practice links, only course pages" do
      Application.put_env(:oli, Oli.QuestionBank, enabled: false)

      suggestion = suggest("aldol reactions")

      assert [%{"title" => "Aldol Reactions"}] = suggestion.pages
      assert suggestion.practice == []
    end

    test "practice links can be limited to questions present in the section" do
      suggestion =
        Links.suggest(@section, %StudentProfile{}, "aldol",
          catalog: @catalog,
          available: MapSet.new(["qb:bank_aldol:not-in-this-section"])
        )

      assert suggestion.practice == []
    end

    test "a missing section or catalog never raises" do
      assert %{pages: [], practice: [_ | _]} =
               Links.suggest(nil, %StudentProfile{}, "aldol", catalog: @catalog)
    end
  end

  describe "progress questions" do
    test "link the student's weakest concepts: a course page and practice problems" do
      suggestion = suggest("Where am I weak?", weak_profile())

      assert suggestion.intent == :progress
      assert [%{"href" => "/sections/chem/lesson/aldol"}] = suggestion.pages

      assert [_, _] = suggestion.practice
      assert Enum.all?(suggestion.practice, &(&1["unit"] == "Unit 2: Alpha Carbon Chemistry"))

      assert Enum.all?(
               suggestion.practice,
               &(&1["href"] == "/sections/chem/question_bank?unit=2")
             )
    end

    test "prefer the questions the student missed" do
      last = "bank_aldol" |> Oli.Dot.QuestionSearch.for_concept(limit: 5) |> List.last()

      profile = weak_profile()

      entry =
        Map.put(hd(profile.struggling), :missed, [%{title: last.title, question_id: last.id}])

      suggestion = suggest("what should I study?", %{profile | struggling: [entry]})

      assert last.title in Enum.map(suggestion.practice, & &1["title"])
    end

    test "a student with no history is pointed at the diagnostic" do
      profile = %StudentProfile{source: :question_bank, answered: 0}
      suggestion = suggest("Where am I weak?", profile)

      assert suggestion.pages == []

      assert [%{"title" => "Start a Question Bank unit diagnostic", "href" => href}] =
               suggestion.practice

      assert href == "/sections/chem/question_bank"
    end

    test "a practice request with no topic falls back to the weak concepts" do
      suggestion = suggest("give me practice problems", weak_profile())

      assert suggestion.intent == :practice
      assert [%{"href" => "/sections/chem/lesson/aldol"}] = suggestion.pages
      assert [_ | _] = suggestion.practice
    end

    test "a practice request that names a topic uses the topic" do
      suggestion = suggest("practice enols", weak_profile())

      assert suggestion.intent == :practice
      assert [%{"title" => "Enols and Enolates"}] = suggestion.pages
    end

    test "falls back to the unit overview when no page matches a weak concept" do
      profile = weak_profile()
      entry = %{topic: "bank_x", label: "zzz", unit: "2", missed: []}
      suggestion = suggest("where am I weak", %{profile | struggling: [entry]})

      assert [
               %{"title" => "Unit 2: Alpha Carbon Chemistry", "unit" => "Unit overview"} =
                 overview
             ] =
               suggestion.pages

      assert overview["href"] == "/sections/chem/learn?target_resource_id=11"
    end
  end

  describe "blocks/1 and markdown" do
    test "build problem_links blocks the chat already renders" do
      suggestion = suggest("aldol reactions")

      assert [
               %{"type" => "problem_links", "kind" => "course_pages", "items" => pages},
               %{"type" => "problem_links", "kind" => "practice", "items" => practice}
             ] = Links.blocks(suggestion)

      assert [%{"title" => _, "unit" => _, "href" => "/sections/chem/lesson/aldol"}] = pages
      assert [_ | _] = practice
    end

    test "markdown links drop brackets from titles" do
      assert Links.markdown_link("Aldol [part 1]", "/sections/chem/lesson/aldol") ==
               "[Aldol part 1](/sections/chem/lesson/aldol)"
    end

    test "markdown_list and hrefs" do
      suggestion = suggest("aldol reactions")

      assert Links.markdown_list(suggestion.pages) ==
               "- [Aldol Reactions](/sections/chem/lesson/aldol)"

      assert "/sections/chem/lesson/aldol" in Links.hrefs(suggestion)
    end
  end
end
