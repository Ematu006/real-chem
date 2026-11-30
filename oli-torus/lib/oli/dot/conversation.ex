defmodule Oli.Dot.Conversation do
  @moduledoc """
  A saved DOT chat thread, owned by one student within one section.
  """
  use Ecto.Schema
  import Ecto.Changeset

  schema "dot_conversations" do
    field :title, :string, default: "New chat"

    belongs_to :user, Oli.Accounts.User
    belongs_to :section, Oli.Delivery.Sections.Section

    has_many :messages, Oli.Dot.Message

    timestamps(type: :utc_datetime)
  end

  def changeset(conversation, attrs) do
    conversation
    |> cast(attrs, [:title, :user_id, :section_id])
    |> validate_required([:title, :user_id, :section_id])
    |> validate_length(:title, max: 255)
  end
end
