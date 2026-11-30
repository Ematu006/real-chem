defmodule Oli.QuestionBank.ProfileRecord do
  @moduledoc """
  Database row holding one student's `Oli.QuestionBank.Profile` for one
  section, plus the in-progress question set (`session`) so a page reload
  resumes where the student left off.
  """

  use Ecto.Schema
  import Ecto.Changeset

  schema "question_bank_profiles" do
    belongs_to :user, Oli.Accounts.User
    belongs_to :section, Oli.Delivery.Sections.Section

    field :data, :map, default: %{}
    field :session, :map, default: %{}

    timestamps(type: :utc_datetime)
  end

  @doc false
  def changeset(record, attrs) do
    record
    |> cast(attrs, [:user_id, :section_id, :data, :session])
    |> validate_required([:user_id, :section_id])
    |> unique_constraint([:user_id, :section_id])
  end
end
