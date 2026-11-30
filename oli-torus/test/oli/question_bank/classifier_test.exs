defmodule Oli.QuestionBank.ClassifierTest do
  use Oli.DataCase, async: true

  import Oli.Factory

  alias Oli.QuestionBank
  alias Oli.QuestionBank.{Classifier, LearningProfile, Profile}

  @now ~U[2026-11-30 12:00:00Z]

  defp answer(profile, correct, extra) do
    event = Map.merge(%{concept: "bank_a", correct: correct, kind: "concept"}, extra)
    Profile.record_response(profile, event, @now)
  end

  # A student who is strong on mechanism questions.
  defp mechanism_student do
    Enum.reduce(1..8, Profile.new(), fn _, acc ->
      answer(acc, true, %{
        kind: "mechanism",
        learning_types: ["arrow_mechanism", "visual_spatial"]
      })
    end)
  end

  defp client(json) when is_binary(json), do: fn _system, _user -> {:ok, json} end

  defp valid_json(overrides \\ %{}) do
    Map.merge(
      %{
        "primary_type" => "worked_example",
        "secondary_types" => ["scaffolded_steps", "error_spotter"],
        "type_adjustments" => %{"worked_example" => 0.1},
        "ai_summary" => "You learn from fully solved problems.",
        "tutoring_guidance" => "Lead with a worked example."
      },
      overrides
    )
    |> Jason.encode!()
  end

  describe "heuristic" do
    test "says nothing without enough evidence" do
      lp = Classifier.refresh(LearningProfile.new(), Profile.new().style)

      assert lp.primary_type == nil
      assert lp.secondary_types == []
      assert lp.confidence == 0.0
      assert lp.ai_summary == nil
      assert lp.tutoring_guidance == nil
    end

    test "finds a primary type, secondary types, a summary and tutoring guidance" do
      profile = mechanism_student()
      lp = Profile.learning(profile)

      assert lp.primary_type == "arrow_mechanism"
      assert lp.secondary_types == ["visual_spatial"]
      assert lp.classification_source == "heuristic"
      assert lp.confidence > 0.0 and lp.confidence <= 1.0

      assert lp.ai_summary =~ "Arrow-Pushing Mechanist"
      assert lp.ai_summary =~ "8 practice answers"
      assert lp.tutoring_guidance =~ "curved-arrow mechanisms"
      assert lp.tutoring_guidance =~ "Visual & Spatial Mapper"
    end

    test "scores all ten types and stays within 0..1" do
      lp = Profile.learning(mechanism_student())

      assert map_size(lp.affinities) == 10

      for {_id, %{"score" => score}} <- lp.affinities do
        assert score >= 0.0 and score <= 1.0
      end

      assert lp.affinities["arrow_mechanism"]["score"] >
               lp.affinities["exam_application"]["score"]
    end

    test "poor accuracy on a type lowers its affinity below a neutral one" do
      profile =
        Enum.reduce(1..8, Profile.new(), fn _, acc ->
          answer(acc, false, %{learning_types: ["pattern_recognition"]})
        end)

      lp = Profile.learning(profile)
      assert lp.affinities["pattern_recognition"]["score"] < 0.5
      refute lp.primary_type == "pattern_recognition"
    end

    test "hint use points toward worked examples and scaffolding" do
      profile =
        Enum.reduce(1..8, Profile.new(), fn _, acc ->
          answer(acc, true, %{hints_used: 1, learning_types: ["rule_theory"], kind: "concept"})
        end)

      lp = Profile.learning(profile)
      assert lp.affinities["worked_example"]["score"] > 0.5
      assert lp.affinities["scaffolded_steps"]["score"] > 0.5
      assert lp.affinities["error_spotter"]["score"] == 0.5
    end

    test "fast, accurate answering favors pattern and exam types" do
      profile =
        Enum.reduce(1..8, Profile.new(), fn _, acc ->
          answer(acc, true, %{seconds: 5, learning_types: ["rule_theory"], kind: "concept"})
        end)

      lp = Profile.learning(profile)
      assert lp.affinities["pattern_recognition"]["score"] > 0.5
      assert lp.affinities["exam_application"]["score"] > 0.5
    end

    test "recovering after a wrong first try points toward error spotting" do
      profile =
        Enum.reduce(1..8, Profile.new(), fn _, acc ->
          answer(acc, true, %{attempts: 2, learning_types: ["rule_theory"], kind: "concept"})
        end)

      assert Profile.learning(profile).affinities["error_spotter"]["score"] > 0.5
    end

    test "DOT chat cues move the picture, even with few answers" do
      lp =
        Enum.reduce(1..4, LearningProfile.new(), fn _, acc ->
          LearningProfile.fold_chat(acc, %{"type_cues" => ["visual_spatial"], "concepts" => []})
        end)
        |> Classifier.refresh(nil)

      assert lp.primary_type == "visual_spatial"
      assert lp.source_counts["dot_chat"] == 4
      assert lp.ai_summary =~ "4 chats with DOT"
    end

    test "custom override is reported as the source and text but the AI read stays underneath" do
      profile = mechanism_student()
      lp = Profile.learning(profile)
      {:ok, custom} = LearningProfile.set_override(lp, "exam_application", ["rule_theory"])
      custom = Classifier.refresh(custom, profile.style)

      assert custom.classification_source == "override"
      assert custom.primary_type == "arrow_mechanism"

      text = Classifier.effective_text(custom)
      assert text.summary =~ "You chose Exam-Style Integrator as your learning style"
      assert text.guidance =~ "exam question would be asked"

      auto = Classifier.effective_text(LearningProfile.clear_override(custom))
      assert auto.summary =~ "Arrow-Pushing Mechanist"
    end
  end

  describe "classify with Claude" do
    test "merges a valid answer: ids checked, adjustments applied, source is claude" do
      profile = mechanism_student()
      base = Profile.learning(profile)
      lp = Classifier.classify(base, profile.style, client: client(valid_json()))

      assert lp.primary_type == "worked_example"
      assert lp.secondary_types == ["scaffolded_steps", "error_spotter"]
      assert lp.ai_summary == "You learn from fully solved problems."
      assert lp.tutoring_guidance == "Lead with a worked example."
      assert lp.classification_source == "claude"
      assert lp.ai_source == "claude"
      assert lp.ai_evidence == LearningProfile.evidence(base)

      assert_in_delta lp.affinities["worked_example"]["score"],
                      Float.round(
                        Classifier.refresh(base, nil).affinities["worked_example"]["score"] + 0.1,
                        3
                      ),
                      0.001
    end

    test "accepts JSON wrapped in a code fence and prose" do
      json = "Here you go:\n```json\n" <> valid_json() <> "\n```"
      lp = Classifier.classify(Profile.learning(mechanism_student()), nil, client: client(json))
      assert lp.primary_type == "worked_example"
    end

    test "drops invented ids, never lets the model leave the ten types" do
      json =
        valid_json(%{
          "primary_type" => "telepathy",
          "secondary_types" => ["rule_theory", "made_up", "rule_theory", "arrow_mechanism"],
          "type_adjustments" => %{"made_up" => 0.2, "rule_theory" => 99}
        })

      profile = mechanism_student()
      base = Profile.learning(profile)
      lp = Classifier.classify(base, profile.style, client: client(json))

      # invalid primary: the heuristic's primary stays
      assert lp.primary_type == "arrow_mechanism"
      # arrow_mechanism is the primary so it is not repeated as secondary
      assert lp.secondary_types == ["rule_theory"]
      refute Map.has_key?(lp.affinities, "made_up")
      assert Enum.sort(Map.keys(lp.affinities)) == Enum.sort(LearningProfile.type_ids())
      # the wild adjustment is clamped to +0.3
      assert lp.affinities["rule_theory"]["score"] <=
               Classifier.refresh(base, profile.style).affinities["rule_theory"]["score"] + 0.3 +
                 0.001
    end

    test "falls back to the heuristic on an error, garbage or an unusable answer" do
      base = Profile.learning(mechanism_student())
      heuristic = Classifier.refresh(base, nil)

      for bad <- [
            fn _, _ -> {:error, :timeout} end,
            fn _, _ -> {:error, {:http_status, 500}} end,
            fn _, _ -> {:ok, "I cannot do that"} end,
            fn _, _ -> {:ok, "{not json"} end,
            fn _, _ -> {:ok, "[1,2,3]"} end,
            fn _, _ -> {:ok, ~s({"primary_type":"nope"})} end,
            fn _, _ -> {:ok, nil} end,
            fn _, _ -> :weird end
          ] do
        lp = Classifier.classify(base, nil, client: bad)
        assert lp == heuristic
        assert lp.ai_source == "heuristic"
      end
    end

    test "with no model configured it is just the heuristic" do
      base = Profile.learning(mechanism_student())
      refute Classifier.claude_configured?()
      assert Classifier.classify(base, nil) == Classifier.refresh(base, nil)
    end

    test "Claude never invents a type when there is no evidence" do
      lp = Classifier.classify(LearningProfile.new(), nil, client: client(valid_json()))
      assert lp.primary_type == nil
      assert lp.ai_source == "heuristic"
    end

    test "the model only sees counts and cue types, never chat text" do
      test_pid = self()

      lp =
        LearningProfile.fold_chat(Profile.learning(mechanism_student()), %{
          "type_cues" => ["worked_example"],
          "concepts" => ["bank_aldol"],
          "struggle" => true,
          "secret" => "my private message"
        })

      Classifier.classify(lp, nil,
        client: fn system, user ->
          send(test_pid, {:prompt, system, user})
          {:error, :stop}
        end
      )

      assert_received {:prompt, system, user}
      assert system =~ "ONE JSON object"
      assert user =~ "allowed_types"
      assert user =~ "visual_spatial"
      assert user =~ "bank_aldol"
      refute user =~ "private message"
    end

    test "a Claude read survives later answers until it goes stale, then is refreshed" do
      base = Profile.learning(mechanism_student())
      claude = Classifier.classify(base, nil, client: client(valid_json()))

      profile = %{mechanism_student() | learning_profile: claude}
      profile = answer(profile, true, %{learning_types: ["arrow_mechanism"], kind: "mechanism"})
      lp = Profile.learning(profile)

      assert lp.primary_type == "worked_example"
      assert lp.ai_summary == "You learn from fully solved problems."
      assert lp.classification_source == "claude"

      refute Classifier.stale?(lp, 5)
      assert Classifier.stale?(%{lp | ai_evidence: 0}, 5)
      assert Classifier.stale?(LearningProfile.new(), 5) == false
    end
  end

  describe "QuestionBank.refine_learning_profile/3" do
    setup do
      user = insert(:user)
      section = insert(:section)

      QuestionBank.update_profile(user.id, section.id, fn _ -> mechanism_student() end)
      %{user: user, section: section}
    end

    test "saves a Claude read without touching the evidence", %{user: user, section: section} do
      before = QuestionBank.get_profile(user.id, section.id)

      assert :refined =
               QuestionBank.refine_learning_profile(user.id, section.id,
                 force: true,
                 client: client(valid_json())
               )

      saved = QuestionBank.get_profile(user.id, section.id)
      lp = Profile.learning(saved)

      assert lp.primary_type == "worked_example"
      assert lp.ai_source == "claude"
      assert saved.answered == before.answered
      assert lp.affinities["arrow_mechanism"]["total"] == 8
      assert lp.source_counts["question_bank"] == 8
    end

    test "leaves the profile alone on a model error", %{user: user, section: section} do
      before = QuestionBank.get_profile(user.id, section.id)

      assert :unchanged =
               QuestionBank.refine_learning_profile(user.id, section.id,
                 force: true,
                 client: fn _, _ -> {:error, :boom} end
               )

      assert QuestionBank.get_profile(user.id, section.id) == before
    end

    test "does nothing while the Claude read is fresh", %{user: user, section: section} do
      assert :refined =
               QuestionBank.refine_learning_profile(user.id, section.id,
                 force: true,
                 client: client(valid_json())
               )

      assert :unchanged =
               QuestionBank.refine_learning_profile(user.id, section.id,
                 client: client(valid_json())
               )
    end

    test "a student's custom choice stays in force when Claude refines", %{
      user: user,
      section: section
    } do
      {:ok, _} = QuestionBank.set_learning_type_override(user.id, section.id, "rule_theory", [])

      QuestionBank.refine_learning_profile(user.id, section.id,
        force: true,
        client: client(valid_json())
      )

      lp = user.id |> QuestionBank.get_profile(section.id) |> Profile.learning()
      assert lp.classification_source == "override"
      assert %{primary: "rule_theory", mode: :custom} = LearningProfile.effective(lp)
      assert lp.primary_type == "worked_example"
    end
  end
end
