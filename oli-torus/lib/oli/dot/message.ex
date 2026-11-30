defmodule Oli.Dot.Message do
  @moduledoc """
  One message in a DOT conversation.

  `blocks` and `meta` use string keys throughout so a message looks the same
  freshly inserted as it does when loaded back from jsonb.
  """
  use Ecto.Schema
  import Ecto.Changeset

  schema "dot_messages" do
    field :role, Ecto.Enum, values: [:user, :assistant]
    field :content, :string, default: ""
    field :blocks, {:array, :map}, default: []
    field :meta, :map, default: %{}
    field :profile_snapshot, :map

    belongs_to :conversation, Oli.Dot.Conversation

    timestamps(type: :utc_datetime)
  end

  def changeset(message, attrs) do
    message
    |> cast(attrs, [:role, :content, :blocks, :meta, :profile_snapshot, :conversation_id])
    |> validate_required([:role, :conversation_id])
    |> foreign_key_constraint(:conversation_id)
    |> ensure_content()
  end

  # Ecto casts "" to nil; the column is NOT NULL and image-only messages have no text.
  defp ensure_content(changeset) do
    case get_field(changeset, :content) do
      nil -> put_change(changeset, :content, "")
      _ -> changeset
    end
  end
end
