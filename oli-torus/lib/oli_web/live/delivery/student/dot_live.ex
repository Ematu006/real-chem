defmodule OliWeb.Delivery.Student.DotLive do
  @moduledoc """
  DOT: a Claude / ChatGPT-style chemistry chat for students.

  Replies come from `Oli.Dot.responder/0` (scripted for now), are tailored with the
  student's `Oli.Dot.Profiles` profile, and are streamed into the page chunk by chunk.
  Threads are saved per student and section.
  """
  use OliWeb, :live_view

  alias Oli.Dot
  alias Oli.Dot.{Markdown, Profiles, StudentProfile}

  @chunk_interval_ms 30
  @thinking_delay_ms 450
  @chunk_size 3

  @starter_prompts [
    "Why does atomic radius decrease across a period?",
    "Help me with a limiting reagent problem",
    "Is this SN1 or SN2? Walk me through it",
    "Give me a new gas law practice problem"
  ]

  def mount(_params, _session, socket) do
    user = socket.assigns.ctx.user
    section = socket.assigns.section

    {:ok,
     socket
     |> assign(
       active_tab: :dot,
       conversations: Dot.list_conversations(user.id, section.id),
       conversation: nil,
       messages: [],
       streaming: nil,
       starter_prompts: @starter_prompts
     )
     |> allow_upload(:attachment,
       accept: ~w(.png .jpg .jpeg .webp),
       max_entries: 1,
       max_file_size: 8_000_000
     )}
  end

  # ---- events ------------------------------------------------------------

  def handle_event("validate", _params, socket), do: {:noreply, socket}

  def handle_event("send", %{"dot" => %{"message" => message}}, socket),
    do: send_message(socket, message)

  def handle_event("starter", %{"prompt" => prompt}, socket), do: send_message(socket, prompt)

  def handle_event("cancel_upload", %{"ref" => ref}, socket),
    do: {:noreply, cancel_upload(socket, :attachment, ref)}

  def handle_event("new_chat", _params, socket) do
    {:noreply, socket |> stop_stream() |> assign(conversation: nil, messages: [])}
  end

  def handle_event("open_thread", %{"id" => id}, socket) do
    user = socket.assigns.ctx.user
    section = socket.assigns.section

    with {int_id, ""} <- Integer.parse(id),
         %{} = conversation <- Dot.get_conversation(int_id, user.id, section.id) do
      {:noreply,
       socket
       |> stop_stream()
       |> assign(conversation: conversation, messages: Dot.list_messages(conversation))}
    else
      _ -> {:noreply, socket}
    end
  end

  def handle_event("delete_thread", %{"id" => id}, socket) do
    user = socket.assigns.ctx.user
    section = socket.assigns.section

    with {int_id, ""} <- Integer.parse(id),
         %{} = conversation <- Dot.get_conversation(int_id, user.id, section.id),
         {:ok, _} <- Dot.delete_conversation(conversation) do
      socket =
        if socket.assigns.conversation && socket.assigns.conversation.id == int_id do
          socket |> stop_stream() |> assign(conversation: nil, messages: [])
        else
          socket
        end

      {:noreply, refresh_conversations(socket)}
    else
      _ -> {:noreply, socket}
    end
  end

  # ---- streaming ---------------------------------------------------------

  def handle_info({:dot_tick, ref}, %{assigns: %{streaming: %{ref: ref} = stream}} = socket) do
    case stream.chunks do
      [] ->
        {:noreply, finish_stream(socket, stream)}

      [chunk | rest] ->
        stream = %{stream | chunks: rest, shown: stream.shown <> chunk}
        socket = assign(socket, streaming: stream)

        if rest == [] do
          {:noreply, finish_stream(socket, stream)}
        else
          Process.send_after(self(), {:dot_tick, ref}, @chunk_interval_ms)
          {:noreply, socket}
        end
    end
  end

  # Tick from a stream that was cancelled (new chat / switched thread).
  def handle_info({:dot_tick, _ref}, socket), do: {:noreply, socket}

  defp send_message(%{assigns: %{streaming: %{}}} = socket, _message), do: {:noreply, socket}

  defp send_message(socket, message) do
    message = String.trim(message || "")
    attachments = consume_attachments(socket)

    if message == "" and attachments == [] do
      {:noreply, socket}
    else
      deliver(socket, message, attachments)
    end
  end

  defp deliver(socket, message, attachments) do
    user = socket.assigns.ctx.user
    section = socket.assigns.section
    {last_topic, last_level} = last_turn(socket.assigns.messages)
    profile = Profiles.get(user, section)

    with {:ok, conversation} <- ensure_conversation(socket, message),
         {:ok, user_message} <-
           Dot.add_message(conversation, %{
             role: :user,
             content: message,
             blocks: Enum.map(attachments, &%{"type" => "attachment", "name" => &1})
           }),
         {:ok, response} <-
           Dot.responder().respond(message, %{
             profile: profile,
             section_slug: section.slug,
             has_image: attachments != [],
             last_topic: last_topic,
             last_level: last_level
           }) do
      ref = make_ref()
      Process.send_after(self(), {:dot_tick, ref}, @thinking_delay_ms)

      {:noreply,
       socket
       |> assign(
         conversation: conversation,
         messages: socket.assigns.messages ++ [user_message],
         streaming: %{
           ref: ref,
           conversation: conversation,
           chunks: chunk_text(response.text),
           shown: "",
           response: response,
           profile: profile
         }
       )
       |> refresh_conversations()}
    else
      _ -> {:noreply, put_flash(socket, :error, "DOT couldn't send that message. Please try again.")}
    end
  end

  defp finish_stream(socket, %{response: response, conversation: conversation, profile: profile}) do
    {:ok, assistant_message} =
      Dot.add_message(conversation, %{
        role: :assistant,
        content: response.text,
        blocks: response.blocks,
        meta: %{"topic" => response.topic, "hint_level" => response.hint_level},
        profile_snapshot: StudentProfile.snapshot(profile)
      })

    socket
    |> assign(messages: socket.assigns.messages ++ [assistant_message], streaming: nil)
    |> refresh_conversations()
  end

  defp stop_stream(socket), do: assign(socket, streaming: nil)

  # Splits text into small word groups so the reply appears progressively,
  # the same way tokens arrive from a real model stream.
  defp chunk_text(text) do
    ~r/\S+\s*/
    |> Regex.scan(text)
    |> List.flatten()
    |> Enum.chunk_every(@chunk_size)
    |> Enum.map(&Enum.join/1)
  end

  defp consume_attachments(socket) do
    consume_uploaded_entries(socket, :attachment, fn _meta, entry ->
      # The image is not stored yet; only its name is kept on the message.
      {:ok, entry.client_name}
    end)
  end

  defp ensure_conversation(%{assigns: %{conversation: %{} = conversation}}, _message),
    do: {:ok, conversation}

  defp ensure_conversation(socket, message) do
    Dot.create_conversation(
      socket.assigns.ctx.user.id,
      socket.assigns.section.id,
      message
    )
  end

  defp refresh_conversations(socket) do
    assign(
      socket,
      :conversations,
      Dot.list_conversations(socket.assigns.ctx.user.id, socket.assigns.section.id)
    )
  end

  defp last_turn(messages) do
    messages
    |> Enum.reverse()
    |> Enum.find(&(&1.role == :assistant))
    |> case do
      nil -> {nil, nil}
      message -> {message.meta["topic"], message.meta["hint_level"]}
    end
  end

  # ---- render ------------------------------------------------------------

  def render(assigns) do
    ~H"""
    <div class="flex h-[calc(100dvh-5rem)] min-h-[560px] w-full text-Text-text-high dark:text-white">
      <aside
        id="dot-threads"
        class="hidden w-64 shrink-0 flex-col gap-2 border-r border-Border-border-subtle p-3 md:flex"
        aria-label="Your DOT chats"
      >
        <button
          type="button"
          phx-click="new_chat"
          class="flex items-center gap-2 rounded-lg border border-Border-border-default px-3 py-2 text-sm font-semibold hover:bg-black/5 dark:hover:bg-white/10"
        >
          <span aria-hidden="true">+</span> New chat
        </button>

        <p :if={@conversations == []} class="px-1 pt-2 text-xs text-Text-text-low">
          Your chats with DOT will show up here.
        </p>

        <ul class="flex-1 space-y-1 overflow-y-auto">
          <li :for={conversation <- @conversations} class="group flex items-center gap-1">
            <button
              type="button"
              phx-click="open_thread"
              phx-value-id={conversation.id}
              class={[
                "min-w-0 flex-1 truncate rounded-lg px-3 py-2 text-left text-sm hover:bg-black/5 dark:hover:bg-white/10",
                @conversation && @conversation.id == conversation.id &&
                  "bg-black/5 font-semibold dark:bg-white/10"
              ]}
            >
              {conversation.title}
            </button>
            <button
              type="button"
              phx-click="delete_thread"
              phx-value-id={conversation.id}
              data-confirm="Delete this chat?"
              aria-label={"Delete chat #{conversation.title}"}
              class="shrink-0 rounded px-2 py-1 text-xs text-Text-text-low opacity-0 hover:text-Text-text-high focus:opacity-100 group-hover:opacity-100"
            >
              Delete
            </button>
          </li>
        </ul>
      </aside>

      <section class="flex min-w-0 flex-1 flex-col" aria-label="Chat with DOT">
        <header class="flex items-center justify-between border-b border-Border-border-subtle px-4 py-3 md:hidden">
          <h1 class="text-base font-semibold">DOT</h1>
          <button
            type="button"
            phx-click="new_chat"
            class="rounded-lg border border-Border-border-default px-3 py-1.5 text-sm font-semibold"
          >
            New chat
          </button>
        </header>

        <div
          id="dot-messages"
          phx-hook="DotChatScroll"
          class="flex-1 overflow-y-auto px-4 py-6"
          role="log"
          aria-live="polite"
        >
          <div class="mx-auto flex w-full max-w-3xl flex-col gap-6">
            <.empty_state
              :if={@messages == [] and is_nil(@streaming)}
              starter_prompts={@starter_prompts}
            />

            <.chat_turn :for={message <- @messages} message={message} />

            <.streaming_turn :if={@streaming} streaming={@streaming} />
          </div>
        </div>

        <div class="px-4 pb-4 pt-2">
          <form
            id="dot-form"
            phx-submit="send"
            phx-change="validate"
            class="mx-auto w-full max-w-3xl rounded-2xl border border-Border-border-default bg-white p-2 shadow-sm dark:bg-[#2f3147]"
          >
            <div :if={@uploads.attachment.entries != []} class="flex flex-wrap gap-2 px-1 pb-2">
              <div
                :for={entry <- @uploads.attachment.entries}
                class="flex items-center gap-2 rounded-lg border border-Border-border-subtle p-1 pr-2 text-xs"
              >
                <.live_img_preview entry={entry} class="h-10 w-10 rounded object-cover" />
                <span class="max-w-[10rem] truncate">{entry.client_name}</span>
                <button
                  type="button"
                  phx-click="cancel_upload"
                  phx-value-ref={entry.ref}
                  aria-label={"Remove #{entry.client_name}"}
                  class="px-1 text-base leading-none text-Text-text-low hover:text-Text-text-high"
                >
                  &times;
                </button>
              </div>
            </div>

            <p
              :for={error <- upload_errors(@uploads.attachment)}
              class="px-2 pb-1 text-xs text-red-600"
              role="alert"
            >
              {upload_error_message(error)}
            </p>

            <div class="flex items-end gap-2">
              <label
                class="flex h-9 w-9 shrink-0 cursor-pointer items-center justify-center rounded-lg hover:bg-black/5 focus-within:ring-2 dark:hover:bg-white/10"
                title="Attach an image"
              >
                <span class="sr-only">Attach an image</span>
                <.live_file_input upload={@uploads.attachment} class="sr-only" />
                <svg
                  aria-hidden="true"
                  width="18"
                  height="18"
                  viewBox="0 0 24 24"
                  fill="none"
                  stroke="currentColor"
                  stroke-width="2"
                  stroke-linecap="round"
                  stroke-linejoin="round"
                >
                  <path d="m21.4 11.1-9.2 9.2a6 6 0 0 1-8.5-8.5l9.2-9.2a4 4 0 0 1 5.7 5.7l-9.2 9.2a2 2 0 0 1-2.8-2.8l8.5-8.5" />
                </svg>
              </label>

              <textarea
                id="dot-input"
                name="dot[message]"
                rows="1"
                phx-hook="DotComposer"
                phx-debounce="blur"
                placeholder="Ask DOT about chemistry"
                aria-label="Message DOT"
                class="max-h-40 min-h-[2.25rem] flex-1 resize-none border-0 bg-transparent px-1 py-2 text-sm focus:ring-0"
              ></textarea>

              <button
                type="submit"
                disabled={@streaming != nil}
                aria-label="Send message"
                class="flex h-9 w-9 shrink-0 items-center justify-center rounded-lg bg-[#2f3147] text-white hover:opacity-90 disabled:opacity-40 dark:bg-white dark:text-black"
              >
                <svg
                  aria-hidden="true"
                  width="16"
                  height="16"
                  viewBox="0 0 24 24"
                  fill="none"
                  stroke="currentColor"
                  stroke-width="2.5"
                  stroke-linecap="round"
                  stroke-linejoin="round"
                >
                  <path d="M12 19V5M5 12l7-7 7 7" />
                </svg>
              </button>
            </div>
          </form>
          <p class="mx-auto mt-2 max-w-3xl text-center text-xs text-Text-text-low">
            DOT is in scripted preview: replies come from set responses, not an AI model yet.
          </p>
        </div>
      </section>
    </div>
    """
  end

  attr :starter_prompts, :list, required: true

  defp empty_state(assigns) do
    ~H"""
    <div class="flex flex-col items-center gap-6 pt-12 text-center">
      <img src="/images/assistant/footer_dot_ai.png" alt="" class="h-14 w-14 rounded-full" />
      <div>
        <h1 class="text-2xl font-semibold">What are you working on?</h1>
        <p class="mt-1 text-sm text-Text-text-low">
          Ask a chemistry question, attach a mechanism, or ask for a new practice problem.
        </p>
      </div>
      <div class="grid w-full gap-2 sm:grid-cols-2">
        <button
          :for={prompt <- @starter_prompts}
          type="button"
          phx-click="starter"
          phx-value-prompt={prompt}
          class="rounded-xl border border-Border-border-default px-4 py-3 text-left text-sm hover:bg-black/5 dark:hover:bg-white/10"
        >
          {prompt}
        </button>
      </div>
    </div>
    """
  end

  attr :message, :map, required: true

  defp chat_turn(%{message: %{role: :user}} = assigns) do
    ~H"""
    <div class="flex flex-col items-end gap-2">
      <div
        :for={%{"type" => "attachment", "name" => name} <- @message.blocks}
        class="rounded-lg border border-Border-border-subtle px-3 py-1 text-xs"
      >
        Image: {name}
      </div>
      <div
        :if={@message.content != ""}
        class="max-w-[85%] whitespace-pre-wrap rounded-2xl bg-[#edeef7] px-4 py-2 text-sm dark:bg-[#2f3147]"
      >
        {@message.content}
      </div>
    </div>
    """
  end

  defp chat_turn(assigns) do
    ~H"""
    <div id={"dot-msg-#{@message.id}"} class="flex gap-3" phx-hook="EvaluateMathJaxExpressions">
      <img src="/images/assistant/footer_dot_ai.png" alt="DOT" class="mt-1 h-8 w-8 rounded-full" />
      <div class="min-w-0 flex-1 space-y-3">
        <div class="chat-message text-sm leading-relaxed [&_p]:mb-3 [&_ul]:mb-3 [&_ul]:list-disc [&_ul]:pl-5 [&_ol]:mb-3 [&_ol]:list-decimal [&_ol]:pl-5">
          {raw(Markdown.to_html(@message.content))}
        </div>
        <.block :for={block <- @message.blocks} block={block} />
      </div>
    </div>
    """
  end

  attr :streaming, :map, required: true

  # While streaming, text is shown as-is; once finished it is replaced by the
  # rendered message (Markdown + MathJax).
  defp streaming_turn(assigns) do
    ~H"""
    <div id="dot-streaming" class="flex gap-3">
      <img src="/images/assistant/footer_dot_ai.png" alt="DOT" class="mt-1 h-8 w-8 rounded-full" />
      <div class="min-w-0 flex-1 whitespace-pre-wrap text-sm leading-relaxed">
        <span :if={@streaming.shown == ""} class="text-Text-text-low">DOT is thinking...</span>{@streaming.shown}
      </div>
    </div>
    """
  end

  attr :block, :map, required: true

  defp block(%{block: %{"type" => "problem_links"}} = assigns) do
    ~H"""
    <div class="rounded-xl border border-Border-border-default p-3">
      <h3 class="mb-2 text-xs font-semibold uppercase tracking-wide text-Text-text-low">
        {@block["heading"]}
      </h3>
      <ul class="space-y-1">
        <li :for={item <- @block["items"]}>
          <.link navigate={item["href"]} class="text-sm font-semibold text-Text-text-button hover:underline">
            {item["title"]}
          </.link>
          <span class="text-xs text-Text-text-low">{item["unit"]}</span>
        </li>
      </ul>
    </div>
    """
  end

  defp block(%{block: %{"type" => "practice_problem"}} = assigns) do
    ~H"""
    <div class="rounded-xl border border-Border-border-default p-3">
      <h3 class="mb-2 text-xs font-semibold uppercase tracking-wide text-Text-text-low">
        {@block["title"]}
      </h3>
      <div class="chat-message text-sm">{raw(Markdown.to_html(@block["prompt"]))}</div>
      <details class="mt-2">
        <summary class="cursor-pointer text-sm font-semibold">Show answer</summary>
        <div class="chat-message mt-2 text-sm">{raw(Markdown.to_html(@block["answer"]))}</div>
      </details>
    </div>
    """
  end

  defp block(assigns), do: ~H""

  defp upload_error_message(:too_large), do: "That image is too large (8 MB max)."
  defp upload_error_message(:not_accepted), do: "Attach a PNG, JPG or WEBP image."
  defp upload_error_message(:too_many_files), do: "Attach one image at a time."
  defp upload_error_message(_), do: "That image couldn't be attached."
end
