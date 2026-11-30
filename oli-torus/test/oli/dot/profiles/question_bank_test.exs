defmodule Oli.Dot.Profiles.QuestionBankTest do
  # Sets :dot_profiles in one test, which is global application config.
  use Oli.DataCase

  import Oli.Factory

  alias Oli.Dot.Profiles.QuestionBank, as: Provider
  alias Oli.Dot.{Profiles, QuestionSearch, StudentProfile}
  alias Oli.QuestionBank.{Profile, ProfileRecord, Response}

  setup do
    %{user: insert(:user), other: insert(:user), section: insert(:section)}
  end

  # Builds the student's stored Question Bank profile from `{concept, correct?, kind}` answers.
  defp store_profile(user, section, answers, update \\ & &1) do
    now = DateTime.utc_now() |> DateTime.truncate(:second)

    profile =
      answers
      |> Enum.reduce(Profile.new(), fn {concept, correct, kind}, acc ->
        Profile.record_response(
          acc,
          %{concept: concept, correct: correct, kind: kind, seconds: 20},
          now
        )
      end)
      |> update.()

    Repo.insert!(%ProfileRecord{
      user_id: user.id,
      section_id: section.id,
      data: Profile.to_map(profile),
      session: %{}
    })

    profile
  end

  defp log_answer(user, section, entry, correct) do
    Repo.insert!(%Response{
      user_id: user.id,
      section_id: section.id,
      unit: entry.unit,
      phase: "practice",
      concept: entry.concept,
      question_key: entry.id,
      correct: correct
    })
  end

  # Each concept has five Canvas questions; they sort ahead of the authored
  # learning-type variants (`qb:lt:...`), so a limit of five picks the Canvas ones.
  defp aldol_questions, do: QuestionSearch.for_concept("bank_aldol", limit: 5)
  defp nitrile_questions, do: QuestionSearch.for_concept("bank_nitriles", limit: 5)

  describe "a student with no Question Bank history" do
    test "gets an empty profile and nothing is written", %{user: user, section: section} do
      profile = Provider.get(user, section)

      assert %StudentProfile{
               source: :question_bank,
               answered: 0,
               struggling: [],
               strengths: [],
               learning_style: [],
               style_notes: [],
               cluster_key: "new-learner"
             } = profile

      assert profile.user_id == user.id
      assert length(profile.units) == 7

      assert Enum.all?(
               profile.units,
               &(&1.answered == 0 and &1.state == "not_started" and is_nil(&1.accuracy))
             )

      assert Repo.aggregate(ProfileRecord, :count) == 0
    end

    test "an admin previewing the section (no user) gets an empty profile", %{section: section} do
      assert %StudentProfile{user_id: nil, source: :question_bank, answered: 0, struggling: []} =
               Provider.get(nil, section)
    end

    test "a section without an id is handled", %{user: user} do
      assert %StudentProfile{answered: 0, struggling: []} = Provider.get(user, %{slug: "x"})
    end
  end

  describe "a student with history" do
    setup %{user: user, section: section} do
      answers =
        List.duplicate({"bank_aldol", false, "concept"}, 5) ++
          List.duplicate({"bank_nitriles", true, "concept"}, 4)

      store_profile(user, section, answers, &Profile.set_diagnostic(&1, "2", 0.4))

      for entry <- aldol_questions(), do: log_answer(user, section, entry, false)
      for entry <- Enum.take(nitrile_questions(), 4), do: log_answer(user, section, entry, true)

      %{profile: Provider.get(user, section)}
    end

    test "weak concepts come from the mastery model, with the questions still missed", %{
      profile: profile,
      section: section
    } do
      assert %StudentProfile{source: :question_bank, answered: 9} = profile
      assert [weak] = profile.struggling

      assert %{
               topic: "bank_aldol",
               label: "aldol",
               unit: "2",
               unit_title: "Alpha Carbon Chemistry",
               seen: 5
             } = weak

      assert weak.mastery < 0.6

      # the three most recent misses, newest first
      assert length(weak.missed) == 3
      newest = aldol_questions() |> List.last()
      assert hd(weak.missed).question_id == newest.id
      assert hd(weak.missed).title == newest.title
      assert hd(weak.missed).unit == "Unit 2: Alpha Carbon Chemistry"
      assert hd(weak.missed).href == "/sections/#{section.slug}/question_bank?unit=2"
    end

    test "strengths are concepts answered well several times", %{profile: profile} do
      assert [%{topic: "bank_nitriles", label: "nitriles", mastery: mastery}] = profile.strengths
      assert mastery >= 0.75
    end

    test "per-unit summary has accuracy, the diagnostic and where the student is", %{
      profile: profile
    } do
      unit2 = Enum.find(profile.units, &(&1.unit == "2"))
      assert %{answered: 5, correct: 0, accuracy: accuracy, diagnostic: 0.4} = unit2
      assert accuracy == 0.0
      assert unit2.state == "diagnostic_done"

      unit1 = Enum.find(profile.units, &(&1.unit == "1"))
      assert %{answered: 4, correct: 4, accuracy: 1.0, state: "not_started"} = unit1
    end

    test "learning style and cluster key come from how they answer", %{profile: profile} do
      assert "fast_paced" in profile.learning_style
      assert "You tend to answer quickly." in profile.style_notes
      assert profile.cluster_key == "fast-independent-balanced"
    end

    test "the profile snapshot DOT stores with each reply is JSON-safe", %{profile: profile} do
      snapshot = StudentProfile.snapshot(profile)

      assert snapshot["source"] == "question_bank"
      assert snapshot["cluster_key"] == "fast-independent-balanced"

      assert [%{"topic" => "bank_aldol", "missed" => [%{"href" => _} | _]}] =
               snapshot["struggling"]
    end
  end

  test "a question missed and then answered correctly is no longer listed as missed", %{
    user: user,
    section: section
  } do
    store_profile(user, section, List.duplicate({"bank_aldol", false, "concept"}, 4))
    [first, second | _] = aldol_questions()

    log_answer(user, section, first, false)
    log_answer(user, section, second, false)
    log_answer(user, section, first, true)

    assert [%{missed: [%{question_id: id}]}] = Provider.get(user, section).struggling
    assert id == second.id
  end

  test "nothing leaks between students or sections", %{
    user: user,
    other: other,
    section: section
  } do
    store_profile(other, section, List.duplicate({"bank_aldol", false, "concept"}, 4))
    for entry <- aldol_questions(), do: log_answer(other, section, entry, false)

    other_section = insert(:section)
    store_profile(user, other_section, List.duplicate({"bank_aldol", false, "concept"}, 4))

    assert %StudentProfile{answered: 0, struggling: []} = Provider.get(user, section)
  end

  test "Oli.Dot.Profiles uses it when configured" do
    previous = Application.get_env(:oli, :dot_profiles)
    Application.put_env(:oli, :dot_profiles, Provider)

    on_exit(fn ->
      case previous do
        nil -> Application.delete_env(:oli, :dot_profiles)
        module -> Application.put_env(:oli, :dot_profiles, module)
      end
    end)

    user = insert(:user)
    assert Profiles.impl() == Provider
    assert %StudentProfile{source: :question_bank} = Profiles.get(user, insert(:section))
  end
end
