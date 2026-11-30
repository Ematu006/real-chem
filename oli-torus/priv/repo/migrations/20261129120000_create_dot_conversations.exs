defmodule Oli.Repo.Migrations.CreateDotConversations do
  use Ecto.Migration

  def up do
    create table(:dot_conversations) do
      add :title, :string, null: false, default: "New chat"
      add :user_id, references(:users, on_delete: :delete_all), null: false
      add :section_id, references(:sections, on_delete: :delete_all), null: false

      timestamps(type: :utc_datetime)
    end

    create index(:dot_conversations, [:user_id, :section_id, :updated_at])

    create table(:dot_messages) do
      add :conversation_id, references(:dot_conversations, on_delete: :delete_all), null: false
      add :role, :string, null: false
      add :content, :text, null: false, default: ""

      # structured extras rendered under the message (problem links, practice problems, attachments)
      add :blocks, {:array, :map}, null: false, default: []
      # responder bookkeeping (topic, hint level) so the Socratic hint ladder survives reloads
      add :meta, :map, null: false, default: %{}

      # snapshot of the student profile used for this reply, so profiles and responses can be compared later
      add :profile_snapshot, :map

      timestamps(type: :utc_datetime)
    end

    create index(:dot_messages, [:conversation_id, :inserted_at])
  end

  def down do
    drop index(:dot_messages, [:conversation_id, :inserted_at])
    drop table(:dot_messages)

    drop index(:dot_conversations, [:user_id, :section_id, :updated_at])
    drop table(:dot_conversations)
  end
end
