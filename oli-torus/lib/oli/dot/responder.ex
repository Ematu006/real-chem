defmodule Oli.Dot.Responder do
  @moduledoc """
  Produces DOT's reply to a student message.

  `Oli.Dot.Responder.Scripted` is the current implementation (fixed rules, no API).
  A real LLM-backed responder implements the same behaviour and is selected with
  `config :oli, :dot_responder, Module`.

  ## Context

    * `:profile` - `Oli.Dot.StudentProfile`
    * `:section_slug` - the section the student is in
    * `:has_image` - true when the message carries an attached image
    * `:last_topic` / `:last_level` - topic id and hint level of DOT's previous reply
      in this thread (nil when it is the first turn)
    * `:suggestion` - real CHEM 8C pages and Question Bank problems for this message
      (`Oli.Dot.Links.suggest/4`): `%{intent: _, pages: [item], practice: [item]}` with
      string-keyed `"title"`, `"unit"` and relative `"href"` items. May be missing.
    * `:history` - the last few turns, oldest first, as `%{role: :user | :assistant, content: _}`.
      May be missing.

  `Oli.Dot.Responder.Claude` calls a live model and falls back to the scripted
  responder when no `ANTHROPIC_API_KEY` is set or the call fails.

  ## Response

    * `:text` - Markdown, with `\\( ... \\)` / `$$ ... $$` MathJax allowed
    * `:blocks` - extras shown under the text, string-keyed maps so they round-trip jsonb:
      `%{"type" => "problem_links", ...}` or `%{"type" => "practice_problem", ...}`
    * `:topic`, `:hint_level` - saved on the message so the Socratic hint ladder can continue
  """

  @type response :: %{
          text: String.t(),
          blocks: [map()],
          topic: String.t(),
          hint_level: pos_integer()
        }

  @callback respond(message :: String.t(), context :: map()) ::
              {:ok, response()} | {:error, term()}
end
