defmodule OliWeb.Delivery.Student.QuestionBankLiveHelpersTest do
  # No database: exercises the answer-choice styling rules directly.
  use ExUnit.Case, async: true

  alias OliWeb.Delivery.Student.QuestionBankLive

  @feedback %{
    chosen: "wrong",
    question: %Oli.QuestionBank.Question{correct_choice: "right"}
  }

  describe "choice_class/3 when explanations are shown immediately" do
    test "choices are clickable before an answer" do
      assert QuestionBankLive.choice_class(nil, "right", true) =~ "cursor-pointer"
    end

    test "marks the correct choice green and a wrong pick red" do
      assert QuestionBankLive.choice_class(@feedback, "right", true) =~ "green"
      assert QuestionBankLive.choice_class(@feedback, "wrong", true) =~ "red"
    end

    test "fades the other choices" do
      assert QuestionBankLive.choice_class(@feedback, "other", true) =~ "opacity-60"
    end
  end

  describe "choice_class/3 when explanations come at the end of the set" do
    test "never uses the green or red colors" do
      for choice <- ["right", "wrong", "other"] do
        class = QuestionBankLive.choice_class(@feedback, choice, false)
        refute class =~ "green"
        refute class =~ "red"
      end
    end

    test "marks the chosen choice neutrally, whether or not it was right" do
      assert QuestionBankLive.choice_class(@feedback, "wrong", false) =~ "border-current"

      right_pick = %{@feedback | chosen: "right"}
      assert QuestionBankLive.choice_class(right_pick, "right", false) =~ "border-current"
    end

    test "treats a right pick and a wrong pick identically" do
      wrong = QuestionBankLive.choice_class(@feedback, "wrong", false)
      right = QuestionBankLive.choice_class(%{@feedback | chosen: "right"}, "right", false)
      assert wrong == right
    end

    test "fades the choices that were not picked, including the correct one" do
      assert QuestionBankLive.choice_class(@feedback, "right", false) =~ "opacity-60"
      assert QuestionBankLive.choice_class(@feedback, "other", false) =~ "opacity-60"
    end
  end

  describe "dom_key/1" do
    test "turns a question key into a selector-safe id fragment" do
      key = QuestionBankLive.dom_key("qb:bank_aldol:a-mixed-aldol.synthesis")

      assert key == "qb-bank_aldol-a-mixed-aldol-synthesis"
      assert key =~ ~r/^[A-Za-z0-9_-]+$/
    end

    test "keeps different questions apart" do
      refute QuestionBankLive.dom_key("qb:bank_a:q1") == QuestionBankLive.dom_key("qb:bank_a:q2")
    end
  end
end
