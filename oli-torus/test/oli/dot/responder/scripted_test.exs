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
end
