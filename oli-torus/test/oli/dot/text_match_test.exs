defmodule Oli.Dot.TextMatchTest do
  use ExUnit.Case, async: true

  alias Oli.Dot.TextMatch

  describe "tokens/1" do
    test "lowercases, drops filler and short words, and stems plurals" do
      assert TextMatch.tokens("Help me with the Aldol Reactions, please!") ==
               ["aldol", "reaction"]

      assert TextMatch.tokens("Amines and carbohydrates") == ["amine", "carbohydrate"]
    end

    test "is safe for nil and empty text" do
      assert TextMatch.tokens(nil) == []
      assert TextMatch.tokens("   ") == []
    end
  end

  describe "score/2" do
    test "counts query words found in the target" do
      query = TextMatch.tokens("amine synthesis")

      assert TextMatch.score(query, TextMatch.tokens("Amine Synthesis review")) == 2
      assert TextMatch.score(query, TextMatch.tokens("Amines")) == 1
      assert TextMatch.score(query, TextMatch.tokens("Lipids")) == 0
    end

    test "long words match on a shared prefix" do
      assert TextMatch.score(["carboxyl"], ["carboxylic"]) == 1
      assert TextMatch.score(["acid"], ["acidic"]) == 0
    end
  end
end
