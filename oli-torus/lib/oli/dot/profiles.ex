defmodule Oli.Dot.Profiles do
  @moduledoc """
  Source of student profiles for DOT.

  The provider is chosen with `config :oli, :dot_profiles, MyProfileSource`. When that is
  not set it follows the Question Bank switch: `Oli.Dot.Profiles.QuestionBank` (built from
  the student's real adaptive history) when `QUESTION_BANK_ENABLED=true`, otherwise
  `Oli.Dot.Profiles.Stub`, a fixture.
  """

  alias Oli.Dot.StudentProfile

  @callback get(user :: map() | nil, section :: map()) :: StudentProfile.t()

  def get(user, section), do: impl().get(user, section)

  @doc "The provider module in use."
  @spec impl() :: module
  def impl, do: Application.get_env(:oli, :dot_profiles) || default_impl()

  @doc "The provider used when none is configured: Question Bank when it is enabled, else the stub."
  @spec default_impl(boolean) :: module
  def default_impl(question_bank_enabled? \\ Oli.Dot.question_bank_enabled?())

  def default_impl(true), do: Oli.Dot.Profiles.QuestionBank
  def default_impl(_), do: Oli.Dot.Profiles.Stub
end

defmodule Oli.Dot.Profiles.Stub do
  @moduledoc """
  Fixture profile used before the real student profile exists. Every student gets
  the same profile; `href` values point at the section's Learn page as placeholders
  until profiles carry real page links.
  """
  @behaviour Oli.Dot.Profiles

  alias Oli.Dot.StudentProfile

  @impl true
  def get(user, section) do
    learn = "/sections/#{section.slug}/learn"

    %StudentProfile{
      user_id: user_id(user),
      cluster_key: "visual-worked-examples",
      learning_style: ["visual", "worked_examples"],
      struggling: [
        %{
          topic: "periodic_table",
          label: "Periodic Trends",
          missed: [
            %{title: "Ranking first ionization energy", unit: "Periodic Trends", href: learn},
            %{title: "Atomic radius across a period", unit: "Periodic Trends", href: learn},
            %{title: "Electronegativity comparisons", unit: "Periodic Trends", href: learn}
          ]
        },
        %{
          topic: "stoichiometry",
          label: "Stoichiometry",
          missed: [
            %{title: "Grams to grams conversions", unit: "Stoichiometry", href: learn},
            %{title: "Limiting reagent", unit: "Stoichiometry", href: learn}
          ]
        },
        %{
          topic: "mechanism",
          label: "Reaction Mechanisms",
          missed: [
            %{title: "SN1 versus SN2", unit: "Organic Mechanisms", href: learn}
          ]
        }
      ]
    }
  end

  # Admins previewing a section have no user.
  defp user_id(%{id: id}), do: id
  defp user_id(_), do: nil
end
