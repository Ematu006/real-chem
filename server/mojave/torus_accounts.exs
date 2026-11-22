# TorusAccounts.apply(spec_path): find or create an open-and-free course section
# from a template (product), then find or create its accounts and enroll them.
# Run inside the app container by add-accounts.sh, which writes the spec:
#
#   {"template": "<product slug>", "title": "...", "start_date": "<ISO 8601>",
#    "end_date": null | "<ISO 8601>",
#    "accounts": [{"role": "instructor" | "student", "email": "...",
#                  "given_name": "...", "family_name": "...", "password": "..."}]}
#
# The section requires enrollment and has self-registration off, so only the
# accounts enrolled here (and admins) can open it. Re-running is safe: the
# section is matched by template + title, accounts by email, and an existing
# account's password is never changed. Prints no passwords, only lines of
#   created|exists <role> <email>     and finally     section <slug>

defmodule TorusAccounts do
  import Ecto.Query

  alias Lti_1p3.Roles.ContextRoles
  alias Oli.Accounts
  alias Oli.Delivery.Sections
  alias Oli.Delivery.Sections.Section
  alias Oli.Repo

  def apply(spec_path) do
    spec = spec_path |> File.read!() |> Jason.decode!()

    template = Sections.get_section_by_slug(spec["template"]) || raise "no template #{spec["template"]}"
    unless template.type == :blueprint, do: raise("#{spec["template"]} is not a template")

    people = Enum.map(spec["accounts"], fn a -> {a, ensure_user(a)} end)

    instructor =
      Enum.find_value(people, fn {a, {_, user}} -> if a["role"] == "instructor", do: user end)

    section = ensure_section(template, spec, instructor)

    Enum.each(people, fn {a, {status, user}} ->
      ensure_enrolled(user, section, role(a["role"]))
      if a["role"] == "instructor", do: ensure_instructor_workspace(user)
      IO.puts("#{status} #{a["role"]} #{user.email}")
    end)

    IO.puts("section #{section.slug}")
  end

  defp role("instructor"), do: :context_instructor
  defp role("student"), do: :context_learner

  defp ensure_user(a) do
    case Accounts.get_independent_user_by_email(a["email"]) do
      nil ->
        attrs = Map.take(a, ["email", "password", "given_name", "family_name"])

        case Accounts.register_independent_user(attrs) do
          {:ok, user} -> {"created", user}
          {:error, cs} -> raise "#{a["email"]}: #{inspect(cs.errors)}"
        end

      user ->
        {"exists", user}
    end
  end

  # Matches what OpenAndFreeController.create does for a product.
  defp ensure_section(template, spec, instructor) do
    title = spec["title"]

    existing =
      Repo.one(
        from s in Section,
          where:
            s.blueprint_id == ^template.id and s.title == ^title and s.type == :enrollable and
              s.status != :deleted,
          limit: 1
      )

    if existing do
      IO.puts("section exists")
      existing
    else
      params = %{
        title: title,
        blueprint_id: template.id,
        type: :enrollable,
        open_and_free: true,
        requires_enrollment: true,
        registration_open: false,
        context_id: UUID.uuid4(),
        start_date: date(spec["start_date"]),
        end_date: date(spec["end_date"]),
        page_prompt_template: Oli.Conversation.DefaultPrompts.get_prompt("page_prompt"),
        analytics_version: :v2
      }

      # With an instructor, this also enrolls them as the section's instructor.
      {:ok, section} = Oli.Delivery.create_from_product(instructor, template, params)
      IO.puts("section created")
      section
    end
  end

  defp date(nil), do: nil

  defp date(iso) do
    {:ok, dt, _} = DateTime.from_iso8601(iso)
    DateTime.truncate(dt, :second)
  end

  # Torus sends a user to the instructor workspace after sign-in only with
  # can_create_sections; otherwise to the student one, which lists only the
  # courses they take as a learner -- an instructor would see nothing there.
  # The same switch as "Can create sections" on the admin user page.
  defp ensure_instructor_workspace(%{can_create_sections: true}), do: :ok

  defp ensure_instructor_workspace(user) do
    {:ok, _} = Accounts.update_user(user, %{can_create_sections: true})
  end

  defp ensure_enrolled(user, section, role) do
    case Sections.get_enrollment(section.slug, user.id) do
      nil -> {:ok, _} = Sections.enroll(user.id, section.id, [ContextRoles.get_role(role)])
      _enrolled -> :ok
    end
  end
end
