# Local-Docker bootstrap helpers, run inside the app container by
# seed_local.py with `bin/oli rpc` (the same way torus_push.py runs its
# scripts on mojave). Each function is idempotent and prints plain lines the
# driver reads:
#
#   TorusLocal.ingest("/tmp/seed/<digest>.zip", "<project title>")
#       -> "project created <slug>" | "project exists <slug>"
#   TorusLocal.publish("<slug>", "<message>", force?)
#       -> "published <slug>" | "already published <slug>"
#   TorusLocal.ensure_template("<slug>", "<template title>")
#       -> "template created <slug>" | "template exists <slug>"
#   TorusLocal.project_slug("<project title>")  -> "project <slug>" (or "project none")
#
# Course sections and accounts reuse server/mojave/torus_accounts.exs.

defmodule TorusLocal do
  import Ecto.Query

  alias Oli.Authoring.Course.Project
  alias Oli.Delivery.Sections.Section
  alias Oli.Repo

  defp admin! do
    email = System.get_env("ADMIN_EMAIL")
    Oli.Accounts.get_author_by_email(email) || raise "no administrator #{email}: run Oli.Release.setup() first"
  end

  defp find_project(title) do
    Repo.one(from p in Project, where: p.title == ^title and p.status == :active, limit: 1)
  end

  def project_slug(title) do
    case find_project(title) do
      nil -> IO.puts("project none")
      p -> IO.puts("project #{p.slug}")
    end
  end

  def ingest(zip, title) do
    case find_project(title) do
      nil ->
        case Oli.Interop.Ingest.ingest(zip, admin!()) do
          {:ok, project} -> IO.puts("project created #{project.slug}")
          {:error, e} -> raise "ingest failed: #{inspect(e)}"
        end

      p ->
        IO.puts("project exists #{p.slug}")
    end
  end

  def publish(slug, message, force?) do
    project = Oli.Authoring.Course.get_project_by_slug(slug) || raise "no project #{slug}"

    if force? or is_nil(Oli.Publishing.get_latest_published_publication_by_slug(slug)) do
      {:ok, _} = Oli.Publishing.publish_project(project, message, admin!().id)
      IO.puts("published #{slug}")
    else
      IO.puts("already published #{slug}")
    end
  end

  def ensure_template(slug, title) do
    project = Oli.Authoring.Course.get_project_by_slug(slug) || raise "no project #{slug}"

    existing =
      Repo.one(
        from s in Section,
          where: s.type == :blueprint and s.base_project_id == ^project.id and s.title == ^title and s.status != :deleted,
          limit: 1
      )

    if existing do
      IO.puts("template exists #{existing.slug}")
    else
      {:ok, bp} = Oli.Delivery.Sections.Blueprint.create_blueprint(slug, title, nil)
      IO.puts("template created #{bp.slug}")
    end
  end
end
