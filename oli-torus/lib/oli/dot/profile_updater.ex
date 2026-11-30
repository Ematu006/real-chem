defmodule Oli.Dot.ProfileUpdater do
  @moduledoc """
  The DOT chat to student profile writeback loop.

  `record_chat_message/4` reads one student message, pulls out structured signals and
  folds them into the student's `Oli.QuestionBank.LearningProfile`, so the next DOT
  reply (and the next Question Bank set) is tailored with what the chat revealed.

  Signals taken from a message (the text itself is never stored):

    * **concepts** - CHEM 8C concepts the message is about, found with
      `Oli.Dot.QuestionSearch`;
    * **struggle / mastery cues** - "I don't understand", "confused", "why did I miss"
      versus "I get it now". A struggle cue counts against the concept gently:
      real Question Bank mastery is never erased (see `Oli.QuestionBank.Profile.record_chat/2`);
    * **learning-type cues** - how the student asks to be taught ("draw it",
      "curved arrows", "walk me through an example", "step by step", "exam style"...),
      mapped to the ten learning types.

  It never raises and never gets in the way of the chat: with no user, in preview
  mode, with the Question Bank off, or on any error it returns `:skipped` or
  `{:error, :failed}` and the conversation carries on. When Claude is configured the
  learning-type read is refined in the background every few signals.
  """

  require Logger

  alias Oli.Dot.QuestionSearch
  alias Oli.QuestionBank
  alias Oli.QuestionBank.{Classifier, Profile}

  @max_concepts 2

  # {learning type, pattern}: first match per type counts once per message.
  @type_cues [
    {"visual_spatial",
     ~r/\b(draw|drawing|sketch|3-?d|three.dimensional|chair|stereo\w*|newman|wedge|dash|diagram|picture|visuali[sz]e|spatial|model kit)\b/i},
    {"arrow_mechanism",
     ~r/\b(curved arrows?|arrow.pushing|push(ing)? (the )?arrows?|mechanism|nucleophil\w*|electrophil\w*|electron flow|lone pair)\b/i},
    {"worked_example",
     ~r/\b(walk me through|worked example|show me an example|example (problem|of)|solved example|show me how)\b/i},
    {"analogy_intuition",
     ~r/\b(analog\w*|real.life|everyday|intuiti\w*|in simple terms|simple terms|like a |think of it as|eli5|metaphor)\b/i},
    {"error_spotter",
     ~r/\b(why is my answer wrong|what did i do wrong|why did i miss|where did i go wrong|compare|contrast|difference between|common mistakes?|spot the (error|mistake))\b/i},
    {"scaffolded_steps",
     ~r/\b(break (it|this) down|step.by.step|one step at a time|small steps|guide me|baby steps)\b/i},
    {"pattern_recognition",
     ~r/\b(what reagents?|which reagents?|reagent|pattern|recogni[sz]e|how do i know (which|what)|shortcut|trick)\b/i},
    {"synthesis_strategist",
     ~r/\b(retrosynth\w*|how (do i|to|would you) (synthesi[sz]e|make|prepare)|synthesi[sz]e|synthesis|disconnect\w*|target molecule)\b/i},
    {"rule_theory",
     ~r/\b(pka|thermodynamic\w*|kinetic\w*|fmo|homo|lumo|orbital\w*|first principles|the rule|why does it work|theory|energetics?|stability)\b/i},
    {"exam_application",
     ~r/\b(exam.style|practice (test|exam)|on the (exam|test|midterm|final)|midterm|final exam|exam question|quiz me|test me)\b/i}
  ]

  @struggle ~r/\b(don'?t understand|do not understand|dont get|don'?t get|confus\w*|lost|stuck|struggl\w*|why did i (miss|get)|keep (getting|missing)|still (wrong|don'?t)|no idea|makes no sense|hard for me|can'?t figure)\b/i
  @mastery ~r/\b(i get it|got it|makes sense|understand now|that clicks|now i see|easy|clear now|i understand)\b/i

  @doc """
  Read one student message and fold it into the profile. Returns `{:ok, signal}` with
  the structured signal that was stored, `:skipped` when there is nothing to do (no
  user or section, preview mode, Question Bank off, blank message), or
  `{:error, :failed}` if something went wrong (logged, never raised).

  Options: `:preview` (true skips), `:refine` (default `true`: refine with Claude in the
  background when configured).
  """
  @spec record_chat_message(map | nil, map | nil, String.t() | nil, keyword) ::
          {:ok, map} | :skipped | {:error, :failed}
  def record_chat_message(user, section, text, opts \\ []) do
    with %{id: user_id} when is_integer(user_id) <- user,
         %{id: section_id} when is_integer(section_id) <- section,
         false <- Keyword.get(opts, :preview, false),
         true <- QuestionBank.enabled?(),
         message when is_binary(message) <- text,
         true <- String.trim(message) != "" do
      signal = extract(message)

      QuestionBank.update_profile(user_id, section_id, &Profile.record_chat(&1, signal))
      refine_later(user_id, section_id, opts)
      {:ok, signal}
    else
      _ -> :skipped
    end
  rescue
    error ->
      Logger.warning("DOT could not update the learning profile: #{Exception.message(error)}")
      {:error, :failed}
  catch
    :exit, reason ->
      Logger.warning("DOT could not update the learning profile: #{inspect(reason)}")
      {:error, :failed}
  end

  @doc """
  The structured signal for a message (pure apart from the question catalog lookup):
  `%{"at", "type_cues", "struggle", "mastery", "concepts"}`.
  """
  @spec extract(String.t()) :: map
  def extract(text) when is_binary(text) do
    struggle = Regex.match?(@struggle, text)

    %{
      "at" => DateTime.utc_now() |> DateTime.truncate(:second) |> DateTime.to_iso8601(),
      "type_cues" => type_cues(text),
      "struggle" => struggle,
      "mastery" => not struggle and Regex.match?(@mastery, text),
      "concepts" => concepts(text)
    }
  end

  @doc "Learning-type ids a message points to, in catalog order."
  @spec type_cues(String.t()) :: [String.t()]
  def type_cues(text) do
    for {type, pattern} <- @type_cues, Regex.match?(pattern, text), do: type
  end

  @doc "CHEM 8C concepts a message is about (at most 2), best match first."
  @spec concepts(String.t()) :: [String.t()]
  def concepts(text) do
    text
    |> QuestionSearch.search(limit: 3)
    |> Enum.map(& &1.concept)
    |> Enum.uniq()
    |> Enum.take(@max_concepts)
  end

  # Claude's refined read is slow, so it runs in the background and only every few signals.
  defp refine_later(user_id, section_id, opts) do
    with true <- Keyword.get(opts, :refine, true),
         true <- Classifier.claude_configured?() do
      Task.Supervisor.start_child(Oli.TaskSupervisor, fn ->
        QuestionBank.refine_learning_profile(user_id, section_id)
      end)
    end

    :ok
  end
end
