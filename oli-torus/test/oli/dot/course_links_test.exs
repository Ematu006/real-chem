defmodule Oli.Dot.CourseLinksTest do
  use Oli.DataCase

  import Oli.Factory

  alias Oli.Dot.CourseLinks
  alias Oli.DotTestCourse

  setup do
    DotTestCourse.create()
  end

  describe "catalog/1" do
    test "lists units with their Question Bank number, overview link and pages in order", %{
      section: section,
      unit: unit
    } do
      %{units: units} = CourseLinks.catalog(section)

      assert [%{number: "2", title: "Unit 2: Alpha Carbon Chemistry"} = unit_entry | _] = units

      assert unit_entry.href ==
               "/sections/#{section.slug}/learn?target_resource_id=#{unit.resource_id}"

      assert Enum.map(unit_entry.pages, & &1.title) == ["Aldol Reactions", "Enols and Enolates"]
      assert Enum.all?(unit_entry.pages, &(&1.unit == "Unit 2: Alpha Carbon Chemistry"))
    end

    test "page links are relative lesson paths", %{section: section, pages: pages} do
      %{pages: all} = CourseLinks.catalog(section)

      aldol = Enum.find(all, &(&1.title == "Aldol Reactions"))
      assert aldol.href == "/sections/#{section.slug}/lesson/#{pages.aldol.slug}"
    end

    test "units that are not Question Bank units have no number; their pages still appear", %{
      section: section
    } do
      %{units: units, pages: pages} = CourseLinks.catalog(section)

      assert %{number: nil} = Enum.find(units, &(&1.title == "Appendix"))
      assert Enum.any?(pages, &(&1.title == "Periodic Trends Page"))
    end

    test "a section with no content gives an empty catalog" do
      section = insert(:section)
      assert %{units: [], pages: []} = CourseLinks.catalog(section)
    end
  end

  describe "search/3" do
    test "finds pages by title", %{section: section, pages: pages} do
      catalog = CourseLinks.catalog(section)

      assert [%{title: "Aldol Reactions", href: href}] =
               CourseLinks.search(catalog, "help with the aldol")

      assert href == "/sections/#{section.slug}/lesson/#{pages.aldol.slug}"

      assert [%{title: "Enols and Enolates"} | _] = CourseLinks.search(catalog, "enolate")
    end

    test "finds a unit overview by the unit's words", %{section: section} do
      catalog = CourseLinks.catalog(section)

      assert [%{title: "Unit 2: Alpha Carbon Chemistry", unit: "Unit overview"} | _] =
               CourseLinks.search(catalog, "alpha carbon chemistry")
    end

    test "nothing matches unrelated or empty text", %{section: section} do
      catalog = CourseLinks.catalog(section)

      assert CourseLinks.search(catalog, "quantum chromodynamics") == []
      assert CourseLinks.search(catalog, "") == []
    end

    test "unit_item_for finds a unit by its Question Bank number", %{section: section} do
      catalog = CourseLinks.catalog(section)

      assert %{title: "Unit 2: Alpha Carbon Chemistry"} = CourseLinks.unit_item_for(catalog, "2")
      assert CourseLinks.unit_item_for(catalog, "7") == nil
      assert CourseLinks.unit_item_for(catalog, nil) == nil
    end
  end
end
