defmodule Oli.Dot do
  @moduledoc """
  Context for the DOT student chat: saved conversation threads and the
  pluggable responder that produces DOT's replies.

  The responder is configurable so the scripted implementation can be replaced
  by an LLM-backed one without touching the UI:

      config :oli, :dot_responder, MyApp.LlmResponder
  """
  import Ecto.Query, warn: false

  alias Oli.Repo
  alias Oli.Dot.{Conversation, Message}

  @title_max 48

  @doc """
  The module that produces DOT replies (see `Oli.Dot.Responder`). Scripted unless
  `DOT_RESPONDER=claude` is set, which selects `Oli.Dot.Responder.Claude`.
  """
  def responder, do: Application.get_env(:oli, :dot_responder, Oli.Dot.Responder.Scripted)

  @doc """
  Whether the adaptive Question Bank is switched on (`QUESTION_BANK_ENABLED=true`).
  Read from config so DOT does not depend on the Question Bank module being compiled in.
  """
  @spec question_bank_enabled?() :: boolean
  def question_bank_enabled?,
    do: Application.get_env(:oli, Oli.QuestionBank, [])[:enabled] == true

  @doc "Most recently active threads for a student in a section."
  def list_conversations(user_id, section_id, limit \\ 50) do
    from(c in Conversation,
      where: c.user_id == ^user_id and c.section_id == ^section_id,
      order_by: [desc: c.updated_at, desc: c.id],
      limit: ^limit
    )
    |> Repo.all()
  end

  @doc "Fetches a thread only if it belongs to the given student and section."
  def get_conversation(id, user_id, section_id) do
    Repo.get_by(Conversation, id: id, user_id: user_id, section_id: section_id)
  end

  def create_conversation(user_id, section_id, title) do
    %Conversation{}
    |> Conversation.changeset(%{
      user_id: user_id,
      section_id: section_id,
      title: title_from(title)
    })
    |> Repo.insert()
  end

  def delete_conversation(%Conversation{} = conversation), do: Repo.delete(conversation)

  def list_messages(%Conversation{id: id}) do
    from(m in Message, where: m.conversation_id == ^id, order_by: [asc: m.id])
    |> Repo.all()
  end

  @doc "Appends a message to a thread and bumps the thread's `updated_at`."
  def add_message(%Conversation{id: conversation_id}, attrs) do
    result =
      %Message{}
      |> Message.changeset(Map.put(attrs, :conversation_id, conversation_id))
      |> Repo.insert()

    with {:ok, _message} <- result do
      now = DateTime.utc_now() |> DateTime.truncate(:second)

      from(c in Conversation, where: c.id == ^conversation_id)
      |> Repo.update_all(set: [updated_at: now])
    end

    result
  end

  @doc "Builds a short thread title from the first message."
  def title_from(text) when is_binary(text) do
    case text |> String.trim() |> String.replace(~r/\s+/, " ") do
      "" -> "Image question"
      trimmed -> String.slice(trimmed, 0, @title_max)
    end
  end

  def title_from(_), do: "New chat"
end
