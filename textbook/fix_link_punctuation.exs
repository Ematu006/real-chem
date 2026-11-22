# Apply build_course.py's glue_link_punctuation to pages already in a project,
# so "(Section 2.7 )" reads "(Section 2.7)" without re-importing the book.
# Torus renders every link as <a>…</a> plus a newline, which shows as a space
# before punctuation; moving the punctuation inside the link removes it.
#
#   docker compose exec -T app bin/oli rpc \
#     'Code.eval_file("/tmp/fix_link_punctuation.exs"); TorusGlue.run("<slug>", "Publish message")'
#
# Safe to re-run: pages that need nothing are left alone. Pass nil instead of
# a message to skip publishing.

defmodule TorusGlue do
  alias Oli.Publishing.{AuthoringResolver, ChangeTracker}

  def run(slug, publish \\ nil) do
    author = Oli.Accounts.get_author_by_email(System.get_env("ADMIN_EMAIL"))

    changed =
      for rev <- AuthoringResolver.all_pages(slug),
          new = fix(rev.content),
          new != rev.content do
        {:ok, _} = ChangeTracker.track_revision(slug, rev, %{content: new, author_id: author.id})
        rev.title
      end

    IO.puts("pages fixed: #{length(changed)}")

    if publish do
      project = Oli.Authoring.Course.get_project_by_slug(slug)
      {:ok, _} = Oli.Publishing.publish_project(project, publish, author.id)
      IO.puts("published: #{publish}")
    end
  end

  def fix(%{} = m), do: m |> Map.new(fn {k, v} -> {k, fix(v)} end) |> glue()
  def fix(l) when is_list(l), do: Enum.map(l, &fix/1)
  def fix(x), do: x

  defp glue(%{"children" => kids} = m) when is_list(kids), do: %{m | "children" => glue_list(kids)}
  defp glue(m), do: m

  defp glue_list([%{"type" => "a", "children" => ac} = a, %{"text" => t} = nxt | rest]) do
    case Regex.run(~r/^[)\].,;:!?]+/, t) do
      [p] ->
        a = %{a | "children" => ac ++ [Map.put(nxt, "text", p)]}
        left = binary_part(t, byte_size(p), byte_size(t) - byte_size(p))
        [a | glue_list(if(left == "", do: rest, else: [%{nxt | "text" => left} | rest]))]

      nil ->
        [a | glue_list([nxt | rest])]
    end
  end

  defp glue_list([h | t]), do: [h | glue_list(t)]
  defp glue_list([]), do: []
end
