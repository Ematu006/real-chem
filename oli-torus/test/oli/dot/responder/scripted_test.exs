defmodule Oli.Dot.Responder.ScriptedTest do
  use ExUnit.Case, async: true

  alias Oli.Dot.Responder.Scripted
  alias Oli.Dot.StudentProfile

  defp profile(struggling \\ nil, style \\ ["visual"]) do
    struggling =
      struggling ||
        [
          %{
            topic: "periodic_table",
            label: "Periodic Trends",
            missed: [
              %{title: "Ranking ionization energy", unit: "Periodic Trends", href: "/learn"},
              %{title: "Atomic radius", unit: "Periodic Trends", href: "/learn"}
            ]
          }
        ]

    %StudentProfile{
      user_id: 1,
      cluster_key: "test",
      learning_style: style,
      struggling: struggling
    }
  end

  defp context(overrides \\ %{}) do
    Map.merge(
      %{
        profile: profile(),
        section_slug: "chem",
        has_image: false,
        last_topic: nil,
        last_level: nil
      },
      overrides
    )
  end

  describe "topic matching" do
    test "matches each scripted topic by keyword" do
      cases = [
        {"Why does atomic radius change across a period?", "periodic_table"},
        {"help with a limiting reagent problem", "stoichiometry"},
        {"how do I balance this equation", "balancing"},
        {"what is Boyle's law", "gas_laws"},
        {"is this SN1 or SN2", "mechanism"}
      ]

      for {message, topic} <- cases do
        assert {:ok, %{topic: ^topic}} = Scripted.respond(message, context())
      end
    end

    test "greets and falls back" do
      assert {:ok, %{topic: "greeting"}} = Scripted.respond("hello", context())

      assert {:ok, %{topic: "general", hint_level: 1}} =
               Scripted.respond("tell me a joke", context())
    end

    test "an attached image is treated as a mechanism question" do
      assert {:ok, %{topic: "image", text: text}} =
               Scripted.respond("", context(%{has_image: true}))

      assert text =~ "image"
    end
  end

  describe "socratic hint ladder" do
    test "starts with guiding questions, no full answer" do
      assert {:ok, %{hint_level: 1, text: text}} =
               Scripted.respond("explain periodic trends", context())

      assert text =~ "predict"
      refute text =~ "Worked example"
    end

    test "advances while the student stays on the same topic" do
      assert {:ok, %{hint_level: 2}} =
               Scripted.respond(
                 "explain periodic trends",
                 context(%{last_topic: "periodic_table", last_level: 1})
               )

      assert {:ok, %{hint_level: 3, text: text}} =
               Scripted.respond(
                 "explain periodic trends",
                 context(%{last_topic: "periodic_table", last_level: 2})
               )

      assert text =~ "Worked example"
    end

    test "never goes past the full-steps rung" do
      assert {:ok, %{hint_level: 3}} =
               Scripted.respond(
                 "periodic trends again",
                 context(%{last_topic: "periodic_table", last_level: 3})
               )
    end

    test "jumps straight to full steps when asked" do
      assert {:ok, %{hint_level: 3}} =
               Scripted.respond("just show me the full steps for stoichiometry", context())
    end

    test "a vague follow-up continues the previous topic" do
      assert {:ok, %{topic: "gas_laws", hint_level: 2}} =
               Scripted.respond("I'm stuck", context(%{last_topic: "gas_laws", last_level: 1}))
    end
  end

  describe "profile awareness" do
    test "names missed problems and links back to RealChem on a weak topic" do
      assert {:ok, %{text: text, blocks: blocks}} =
               Scripted.respond("explain periodic trends", context())

      assert text =~ "missed 2 Periodic Trends problems"

      assert [%{"type" => "problem_links", "items" => [first, _]}] = blocks
      assert first["title"] == "Ranking ionization energy"
      assert first["href"] == "/learn"
    end

    test "adds a generated practice problem on the full-steps rung for a weak topic" do
      assert {:ok, %{blocks: blocks}} =
               Scripted.respond("show me the full steps for periodic trends", context())

      assert Enum.any?(blocks, &(&1["type"] == "practice_problem"))
    end

    test "no links or intro for a topic the student is not struggling with" do
      assert {:ok, %{text: text, blocks: blocks}} =
               Scripted.respond("help me balance an equation", context())

      refute text =~ "I noticed"
      assert blocks == []
    end

    test "visual learners get a sketching tip on early rungs only" do
      assert {:ok, %{text: early}} = Scripted.respond("periodic trends", context())
      assert early =~ "Visual tip"

      assert {:ok, %{text: full}} =
               Scripted.respond("show me the full steps for periodic trends", context())

      refute full =~ "Visual tip"

      no_visual = context(%{profile: profile(nil, ["worked_examples"])})
      assert {:ok, %{text: text}} = Scripted.respond("periodic trends", no_visual)
      refute text =~ "Visual tip"
    end

    test "an image question reuses the student's mechanism weak spot" do
      mech = [
        %{
          topic: "mechanism",
          label: "Reaction Mechanisms",
          missed: [%{title: "SN1 versus SN2", unit: "Organic", href: "/learn"}]
        }
      ]

      assert {:ok, %{blocks: [%{"type" => "problem_links"}]}} =
               Scripted.respond("", context(%{has_image: true, profile: profile(mech)}))
    end
  end

  describe "practice requests" do
    test "returns a generated problem for the matched topic" do
      assert {:ok, %{topic: "gas_laws", blocks: blocks}} =
               Scripted.respond("give me a new gas law practice problem", context())

      assert [%{"type" => "practice_problem", "prompt" => prompt, "answer" => answer}] = blocks
      assert prompt =~ "6.00 L"
      assert answer =~ "3.00 L"
    end

    test "uses the previous topic when none is named" do
      assert {:ok, %{topic: "stoichiometry", blocks: blocks}} =
               Scripted.respond(
                 "give me another problem",
                 context(%{last_topic: "stoichiometry", last_level: 2})
               )

      assert Enum.any?(blocks, &(&1["type"] == "practice_problem"))
    end
  end

  defp qb_profile(overrides \\ %{}) do
    struct(
      StudentProfile,
      Map.merge(
        %{
          user_id: 1,
          source: :question_bank,
          answered: 12,
          cluster_key: "fast-independent-balanced",
          learning_style: ["fast_paced", "worked_examples"],
          style_notes: [
            "You tend to answer quickly.",
            "You lean on hints, so worked examples suit you."
          ],
          struggling: [
            %{
              topic: "bank_aldol",
              label: "aldol",
              unit: "2",
              unit_title: "Alpha Carbon Chemistry",
              mastery: 0.31,
              seen: 6,
              missed: [
                %{
                  title: "Aldol condensation after dehydration",
                  unit: "Unit 2: Alpha Carbon Chemistry",
                  href: "/sections/chem/question_bank?unit=2",
                  concept: "bank_aldol",
                  question_id: "qb:bank_condensation_mech:aldol-condensation-after-dehydration"
                }
              ]
            }
          ],
          strengths: [%{topic: "bank_nitriles", label: "nitriles", mastery: 0.9}],
          units: [
            %{
              unit: "2",
              title: "Alpha Carbon Chemistry",
              answered: 12,
              correct: 4,
              accuracy: 0.33
            }
          ]
        },
        overrides
      )
    )
  end

  defp suggestion do
    %{
      intent: :topic,
      pages: [
        %{
          "title" => "Aldol Reactions",
          "unit" => "Unit 2: Alpha Carbon Chemistry",
          "href" => "/sections/chem/lesson/aldol"
        }
      ],
      practice: [
        %{
          "title" => "Aldol condensation after dehydration",
          "unit" => "Unit 2: Alpha Carbon Chemistry",
          "href" => "/sections/chem/question_bank?unit=2"
        }
      ]
    }
  end

  describe "Question Bank profile and course links" do
    test "explains weaknesses and learning style from the student's real history" do
      ctx = context(%{profile: qb_profile(), suggestion: suggestion()})

      assert {:ok, %{topic: "progress", text: text, blocks: blocks, hint_level: 1}} =
               Scripted.respond("Where am I weak and how do I learn?", ctx)

      assert text =~ "12 answers"
      assert text =~ "**aldol** (Alpha Carbon Chemistry): about 31% mastery over 6 tries"
      assert text =~ ~s|Still missing: "Aldol condensation after dehydration"|
      assert text =~ "You are solid on nitriles."
      assert text =~ "You tend to answer quickly."
      assert text =~ "Unit 2 33% (12)"
      assert text =~ "- Read [Aldol Reactions](/sections/chem/lesson/aldol)"

      assert text =~
               "- Practice [Aldol condensation after dehydration](/sections/chem/question_bank?unit=2)"

      # the profile summary links inline, so there are no duplicate cards
      assert blocks == []
    end

    test "the inline links survive sanitizing as in-app links" do
      ctx = context(%{profile: qb_profile(), suggestion: suggestion()})
      {:ok, %{text: text}} = Scripted.respond("what should I study?", ctx)

      html = Oli.Dot.Markdown.to_html(text)

      assert html =~ ~s|href="/sections/chem/lesson/aldol"|
      assert html =~ ~s|href="/sections/chem/question_bank?unit=2"|
      assert html =~ ">Aldol Reactions</a>"
    end

    test "a student with no history is told so, not given invented weaknesses" do
      profile =
        qb_profile(%{answered: 0, struggling: [], strengths: [], style_notes: [], units: []})

      ctx =
        context(%{profile: profile, suggestion: %{intent: :progress, pages: [], practice: []}})

      assert {:ok, %{topic: "progress", text: text}} =
               Scripted.respond("where am I weak?", ctx)

      assert text =~ "history"
      refute text =~ "mastery"
      refute text =~ "aldol"
    end

    test "a profile with too few answers says it needs more before describing style" do
      profile = qb_profile(%{answered: 2, style_notes: [], learning_style: []})
      ctx = context(%{profile: profile, suggestion: suggestion()})

      assert {:ok, %{text: text}} = Scripted.respond("how do I learn best?", ctx)
      assert text =~ "I need at least 4 answers"
    end

    test "topic replies get the real course pages and practice problems as link blocks" do
      ctx = context(%{suggestion: suggestion()})

      assert {:ok, %{topic: "periodic_table", blocks: blocks}} =
               Scripted.respond("explain periodic trends", ctx)

      assert [
               %{"kind" => nil, "heading" => "Revisit these RealChem problems" <> _},
               %{
                 "kind" => "course_pages",
                 "items" => [%{"href" => "/sections/chem/lesson/aldol"}]
               },
               %{
                 "kind" => "practice",
                 "items" => [%{"href" => "/sections/chem/question_bank?unit=2"}]
               }
             ] = Enum.map(blocks, &Map.put_new(&1, "kind", nil))
    end

    test "a topic the script does not know is answered with the material found" do
      ctx = context(%{suggestion: suggestion()})

      assert {:ok, %{topic: "general", text: text, blocks: blocks}} =
               Scripted.respond("tell me about aldol reactions", ctx)

      assert text =~ "I found CHEM 8C material"
      assert Enum.map(blocks, & &1["kind"]) == ["course_pages", "practice"]

      assert {:ok, %{text: fallback, blocks: []}} =
               Scripted.respond("tell me about aldol reactions", context())

      assert fallback =~ "scripted preview mode"
    end

    test "greetings get no link blocks" do
      assert {:ok, %{topic: "greeting", blocks: []}} =
               Scripted.respond("hello", context(%{suggestion: suggestion()}))
    end
  end
end
