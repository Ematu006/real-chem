defmodule Oli.DotTestCourse do
  @moduledoc """
  A small CHEM 8C-shaped section for DOT tests:

      Root
      └── Unit 2: Alpha Carbon Chemistry       (matches Question Bank unit 2)
          └── Chapter 22
              ├── Aldol Reactions
              └── Enols and Enolates
      └── Appendix                              (no Question Bank unit)
          └── Periodic Trends Page
  """

  import Oli.Factory

  alias Oli.Delivery.Sections
  alias Oli.Delivery.Sections.PostProcessing
  alias Oli.Resources.ResourceType

  @doc "Creates the section. Returns `%{section: section, pages: %{key => revision}, unit: revision}`."
  def create do
    author = insert(:author)
    project = insert(:project, authors: [author])

    aldol = page("Aldol Reactions")
    enols = page("Enols and Enolates")
    periodic = page("Periodic Trends Page")

    chapter = container("Chapter 22", [aldol.resource_id, enols.resource_id])
    unit = container("Unit 2: Alpha Carbon Chemistry", [chapter.resource_id])
    appendix = container("Appendix", [periodic.resource_id])
    root = container("Root Container", [unit.resource_id, appendix.resource_id])

    revisions = [aldol, enols, periodic, chapter, unit, appendix, root]

    Enum.each(revisions, fn revision ->
      insert(:project_resource, %{project_id: project.id, resource_id: revision.resource_id})
    end)

    publication = insert(:publication, %{project: project, root_resource_id: root.resource_id})

    Enum.each(revisions, fn revision ->
      insert(:published_resource, %{
        publication: publication,
        resource: revision.resource,
        revision: revision,
        author: author
      })
    end)

    section =
      insert(:section,
        base_project: project,
        title: "CHEM 8C",
        start_date: ~U[2023-10-30 20:00:00Z],
        analytics_version: :v2,
        open_and_free: true,
        lti_1p3_deployment: nil,
        lti_1p3_deployment_id: nil
      )

    {:ok, section} = Sections.create_section_resources(section, publication)
    {:ok, _} = Sections.rebuild_contained_pages(section)
    section = PostProcessing.apply(section, :all)

    %{
      section: section,
      unit: unit,
      pages: %{aldol: aldol, enols: enols, periodic: periodic}
    }
  end

  defp page(title) do
    insert(:revision,
      resource_type_id: ResourceType.get_id_by_type("page"),
      title: title,
      duration_minutes: 10
    )
  end

  defp container(title, children) do
    insert(:revision, %{
      resource_type_id: ResourceType.get_id_by_type("container"),
      children: children,
      title: title
    })
  end
end
