defmodule Oli.Dot.Responder.Claude do
  @moduledoc """
  DOT replies written by Claude, grounded in the student's real profile.

  Off by default. Turn it on with `DOT_RESPONDER=claude` (see `config/runtime.exs`);
  it then needs `ANTHROPIC_API_KEY` in the environment. The key is read from the
  environment at call time and is never stored in the repo, a config file or the
  database. `DOT_MODEL` overrides the model (default `claude-sonnet-5-5`).

  **It never fails the chat.** With no key, an attached image (the message carries only
  the file name, not pixels), an HTTP error, a timeout or an empty answer it returns the
  `Oli.Dot.Responder.Scripted` reply instead.

  What the model is given:

    * the student's profile as facts (`Oli.Dot.ProfileNarrative.prompt_context/1`): weak
      concepts with mastery and the questions still missed, strengths, learning style,
      accuracy by unit. It is told to describe these naturally and not to invent history;
    * the hint level (1 guiding questions, 2 hint, 3 full worked solution), taken from the
      scripted ladder so the Socratic progression is the same in both modes;
    * the real course pages and Question Bank problems found for the message
      (`Oli.Dot.Links.suggest/4`), as the only links it may use;
    * the last few turns of the thread.

  Links are checked afterwards: any Markdown link in the reply whose target is not one of
  the suggested paths is reduced to its text, so the model cannot send a student to a
  made-up or external URL. The link cards under the reply (`blocks`) are built by DOT from
  real data, not by the model.
  """

  @behaviour Oli.Dot.Responder

  require Logger

  alias Oli.Dot.{Links, ProfileNarrative}
  alias Oli.Dot.Responder.Scripted
  alias Oli.HTTP

  @api_url "https://api.anthropic.com/v1/messages"
  @api_version "2023-06-01"
  @default_model "claude-sonnet-5-5"
  @max_tokens 900
  @timeout_ms 30_000

  @impl true
  def respond(message, context) do
    scripted = Scripted.respond(message, context)

    with {:ok, baseline} <- scripted,
         false <- Map.get(context, :has_image, false),
         key when is_binary(key) <- api_key(),
         {:ok, text} <- ask(key, message, context, baseline) do
      {:ok, %{baseline | text: sanitize_links(text, context), blocks: blocks(baseline, context)}}
    else
      {:error, reason} ->
        Logger.warning("DOT is replying from the script instead of Claude: #{summary(reason)}")
        scripted

      _no_key_or_image ->
        scripted
    end
  end

  @doc "The API key from `ANTHROPIC_API_KEY`, or `nil` when unset or blank."
  @spec api_key() :: String.t() | nil
  def api_key do
    case System.get_env("ANTHROPIC_API_KEY") do
      nil -> nil
      key -> if String.trim(key) == "", do: nil, else: String.trim(key)
    end
  end

  @doc "The system prompt for this turn (public so tests can check the profile reaches the model)."
  @spec system_prompt(map, map) :: String.t()
  def system_prompt(context, baseline) do
    profile = Map.fetch!(context, :profile)

    """
    You are DOT, the AI tutor inside a CHEM 8C (Organic Chemistry III, UC Riverside) course.

    Teach Socratically. The current hint level is #{baseline.hint_level} of 3: level 1 means guiding questions only, level 2 means a concrete hint and one question, level 3 means a full worked solution. Stay at that level unless the student clearly asks for more.

    ADAPT EVERY EXPLANATION to how this student learns. The profile below lists their primary and secondary learning types, an AI summary of how they learn best, concrete tutoring guidance and the struggles DOT has noticed in chat. Follow that guidance in the shape of your answer (for example, lead with a worked example, a mechanism, a drawing to sketch or an analogy as it says). When the student's own request for a format conflicts with it, do what they ask. If no learning type is listed yet, explain clearly and do not guess one.

    Personalise with the student's real history below. When they ask where they are weak or how they learn, explain it in your own words from these facts, name the specific concepts and questions, and say what to do next. Never invent history, scores or weaknesses that are not listed. If there is no history, say so and suggest taking a Question Bank diagnostic.

    STUDENT PROFILE
    #{ProfileNarrative.prompt_context(profile)}

    LINKS YOU MAY USE (exact paths only; never write any other link or URL)
    #{link_list(context)}

    Format: Markdown. Write math as \\( ... \\) inline or $$ ... $$ for display, and chemistry as \\ce{...}. Link with [text](path). Keep replies under about 250 words.
    """
  end

  # --- request --------------------------------------------------------------

  defp ask(key, message, context, baseline) do
    body = %{
      model: System.get_env("DOT_MODEL") || @default_model,
      max_tokens: @max_tokens,
      system: system_prompt(context, baseline),
      messages: messages(context, message)
    }

    headers = [
      {"content-type", "application/json"},
      {"x-api-key", key},
      {"anthropic-version", @api_version}
    ]

    case HTTP.http().post(@api_url, Jason.encode!(body), headers, recv_timeout: @timeout_ms) do
      {:ok, %{status_code: 200, body: response}} -> parse(response)
      {:ok, %{status_code: status}} -> {:error, {:http_status, status}}
      {:error, reason} -> {:error, reason}
    end
  end

  defp parse(response) do
    with {:ok, %{"content" => content}} when is_list(content) <- Jason.decode(response),
         text when text != "" <- content |> Enum.map_join("", &block_text/1) |> String.trim() do
      {:ok, text}
    else
      _ -> {:error, :empty_or_unreadable_response}
    end
  end

  defp block_text(%{"type" => "text", "text" => text}) when is_binary(text), do: text
  defp block_text(_), do: ""

  # The Messages API wants alternating roles that start with the user.
  defp messages(context, message) do
    history =
      context
      |> Map.get(:history, [])
      |> Enum.map(&%{role: to_string(&1.role), content: String.trim(&1.content || "")})
      |> Enum.reject(&(&1.content == ""))

    (history ++ [%{role: "user", content: message}])
    |> Enum.reduce([], fn
      %{role: role} = turn, [%{role: role} = last | rest] ->
        [%{last | content: last.content <> "\n\n" <> turn.content} | rest]

      turn, acc ->
        [turn | acc]
    end)
    |> Enum.reverse()
    |> Enum.drop_while(&(&1.role != "user"))
  end

  # --- links ----------------------------------------------------------------

  defp link_list(context) do
    case suggestion(context) do
      %{pages: [], practice: []} ->
        "(none for this message)"

      %{pages: pages, practice: practice} ->
        Enum.map_join(pages ++ practice, "\n", &"- #{&1["title"]} (#{&1["unit"]}): #{&1["href"]}")
    end
  end

  defp suggestion(context),
    do: Map.get(context, :suggestion) || %{pages: [], practice: []}

  defp markdown_link_regex, do: ~r/!?\[([^\]]*)\]\(([^)\s]*)\)/

  # Keep only links DOT itself suggested; anything else becomes plain text.
  defp sanitize_links(text, context) do
    allowed = context |> suggestion() |> Links.hrefs() |> MapSet.new()

    Regex.replace(markdown_link_regex(), text, fn whole, title, href ->
      case MapSet.member?(allowed, href) and not String.starts_with?(whole, "!") do
        true -> whole
        false -> title
      end
    end)
  end

  # Link cards built from real data: the scripted profile links, plus course
  # links under a profile summary (the scripted reply links those inline, the
  # model's reply may not).
  defp blocks(baseline, context) do
    cards = Enum.filter(baseline.blocks, &(&1["type"] == "problem_links"))

    case baseline.topic do
      "progress" -> cards ++ Links.blocks(suggestion(context))
      _ -> cards
    end
  end

  defp summary({:http_status, status}), do: "API returned HTTP #{status}"
  defp summary(reason) when is_atom(reason), do: Atom.to_string(reason)
  defp summary(_reason), do: "request failed"
end
