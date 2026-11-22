# Create or update the questions of CHEM 8C question banks (toruspack's
# bank.json files) in a Torus project. torus_push.py copies this file into the
# app container and runs, inside the live node with `bin/oli rpc`,
#
#   TorusQB.sync("<project slug>", ["/tmp/qb/ch20/bank_x/bank.json", ...])
#
# then torus_layout.exs, which places the questions on pages.
#
# Every question is an activity whose revision carries legacy.id =
# "qb:<bank id>:<question>" and legacy.path = the content hash toruspack
# computed, so a re-run updates the same activity and skips unchanged ones.
# Practice and homework questions are embedded activities. Exam questions go to
# the Activity Bank, tagged with their exam ("Exam 1") and unit ("8C Unit 3")
# so the Unit Checkpoints can draw them.
#
# Questions that disappeared from a bank are marked deleted, not removed.

defmodule TorusQB do
  alias Oli.Authoring.Course
  alias Oli.Authoring.Editing.ActivityEditor
  alias Oli.Publishing.{AuthoringResolver, ChangeTracker}
  alias Oli.Resources.ResourceType

  def sync(project_slug, paths) do
    author = Oli.Accounts.get_author_by_email(System.get_env("ADMIN_EMAIL"))
    project = Course.get_project_by_slug(project_slug) || raise "no project #{project_slug}"

    for path <- paths do
      push = path |> File.read!() |> Jason.decode!()
      report = sync_bank(project, author, push)
      IO.puts(format(push["bank"], report))
    end

    :ok
  end

  defp sync_bank(project, author, %{"bank" => bank, "activities" => activities}) do
    slug = project.slug
    index = index(slug)
    exam? = bank["kind"] == "exam"
    scope = if exam?, do: :banked, else: :embedded
    exam_tags = if exam?, do: [ensure_tag(project, author, bank["tag"])], else: []

    results =
      for a <- activities do
        tags =
          if exam? and a["unit"],
            do: exam_tags ++ [ensure_tag(project, author, "8C Unit #{a["unit"]}")],
            else: exam_tags

        sync_activity(slug, author, index[a["key"]], a, scope, tags)
      end

    keys = MapSet.new(activities, & &1["key"])

    retired =
      for {key, rev} <- index,
          String.starts_with?(key, "qb:#{bank["id"]}:"),
          not MapSet.member?(keys, key),
          not rev.deleted do
        {:ok, _} = ChangeTracker.track_revision(slug, rev, %{deleted: true, author_id: author.id})
        key
      end

    %{actions: Enum.frequencies_by(results, &elem(&1, 0)), retired: length(retired)}
  end

  defp sync_activity(slug, author, nil, a, scope, tag_ids) do
    {:ok, {rev, _}} =
      ActivityEditor.create(slug, "oli_multiple_choice", author, a["content"], [],
        Atom.to_string(scope), a["title"], %{}, tag_ids)

    {:ok, rev} =
      ChangeTracker.track_revision(slug, rev, %{
        legacy: %{id: a["key"], path: a["hash"]},
        author_id: author.id
      })

    {:created, rev.resource_id}
  end

  defp sync_activity(slug, author, rev, a, scope, tag_ids) do
    same? =
      rev.legacy.path == a["hash"] and rev.title == a["title"] and rev.scope == scope and
        Enum.sort(rev.tags || []) == Enum.sort(tag_ids) and not rev.deleted

    if same? do
      {:unchanged, rev.resource_id}
    else
      {:ok, _} =
        ChangeTracker.track_revision(slug, rev, %{
          content: a["content"],
          title: a["title"],
          scope: scope,
          tags: tag_ids,
          deleted: false,
          legacy: %{id: a["key"], path: a["hash"]},
          author_id: author.id
        })

      {:updated, rev.resource_id}
    end
  end

  def ensure_tag(project, author, title) do
    found =
      AuthoringResolver.all_revisions(project.slug)
      |> Enum.find(&(&1.resource_type_id == ResourceType.id_for_tag() and &1.title == title and not &1.deleted))

    case found do
      nil ->
        {:ok, %{revision: rev}} =
          Course.create_and_attach_resource(project, %{
            title: title,
            resource_type_id: ResourceType.id_for_tag(),
            author_id: author.id,
            content: %{},
            children: [],
            objectives: %{},
            tags: []
          })

        {:ok, rev} = ChangeTracker.track_revision(project.slug, rev)
        rev.resource_id

      rev ->
        rev.resource_id
    end
  end

  defp index(slug) do
    AuthoringResolver.all_revisions(slug)
    |> Enum.filter(&(&1.legacy && String.starts_with?(&1.legacy.id || "", "qb:")))
    |> Map.new(&{&1.legacy.id, &1})
  end

  defp format(bank, r) do
    acts = Enum.map_join(r.actions, ", ", fn {k, n} -> "#{n} #{k}" end)
    "#{bank["id"]}: #{acts}#{if r.retired > 0, do: ", #{r.retired} retired", else: ""} (#{bank["kind"]})"
  end
end
