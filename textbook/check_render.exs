# Render every page of an ingested project server-side and report what
# students would see as errors. Run inside the live node:
#
#   docker cp check_render.exs torus-app-1:/tmp/
#   docker compose exec -T app bin/oli rpc \
#     'Code.eval_file("/tmp/check_render.exs"); TorusCheck.run("<project slug>")'
#
# Reports pages whose HTML contains Torus's "content invalid/unsupported" boxes,
# pages that raise while rendering, and activity references that resolve to
# nothing. Activities themselves render client-side and are not checked here.

defmodule TorusCheck do
  alias Oli.Publishing.AuthoringResolver
  alias Oli.Rendering.{Content, Context}

  def run(slug) do
    pages = AuthoringResolver.all_pages(slug)
    page_slugs = MapSet.new(pages, & &1.slug)
    # Author preview builds internal links without needing a course section.
    context = %Context{mode: :author_preview, project_slug: slug}

    results =
      for rev <- pages do
        model = (rev.content || %{})["model"] || []

        {html, crash} =
          try do
            {model |> content_blocks() |> Enum.map(&render(context, &1)) |> IO.iodata_to_binary(), nil}
          rescue
            e -> {"", Exception.message(e) |> String.slice(0, 200)}
          end

        broken_links =
          Regex.scan(~r{href="/authoring/project/[^/]+/preview/([^"?]*)"}, html)
          |> Enum.map(fn [_, s] -> s end)
          |> Enum.reject(&MapSet.member?(page_slugs, &1))

        errors =
          (Regex.scan(~r/class="content (?:invalid|unsupported)">[^<]*/, html) |> Enum.map(&hd/1)) ++
            Enum.map(broken_links, &"broken internal link -> #{inspect(&1)}")

        refs = activity_ids(model)
        found = if refs == [], do: [], else: AuthoringResolver.from_resource_id(slug, refs)
        missing = length(refs) - Enum.count(found, & &1)

        %{title: rev.title, bytes: byte_size(html), errors: errors, crash: crash,
          refs: length(refs), missing: missing,
          imgs: length(Regex.scan(~r/<img /, html))}
      end

    bad = Enum.filter(results, &(&1.errors != [] or &1.crash != nil or &1.missing > 0))

    IO.puts(
      "pages: #{length(results)}  activity refs: #{Enum.sum(Enum.map(results, & &1.refs))}  " <>
        "images: #{Enum.sum(Enum.map(results, & &1.imgs))}  " <>
        "html: #{div(Enum.sum(Enum.map(results, & &1.bytes)), 1024)} KiB  pages with problems: #{length(bad)}"
    )

    for r <- Enum.take(bad, 25) do
      IO.puts("  #{r.title}: crash=#{inspect(r.crash)} missing_refs=#{r.missing} " <>
                Enum.join(Enum.take(r.errors, 3), " | "))
    end

    :ok
  end

  defp content_blocks(items) do
    Enum.flat_map(items, fn
      %{"type" => "content", "children" => c} -> [c]
      %{"type" => "group", "children" => c} -> content_blocks(c)
      _ -> []
    end)
  end

  defp activity_ids(items) do
    Enum.flat_map(items, fn
      %{"type" => "activity-reference", "activity_id" => id} -> [id]
      %{"type" => "group", "children" => c} -> activity_ids(c)
      _ -> []
    end)
  end

  defp render(context, children), do: Content.render(context, children, Content.Html)
end
