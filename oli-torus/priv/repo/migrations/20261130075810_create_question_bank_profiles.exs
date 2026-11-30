defmodule Oli.Repo.Migrations.CreateQuestionBankProfiles do
  use Ecto.Migration

  def up do
    create table(:question_bank_profiles) do
      add :user_id, references(:users, on_delete: :delete_all), null: false
      add :section_id, references(:sections, on_delete: :delete_all), null: false
      add :data, :map, null: false, default: %{}
      add :session, :map, null: false, default: %{}

      timestamps(type: :utc_datetime)
    end

    create unique_index(:question_bank_profiles, [:user_id, :section_id])

    create table(:question_bank_responses) do
      add :user_id, references(:users, on_delete: :delete_all), null: false
      add :section_id, references(:sections, on_delete: :delete_all), null: false
      add :unit, :string, null: false
      add :phase, :string, null: false
      add :concept, :string, null: false
      add :question_key, :string, null: false
      add :activity_resource_id, :bigint
      add :choice, :string
      add :correct, :boolean, null: false
      add :attempts, :integer, null: false, default: 1
      add :hints_used, :integer, null: false, default: 0
      add :seconds, :integer

      timestamps(type: :utc_datetime, updated_at: false)
    end

    create index(:question_bank_responses, [:user_id, :section_id, :unit])
    create index(:question_bank_responses, [:section_id, :concept])
  end

  def down do
    drop index(:question_bank_responses, [:section_id, :concept])
    drop index(:question_bank_responses, [:user_id, :section_id, :unit])
    drop table(:question_bank_responses)

    drop index(:question_bank_profiles, [:user_id, :section_id])
    drop table(:question_bank_profiles)
  end
end
