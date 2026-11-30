defmodule Oli.Dot.ProfileUpdaterTest do
  # Switches the Question Bank on through application config, so it cannot run async.
  use Oli.DataCase, async: false

  import Oli.Factory

  alias Oli.Dot.Profiles.QuestionBank, as: Provider
  alias Oli.Dot.{ProfileNarrative, ProfileUpdater, StudentProfile}
  alias Oli.Dot.Responder.Claude
  alias Oli.QuestionBank
  alias Oli.QuestionBank.{LearningProfile, Mastery, Profile}

  setup do
    previous = Application.get_env(:oli, Oli.QuestionBank, [])
    Application.put_env(:oli, Oli.QuestionBank, Keyword.put(previous, :enabled, true))
    on_exit(fn -> Application.put_env(:oli, Oli.QuestionBank, previous) end)

    %{user: insert(:user), section: insert(:section)}
  end

  defp learning(ctx),
    do: ctx.user.id |> QuestionBank.get_profile(ctx.section.id) |> Profile.learning()

  describe "extract/1" do
    test "reads learning-type preference cues" do
      cues = [
        {"Can you draw the chair conformation in 3D?", "visual_spatial"},
        {"show the curved arrows for the nucleophile", "arrow_mechanism"},
        {"walk me through an example", "worked_example"},
        {"is there a real life analogy so it feels intuitive?", "analogy_intuition"},
        {"why is my answer wrong, compare it to the right one", "error_spotter"},
        {"break it down step by step please", "scaffolded_steps"},
        {"what reagent do I use and what pattern should I look for", "pattern_recognition"},
        {"how to synthesize this, do the retrosynthesis", "synthesis_strategist"},
        {"explain it with pKa and thermodynamics", "rule_theory"},
        {"give me an exam style practice test question", "exam_application"}
      ]

      for {text, type} <- cues do
        assert type in ProfileUpdater.type_cues(text), "#{inspect(text)} should cue #{type}"
      end
    end

    test "tells struggle from mastery and neither from a plain question" do
      assert %{"struggle" => true, "mastery" => false} =
               ProfileUpdater.extract("I don't understand this at all")

      assert %{"struggle" => true} = ProfileUpdater.extract("I'm so confused about enolates")
      assert %{"struggle" => true} = ProfileUpdater.extract("why did I miss that one?")
      assert %{"struggle" => false, "mastery" => true} = ProfileUpdater.extract("ok I get it now")

      assert %{"struggle" => false, "mastery" => false} =
               ProfileUpdater.extract("What is an enolate?")

      # confusion wins over a mastery word in the same message
      assert %{"struggle" => true, "mastery" => false} =
               ProfileUpdater.extract("I get the first part but I'm confused by the second")
    end

    test "finds the CHEM 8C concepts a message is about" do
      signal = ProfileUpdater.extract("I'm confused about the aldol reaction")

      assert signal["concepts"] != []
      assert length(signal["concepts"]) <= 2
      assert Enum.all?(signal["concepts"], &String.starts_with?(&1, "bank_"))
      assert Enum.any?(signal["concepts"], &String.contains?(&1, "aldol"))
    end

    test "keeps no chat text in the signal" do
      signal = ProfileUpdater.extract("my secret worry about the aldol reaction")

      assert Enum.sort(Map.keys(signal)) == ["at", "concepts", "mastery", "struggle", "type_cues"]
      refute inspect(signal) =~ "secret worry"
    end

    test "a message with no cues gives an empty signal" do
      assert %{"type_cues" => [], "struggle" => false, "mastery" => false, "concepts" => []} =
               Map.take(ProfileUpdater.extract("hello there"), [
                 "type_cues",
                 "struggle",
                 "mastery",
                 "concepts"
               ])
    end
  end

  describe "record_chat_message/4" do
    test "writes a signal into the student's profile", ctx do
      assert {:ok, signal} =
               ProfileUpdater.record_chat_message(
                 ctx.user,
                 ctx.section,
                 "I'm confused about the aldol reaction, walk me through an example with curved arrows"
               )

      assert signal["struggle"]
      assert "worked_example" in signal["type_cues"]
      assert "arrow_mechanism" in signal["type_cues"]

      lp = learning(ctx)
      assert lp.source_counts["dot_chat"] == 1
      assert [%{"struggle" => true}] = lp.chat_signals
      assert lp.type_cues["worked_example"] > 0.9

      [concept | _] = signal["concepts"]
      assert lp.chat_struggles[concept] == 1
    end

    test "counts every message and keeps only the last 25 signals", ctx do
      for n <- 1..27 do
        ProfileUpdater.record_chat_message(ctx.user, ctx.section, "message #{n}: draw it in 3D")
      end

      lp = learning(ctx)
      assert lp.source_counts["dot_chat"] == 27
      assert length(lp.chat_signals) == 25
    end

    test "chat alone, with enough cues, produces a learning type", ctx do
      for _ <- 1..4 do
        ProfileUpdater.record_chat_message(
          ctx.user,
          ctx.section,
          "can you draw it, I think in 3D pictures"
        )
      end

      lp = learning(ctx)
      assert lp.primary_type == "visual_spatial"
      assert lp.ai_summary =~ "Visual & Spatial Mapper"
      assert lp.tutoring_guidance =~ "chair conformations"
    end

    test "never erases real quiz mastery, only nudges it", ctx do
      concept = "bank_aldol"
      assert concept in ProfileUpdater.concepts("I don't understand the aldol reaction")
      now = DateTime.utc_now() |> DateTime.truncate(:second)

      QuestionBank.update_profile(ctx.user.id, ctx.section.id, fn profile ->
        Enum.reduce(1..6, profile, fn _, acc ->
          Profile.record_response(acc, %{concept: concept, correct: true, kind: "concept"}, now)
        end)
      end)

      before = QuestionBank.get_profile(ctx.user.id, ctx.section.id).concepts[concept]

      for _ <- 1..8 do
        ProfileUpdater.record_chat_message(
          ctx.user,
          ctx.section,
          "I don't understand the aldol reaction"
        )
      end

      after_profile = QuestionBank.get_profile(ctx.user.id, ctx.section.id)
      mastery = after_profile.concepts[concept]

      assert mastery.seen == before.seen
      assert Mastery.mean(mastery) < Mastery.mean(before)
      assert Mastery.mean(mastery) > 0.65
      assert after_profile.answered == 6
    end

    test "skips quietly with no user, no section, preview mode, a blank message or the bank off",
         ctx do
      assert :skipped = ProfileUpdater.record_chat_message(nil, ctx.section, "hello")
      assert :skipped = ProfileUpdater.record_chat_message(ctx.user, nil, "hello")

      assert :skipped =
               ProfileUpdater.record_chat_message(ctx.user, ctx.section, "hello", preview: true)

      assert :skipped = ProfileUpdater.record_chat_message(ctx.user, ctx.section, "   ")
      assert :skipped = ProfileUpdater.record_chat_message(ctx.user, ctx.section, nil)

      previous = Application.get_env(:oli, Oli.QuestionBank, [])
      Application.put_env(:oli, Oli.QuestionBank, Keyword.put(previous, :enabled, false))
      assert :skipped = ProfileUpdater.record_chat_message(ctx.user, ctx.section, "hello")

      assert Oli.Repo.get_by(Oli.QuestionBank.ProfileRecord, user_id: ctx.user.id) == nil
    end

    @tag capture_log: true
    test "never raises into the chat", ctx do
      # a user struct that has an id but no row to write against
      ghost = %{id: -1}
      result = ProfileUpdater.record_chat_message(ghost, %{id: -1}, "I am confused")
      assert result in [{:error, :failed}, :skipped]
      assert ctx.user.id
    end
  end

  describe "feeding the next DOT reply" do
    defp profile_after(ctx, messages) do
      for message <- messages,
          do: ProfileUpdater.record_chat_message(ctx.user, ctx.section, message)

      Provider.get(ctx.user, ctx.section)
    end

    test "the DOT student profile carries the learning types, summary, guidance and chat struggles",
         ctx do
      %StudentProfile{} =
        student =
        profile_after(ctx, [
          "I'm confused about the aldol reaction, can you draw it?",
          "still confused by aldol, I need a picture in 3D",
          "I don't understand aldol, show me a diagram"
        ])

      assert student.learning_types.mode == :auto
      assert student.learning_types.primary.id == "visual_spatial"
      assert student.learning_types.primary.name == "Visual & Spatial Mapper"
      assert student.ai_summary =~ "Visual & Spatial Mapper"
      assert student.tutoring_guidance =~ "Describe structures spatially"
      assert student.source_counts["dot_chat"] == 3
      assert [%{count: 3, label: label} | _] = student.chat_struggles
      assert label =~ "aldol"
    end

    test "prompt_context and the Claude system prompt tell DOT how to teach this student", ctx do
      student =
        profile_after(ctx, [
          "I'm confused about aldol, can you draw it?",
          "draw the aldol product in 3D please",
          "I don't understand aldol, show me a picture"
        ])

      prompt = ProfileNarrative.prompt_context(student)
      assert prompt =~ "Primary learning type: Visual & Spatial Mapper"
      assert prompt =~ "Secondary learning types:"
      assert prompt =~ "Tutoring guidance: Describe structures spatially"
      assert prompt =~ "AI summary:"
      assert prompt =~ "DOT-detected struggles"
      assert prompt =~ "aldol"
      assert prompt =~ "AI auto-detect"

      system = Claude.system_prompt(%{profile: student}, %{hint_level: 1})
      assert system =~ "ADAPT EVERY EXPLANATION"
      assert system =~ "Primary learning type: Visual & Spatial Mapper"
      assert system =~ "Tutoring guidance:"
    end

    test "a chat message is reflected in the very next profile read", ctx do
      before = Provider.get(ctx.user, ctx.section)
      assert before.learning_types == nil
      assert before.chat_struggles == []

      ProfileUpdater.record_chat_message(ctx.user, ctx.section, "I'm lost on the aldol reaction")
      later = Provider.get(ctx.user, ctx.section)

      assert later.source_counts["dot_chat"] == 1
      assert [%{count: 1} | _] = later.chat_struggles
    end

    test "a student's custom choice replaces the AI's in what DOT is told", ctx do
      student =
        profile_after(ctx, ["draw it", "draw it in 3D", "a picture please", "sketch the chair"])

      assert student.learning_types.primary.id == "visual_spatial"

      {:ok, _} =
        QuestionBank.set_learning_type_override(ctx.user.id, ctx.section.id, "exam_application", [
          "rule_theory"
        ])

      custom = Provider.get(ctx.user, ctx.section)
      assert custom.learning_types.mode == :custom
      assert custom.learning_types.primary.id == "exam_application"
      assert [%{id: "rule_theory"}] = custom.learning_types.secondary
      assert custom.ai_summary =~ "You chose Exam-Style Integrator"
      assert custom.tutoring_guidance =~ "exam question would be asked"

      prompt = ProfileNarrative.prompt_context(custom)
      assert prompt =~ "Primary learning type: Exam-Style Integrator"
      assert prompt =~ "the student's own choice"

      # chat keeps collecting evidence for the AI read underneath
      ProfileUpdater.record_chat_message(ctx.user, ctx.section, "draw it again in 3D")
      lp = learning(ctx)
      assert lp.primary_type == "visual_spatial"
      assert %{primary: "exam_application", mode: :custom} = LearningProfile.effective(lp)

      reset = QuestionBank.clear_learning_type_override(ctx.user.id, ctx.section.id)
      assert Profile.learning(reset).override["mode"] == "auto"
      assert Provider.get(ctx.user, ctx.section).learning_types.primary.id == "visual_spatial"
    end

    test "the scripted progress reply names the learning type once there is one", ctx do
      student =
        profile_after(ctx, ["draw it", "draw it in 3D", "a picture please", "sketch the chair"])

      suggestion = %{pages: [], practice: [], intent: nil}

      reply =
        ProfileNarrative.progress_reply(%{student | answered: 4}, ctx.section.slug, suggestion)

      assert reply =~ "Your learning type"
      assert reply =~ "Visual & Spatial Mapper"
    end

    test "no evidence yet: the prompt says so instead of guessing a type", ctx do
      student = Provider.get(ctx.user, ctx.section)
      prompt = ProfileNarrative.prompt_context(student)

      assert prompt =~ "Learning types: not enough evidence yet"
      refute prompt =~ "Primary learning type"
    end
  end
end
