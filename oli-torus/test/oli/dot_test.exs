defmodule Oli.DotTest do
  use Oli.DataCase, async: true

  import Oli.Factory

  alias Oli.Dot

  setup do
    %{user: insert(:user), other_user: insert(:user), section: insert(:section)}
  end

  test "creates a conversation titled from the first message", %{user: user, section: section} do
    {:ok, conversation} =
      Dot.create_conversation(user.id, section.id, "  Why does   radius shrink?  ")

    assert conversation.title == "Why does radius shrink?"
  end

  test "image-only first message gets a fallback title", %{user: user, section: section} do
    {:ok, conversation} = Dot.create_conversation(user.id, section.id, "")
    assert conversation.title == "Image question"
  end

  test "long titles are truncated", %{user: user, section: section} do
    {:ok, conversation} = Dot.create_conversation(user.id, section.id, String.duplicate("a", 200))
    assert String.length(conversation.title) == 48
  end

  test "stores messages in order with blocks, meta and profile snapshot", %{
    user: user,
    section: section
  } do
    {:ok, conversation} = Dot.create_conversation(user.id, section.id, "hi")

    {:ok, _} = Dot.add_message(conversation, %{role: :user, content: "hi"})

    {:ok, _} =
      Dot.add_message(conversation, %{
        role: :assistant,
        content: "hello",
        blocks: [%{"type" => "problem_links", "items" => []}],
        meta: %{"topic" => "greeting", "hint_level" => 1},
        profile_snapshot: %{"cluster_key" => "a"}
      })

    assert [user_msg, assistant_msg] = Dot.list_messages(conversation)
    assert user_msg.role == :user
    assert assistant_msg.role == :assistant
    assert assistant_msg.meta["topic"] == "greeting"
    assert [%{"type" => "problem_links"}] = assistant_msg.blocks
    assert assistant_msg.profile_snapshot["cluster_key"] == "a"
  end

  test "conversations are scoped to the owner and section", %{
    user: user,
    other_user: other_user,
    section: section
  } do
    other_section = insert(:section)
    {:ok, conversation} = Dot.create_conversation(user.id, section.id, "mine")

    assert Dot.get_conversation(conversation.id, user.id, section.id).id == conversation.id
    assert Dot.get_conversation(conversation.id, other_user.id, section.id) == nil
    assert Dot.get_conversation(conversation.id, user.id, other_section.id) == nil

    assert [%{id: id}] = Dot.list_conversations(user.id, section.id)
    assert id == conversation.id
    assert Dot.list_conversations(other_user.id, section.id) == []
  end

  test "deleting a conversation deletes its messages", %{user: user, section: section} do
    {:ok, conversation} = Dot.create_conversation(user.id, section.id, "bye")
    {:ok, _} = Dot.add_message(conversation, %{role: :user, content: "bye"})

    {:ok, _} = Dot.delete_conversation(conversation)

    assert Dot.get_conversation(conversation.id, user.id, section.id) == nil
    assert Dot.list_messages(conversation) == []
  end
end
