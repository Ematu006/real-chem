defmodule Oli.QuestionBank.Classifier do
  @moduledoc """
  Categorizes a student across the ten CHEM 8C learning types
  (`Oli.QuestionBank.LearningProfile`) from combined Question Bank answers,
  DOT chat signals and graded course performance.

    * `refresh/2` is the **deterministic heuristic**. It needs no network and
      never fails. It scores each type from accuracy on questions of that type,
      answer style (hint use, pace, retry recovery, reading first) and DOT chat
      cues, then picks a primary type, up to two secondary types, a confidence, a
      plain-English summary and tutoring guidance for DOT.
    * `classify/3` asks **Claude** for a refined read when one is available, and
      merges the answer safely: every returned id is checked against the ten
      canonical ids, adjustments are clamped, and a bad or failed answer leaves the
      heuristic result in place.

  Claude is used when the DOT responder is Claude (`DOT_RESPONDER=claude` with
  `ANTHROPIC_API_KEY`, model from `DOT_MODEL`) or when a registered GenAI model is
  set in `config :oli, Oli.QuestionBank, question_bank_model_id: id`. For tests
  inject `client: fn system, user -> {:ok, json_text} | {:error, reason} end`.
  The model sees only counts and cue types, never the student's chat text.
  """

  alias Oli.GenAI.Completions
  alias Oli.GenAI.Completions.{Message, RegisteredModel}
  alias Oli.HTTP
  alias Oli.QuestionBank.{LearningProfile, Style}
  alias Oli.Repo

  require Logger

  @min_evidence 3
  @min_primary_score 0.55
  @cue_weight 0.06
  @cue_cap 5
  @max_adjust 0.3
  @api_url "https://api.anthropic.com/v1/messages"
  @api_version "2023-06-01"
  @default_model "claude-sonnet-5-5"
  @timeout_ms 30_000
  @max_summary 500
  @max_guidance 700

  @system """
  You classify how a CHEM 8C (organic chemistry) student learns best, so a tutor can
  adapt. You are given their evidence as JSON. Reply with ONE JSON object and nothing
  else, with exactly these keys:
  "primary_type": one id from the allowed list,
  "secondary_types": up to 2 ids from the allowed list (not the primary),
  "type_adjustments": object mapping allowed ids to a number from -0.3 to 0.3,
  "ai_summary": two short plain-English sentences about how this student learns best,
  "tutoring_guidance": one concrete instruction for the tutor (under 80 words).
  Use only the evidence given. Do not invent scores or history. Use only allowed ids.
  """

  # --- heuristic ------------------------------------------------------------

  @doc """
  Recompute scores, primary and secondary types, confidence, summary and guidance
  from the evidence already in `lp` and the answer `style`. Pure; always works.
  """
  @spec refresh(LearningProfile.t(), Style.t() | nil) :: LearningProfile.t()
  def refresh(%LearningProfile{} = lp, style \\ nil) do
    summary = if style, do: Style.summary(style), else: %{}
    scored = score_all(lp, summary)

    lp = %{lp | affinities: scored}

    case lp.ai_source == "claude" and not is_nil(lp.primary_type) do
      true ->
        # Keep Claude's read until the next `classify/3`; only the numbers move.
        top = lp |> pick() |> Map.take([:confidence])
        lp |> Map.merge(top) |> source_label()

      false ->
        %{lp | ai_source: "heuristic"} |> pick() |> source_label() |> write_text()
    end
  end

  defp source_label(lp),
    do: %{
      lp
      | classification_source: if(LearningProfile.custom?(lp), do: "override", else: lp.ai_source)
    }

  @doc "True when the Claude read is missing or `every` more evidence items have arrived since it."
  @spec stale?(LearningProfile.t(), pos_integer) :: boolean
  def stale?(%LearningProfile{ai_source: "claude", ai_evidence: seen} = lp, every),
    do: LearningProfile.evidence(lp) - seen >= every

  def stale?(%LearningProfile{} = lp, every), do: LearningProfile.evidence(lp) >= every

  defp score_all(lp, summary) do
    Map.new(LearningProfile.type_ids(), fn id ->
      entry =
        Map.get(lp.affinities, id, %{
          "score" => 0.5,
          "evidence" => 0,
          "correct" => 0,
          "total" => 0
        })

      total = entry["total"]
      perf = (entry["correct"] + 1) / (total + 2)
      weight = min(total / 6, 1.0)
      base = 0.5 + weight * (perf - 0.5)
      cue = min(Map.get(lp.type_cues, id, 0.0), @cue_cap) * @cue_weight
      score = clamp(base + style_bonus(summary, id) + cue)
      {id, %{entry | "score" => Float.round(score, 3)}}
    end)
  end

  defp style_bonus(summary, _id) when map_size(summary) == 0, do: 0.0

  defp style_bonus(summary, id) do
    [
      {summary[:needs_hints] == true, %{"worked_example" => 0.12, "scaffolded_steps" => 0.12}},
      {summary[:learns_from_mistakes] == true,
       %{"error_spotter" => 0.10, "worked_example" => 0.04}},
      {summary[:pace] == :fast, %{"pattern_recognition" => 0.08, "exam_application" => 0.06}},
      {summary[:pace] == :deliberate,
       %{"rule_theory" => 0.08, "arrow_mechanism" => 0.05, "visual_spatial" => 0.03}},
      {summary[:reading_helps] == true, %{"rule_theory" => 0.05, "worked_example" => 0.03}},
      {summary[:strongest_kind] == "mechanism", %{"arrow_mechanism" => 0.05}},
      {summary[:strongest_kind] == "synthesis", %{"synthesis_strategist" => 0.05}},
      {summary[:strongest_kind] == "exam", %{"exam_application" => 0.05}},
      {summary[:strongest_kind] == "concept", %{"rule_theory" => 0.05}}
    ]
    |> Enum.reduce(0.0, fn
      {true, bonuses}, acc -> acc + Map.get(bonuses, id, 0.0)
      {false, _}, acc -> acc
    end)
  end

  defp pick(lp) do
    ranked = ranked(lp)
    evidence = LearningProfile.evidence(lp)

    case ranked do
      [{top_id, top} | rest] when evidence >= @min_evidence and top >= @min_primary_score ->
        secondary =
          rest
          |> Enum.filter(fn {_id, score} ->
            score >= @min_primary_score and top - score <= 0.25
          end)
          |> Enum.take(2)
          |> Enum.map(&elem(&1, 0))

        second = rest |> List.first() |> then(fn {_, s} -> s end)

        %{
          lp
          | primary_type: top_id,
            secondary_types: secondary,
            confidence: confidence(evidence, top - second)
        }

      _ ->
        %{lp | primary_type: nil, secondary_types: [], confidence: 0.0}
    end
  end

  defp ranked(lp) do
    order = LearningProfile.type_ids()

    lp.affinities
    |> Enum.map(fn {id, entry} -> {id, entry["score"]} end)
    |> Enum.sort_by(fn {id, score} -> {-score, Enum.find_index(order, &(&1 == id))} end)
  end

  defp confidence(evidence, margin) do
    amount = min(evidence / 20, 1.0)
    separation = min(max(margin, 0.0) / 0.3, 1.0)
    Float.round(clamp(0.6 * amount + 0.4 * separation * amount), 2)
  end

  defp write_text(%LearningProfile{primary_type: nil} = lp),
    do: %{lp | ai_summary: nil, tutoring_guidance: nil}

  defp write_text(%LearningProfile{} = lp) do
    %{lp | ai_summary: summary_text(lp), tutoring_guidance: guidance_text(lp)}
  end

  defp summary_text(lp) do
    primary = LearningProfile.type(lp.primary_type)

    secondary =
      case Enum.map(lp.secondary_types, &LearningProfile.name/1) do
        [] -> ""
        names -> " #{Enum.join(names, " and ")} also fit you."
      end

    counts = lp.source_counts

    "Your learning type is #{primary.name}. #{primary.short}" <>
      secondary <>
      " Based on #{counts["question_bank"]} practice answers, #{counts["dot_chat"]} chats with DOT and #{counts["course_graded"]} graded questions."
  end

  defp guidance_text(lp), do: guidance_for(lp.primary_type, lp.secondary_types)

  @doc """
  Tutoring guidance for a primary and secondary type (ids). Used for both the AI's
  pick and a student's custom choice. `nil` when there is no primary type.
  """
  @spec guidance_for(String.t() | nil, [String.t()]) :: String.t() | nil
  def guidance_for(nil, _secondary), do: nil

  def guidance_for(primary, secondary) do
    extra =
      secondary
      |> Enum.map(&LearningProfile.type/1)
      |> Enum.reject(&is_nil/1)
      |> Enum.map_join(" ", &"When it helps, also use a #{&1.name} approach: #{&1.short}")

    case LearningProfile.type(primary) do
      nil -> nil
      type -> String.trim("#{type.guidance} #{extra}")
    end
  end

  @doc """
  The summary and tutoring guidance in force: the AI's while on auto-detect, and text
  built from the student's own choice while a custom override is active.
  """
  @spec effective_text(LearningProfile.t()) :: %{
          summary: String.t() | nil,
          guidance: String.t() | nil
        }
  def effective_text(%LearningProfile{} = lp) do
    case LearningProfile.custom?(lp) do
      true ->
        %{primary: primary, secondary: secondary} = LearningProfile.effective(lp)
        names = Enum.map_join(secondary, " and ", &LearningProfile.name/1)
        also = if names == "", do: "", else: " with #{names} as backup"

        %{
          summary: "You chose #{LearningProfile.name(primary)} as your learning style#{also}.",
          guidance: guidance_for(primary, secondary)
        }

      false ->
        %{summary: lp.ai_summary, guidance: lp.tutoring_guidance}
    end
  end

  # --- Claude ---------------------------------------------------------------

  @doc """
  Heuristic refresh followed by a Claude refinement when a client is available.
  Options: `:client` (a `fn system, user -> {:ok, text} | {:error, _}`), `:context`
  (extra facts such as weak concepts, a map). Any problem leaves the heuristic
  result untouched.
  """
  @spec classify(LearningProfile.t(), Style.t() | nil, keyword) :: LearningProfile.t()
  def classify(%LearningProfile{} = lp, style \\ nil, opts \\ []) do
    base = refresh(lp, style)

    with client when is_function(client, 2) <- Keyword.get(opts, :client) || default_client(),
         {:ok, text} <-
           client.(@system, user_prompt(base, style, Keyword.get(opts, :context, %{}))),
         {:ok, ai} <- decode(text),
         {:ok, merged} <- apply_ai(base, ai) do
      merged
    else
      nil ->
        base

      {:error, reason} ->
        Logger.debug("Learning-type classifier kept the heuristic result: #{inspect(reason)}")
        base

      _ ->
        base
    end
  end

  @doc "True when a Claude client is configured (DOT's Claude responder or a registered model)."
  @spec claude_configured?() :: boolean
  def claude_configured?, do: not is_nil(default_client())

  @doc """
  Merge a decoded model answer into `lp`, validating every id. Returns
  `{:error, :nothing_usable}` when none of its fields survive validation.
  """
  @spec apply_ai(LearningProfile.t(), map) :: {:ok, LearningProfile.t()} | {:error, term}
  def apply_ai(%LearningProfile{} = lp, ai) when is_map(ai) do
    adjustments = adjustments(ai["type_adjustments"])
    primary = valid(ai["primary_type"])
    summary = clean(ai["ai_summary"], @max_summary)
    guidance = clean(ai["tutoring_guidance"], @max_guidance)

    secondary =
      ai["secondary_types"]
      |> List.wrap()
      |> Enum.filter(&LearningProfile.valid_type?/1)
      |> Enum.uniq()
      |> Enum.reject(&(&1 == (primary || lp.primary_type)))
      |> Enum.take(2)

    case is_nil(primary) and is_nil(summary) and is_nil(guidance) and map_size(adjustments) == 0 do
      true ->
        {:error, :nothing_usable}

      false ->
        affinities =
          Enum.reduce(adjustments, lp.affinities, fn {id, delta}, acc ->
            entry = Map.fetch!(acc, id)
            Map.put(acc, id, %{entry | "score" => Float.round(clamp(entry["score"] + delta), 3)})
          end)

        merged = %{
          lp
          | affinities: affinities,
            primary_type: primary || lp.primary_type,
            secondary_types: if(secondary == [], do: lp.secondary_types, else: secondary),
            ai_summary: summary || lp.ai_summary,
            tutoring_guidance: guidance || lp.tutoring_guidance,
            ai_source: "claude",
            ai_evidence: LearningProfile.evidence(lp)
        }

        # Without enough evidence the heuristic stays silent; do not let the model invent a type.
        merged =
          if LearningProfile.evidence(lp) < @min_evidence,
            do: lp,
            else: source_label(merged)

        {:ok, merged}
    end
  end

  defp adjustments(map) when is_map(map) do
    for {id, delta} <- map,
        LearningProfile.valid_type?(id),
        is_number(delta),
        into: %{},
        do: {id, max(min(delta * 1.0, @max_adjust), -@max_adjust)}
  end

  defp adjustments(_), do: %{}

  defp valid(id), do: if(LearningProfile.valid_type?(id), do: id, else: nil)

  defp clean(text, max) when is_binary(text) do
    case String.trim(text) do
      "" -> nil
      trimmed -> String.slice(trimmed, 0, max)
    end
  end

  defp clean(_, _), do: nil

  defp decode(text) when is_binary(text) do
    json =
      text
      |> String.replace(~r/```(?:json)?/i, "")
      |> then(&Regex.run(~r/\{.*\}/s, &1))

    with [raw] <- json,
         {:ok, %{} = map} <- Jason.decode(raw) do
      {:ok, map}
    else
      _ -> {:error, :unreadable_json}
    end
  end

  defp decode(_), do: {:error, :unreadable_json}

  defp user_prompt(lp, style, context) do
    allowed = Enum.map(LearningProfile.catalog(), &%{id: &1.id, name: &1.name, about: &1.short})

    evidence = %{
      allowed_types: allowed,
      affinities:
        Map.new(lp.affinities, fn {id, e} ->
          {id, %{score: e["score"], answered: e["total"], correct: e["correct"]}}
        end),
      heuristic_primary: lp.primary_type,
      heuristic_secondary: lp.secondary_types,
      source_counts: lp.source_counts,
      answer_style: style |> style_summary() |> jsonable(),
      chat_cues: lp.type_cues |> Enum.map(fn {id, n} -> {id, Float.round(n, 2)} end) |> Map.new(),
      chat_struggles: lp.chat_struggles,
      context: context
    }

    Jason.encode!(evidence)
  end

  defp style_summary(nil), do: %{}
  defp style_summary(style), do: Style.summary(style)

  defp jsonable(map),
    do:
      Map.new(map, fn {k, v} ->
        {to_string(k),
         if(is_atom(v) and not is_boolean(v) and not is_nil(v), do: Atom.to_string(v), else: v)}
      end)

  # --- default client -------------------------------------------------------

  defp default_client do
    cond do
      claude_responder?() and not is_nil(api_key()) -> &anthropic/2
      registered_model_id() != nil -> &registered/2
      true -> nil
    end
  end

  defp claude_responder? do
    System.get_env("DOT_RESPONDER") == "claude" or
      Application.get_env(:oli, :dot_responder) == Oli.Dot.Responder.Claude
  end

  defp api_key do
    case System.get_env("ANTHROPIC_API_KEY") do
      nil -> nil
      key -> if String.trim(key) == "", do: nil, else: String.trim(key)
    end
  end

  defp anthropic(system, user) do
    body = %{
      model: System.get_env("DOT_MODEL") || @default_model,
      max_tokens: 700,
      system: system,
      messages: [%{role: "user", content: user}]
    }

    headers = [
      {"content-type", "application/json"},
      {"x-api-key", api_key()},
      {"anthropic-version", @api_version}
    ]

    with {:ok, %{status_code: 200, body: response}} <-
           HTTP.http().post(@api_url, Jason.encode!(body), headers, recv_timeout: @timeout_ms),
         {:ok, %{"content" => content}} when is_list(content) <- Jason.decode(response) do
      {:ok,
       Enum.map_join(content, "", fn
         %{"type" => "text", "text" => text} when is_binary(text) -> text
         _ -> ""
       end)}
    else
      {:ok, %{status_code: status}} -> {:error, {:http_status, status}}
      {:error, reason} -> {:error, reason}
      _ -> {:error, :unreadable_response}
    end
  end

  defp registered_model_id,
    do: Application.get_env(:oli, Oli.QuestionBank, [])[:question_bank_model_id]

  defp registered(system, user) do
    with %RegisteredModel{} = model <- Repo.get(RegisteredModel, registered_model_id()),
         messages = [Message.new(:system, system), Message.new(:user, user)],
         {:ok, %{"choices" => [%{"message" => %{"content" => text}} | _]}} when is_binary(text) <-
           Completions.generate(messages, [], model) do
      {:ok, text}
    else
      other -> {:error, other}
    end
  end

  defp clamp(n), do: n |> max(0.0) |> min(1.0)
end
