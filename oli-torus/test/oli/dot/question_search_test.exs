defmodule Oli.Dot.QuestionSearchTest do
  use ExUnit.Case, async: true

  alias Oli.Dot.QuestionSearch

  test "the catalog covers the whole question map with readable titles" do
    catalog = QuestionSearch.catalog()

    assert length(catalog) > 100

    assert %{unit: "2", unit_title: "Alpha Carbon Chemistry", concept_label: "aldol"} =
             Enum.find(catalog, &(&1.concept == "bank_aldol"))

    assert Enum.all?(catalog, &(String.length(&1.title) > 0))
  end

  test "concept keys read as plain words" do
    assert QuestionSearch.concept_label("bank_aa_mechanism") == "amino acid mechanism"

    assert QuestionSearch.concept_label("bank_nas_mechanism") ==
             "nucleophilic acyl substitution mechanism"

    assert QuestionSearch.concept_label("bank_enols_tautomers") == "enols tautomers"
  end

  test "exam question slugs become 'question N'" do
    assert %{title: "Final exam question 7"} =
             QuestionSearch.get("qb:bank_final_exam:final-exam-q07")
  end

  describe "search/2" do
    test "finds practice problems by topic words" do
      results = QuestionSearch.search("aldol", limit: 50)

      assert results != []
      assert Enum.any?(results, &(&1.concept == "bank_aldol"))
    end

    test "limits and excludes" do
      assert length(QuestionSearch.search("amine", limit: 2)) == 2

      [first | _] = QuestionSearch.search("amine", limit: 1)
      refute first.id in Enum.map(QuestionSearch.search("amine", exclude: [first.id]), & &1.id)
    end

    test "can be restricted to the questions present in a section" do
      available = MapSet.new(["qb:bank_aldol:nothing-here"])
      assert QuestionSearch.search("aldol", available: available) == []
    end

    test "gives nothing for empty or unrelated text" do
      assert QuestionSearch.search("") == []
      assert QuestionSearch.search(nil) == []
      assert QuestionSearch.search("quantum chromodynamics") == []
    end
  end

  describe "for_concept/2" do
    test "returns the concept's questions, preferring the ones asked for" do
      all = QuestionSearch.for_concept("bank_aldol", limit: 100)
      assert Enum.all?(all, &(&1.concept == "bank_aldol"))

      # The five Canvas questions, plus the authored learning-type variants.
      assert all |> Enum.filter(&String.starts_with?(&1.id, "qb:bank_aldol:")) |> length() == 5
      assert length(all) > 5

      last = List.last(all)
      assert [%{id: id}] = QuestionSearch.for_concept("bank_aldol", prefer: [last.id], limit: 1)
      assert id == last.id
    end

    test "is empty for an unknown concept" do
      assert QuestionSearch.for_concept("periodic_table") == []
    end
  end

  describe "links" do
    test "practice links stay inside the section" do
      assert QuestionSearch.practice_href("chem", "2") == "/sections/chem/question_bank?unit=2"
      assert QuestionSearch.practice_href("chem", nil) == "/sections/chem/question_bank"
    end

    test "link items carry title, unit label and a relative href" do
      [entry | _] = QuestionSearch.for_concept("bank_aldol", limit: 1)

      assert %{"title" => title, "unit" => "Unit 2: Alpha Carbon Chemistry", "href" => href} =
               QuestionSearch.link_item("chem", entry)

      assert title == entry.title
      assert href == "/sections/chem/question_bank?unit=2"
    end
  end

  test "units_for_concept lists where a concept is asked" do
    assert QuestionSearch.units_for_concept("bank_aldol") == ["2"]
    assert "2" in QuestionSearch.units_for_concept("bank_final_exam")
  end
end
