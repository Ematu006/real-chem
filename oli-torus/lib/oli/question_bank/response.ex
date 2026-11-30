defmodule Oli.QuestionBank.Response do
  @moduledoc """
  One answered Question Bank question. An append-only log, kept so the
  profile can be replayed or audited and so instructors can see what the
  adaptation was based on.
  """

  use Ecto.Schema
  import Ecto.Changeset

  schema "question_bank_responses" do
    belongs_to :user, Oli.Accounts.User
    belongs_to :section, Oli.Delivery.Sections.Section

    field :unit, :string
    field :phase, :string
    field :concept, :string
    field :question_key, :string
    field :activity_resource_id, :integer
    field :choice, :string
    field :correct, :boolean
    field :attempts, :integer, default: 1
    field :hints_used, :integer, default: 0
    field :seconds, :integer

    timestamps(type: :utc_datetime, updated_at: false)
  end

  @fields ~w(user_id section_id unit phase concept question_key activity_resource_id choice correct attempts hints_used seconds)a

  @doc false
  def changeset(response, attrs) do
    response
    |> cast(attrs, @fields)
    |> validate_required([
      :user_id,
      :section_id,
      :unit,
      :phase,
      :concept,
      :question_key,
      :correct
    ])
    |> validate_inclusion(:phase, ["diagnostic", "practice", "recheck"])
  end
end
