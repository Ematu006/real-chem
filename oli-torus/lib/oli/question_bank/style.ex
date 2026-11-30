defmodule Oli.QuestionBank.Style do
  @moduledoc """
  Learns *how* a student learns, from how they answer.

  Signals (all rolling averages, so they follow the student over time):

    * `hint_reliance`  - share of answers where hints were used (0..1)
    * `retry_gain`     - when the first try was wrong, share eventually right (0..1)
    * `pace`           - own time / typical time per question (1.0 = typical)
    * `kinds`          - accuracy per question kind (e.g. "mechanism", "synthesis")
    * `reading`        - accuracy after reading the lesson vs. without it

  `summary/1` turns those into plain labels the strategy and UI can use.
  Pure functions only.
  """

  @alpha 0.2
  @min_samples 4

  defstruct hint_reliance: 0.0,
            retry_gain: 0.5,
            pace: 1.0,
            kinds: %{},
            reading: %{
              "read" => %{"right" => 0, "total" => 0},
              "unread" => %{"right" => 0, "total" => 0}
            },
            samples: 0

  @type t :: %__MODULE__{}

  @type event :: %{
          optional(:kind) => String.t() | nil,
          optional(:attempts) => pos_integer,
          optional(:hints_used) => non_neg_integer,
          optional(:seconds) => number | nil,
          optional(:read_first) => boolean | nil,
          required(:correct) => boolean
        }

  @doc "A fresh style with neutral defaults."
  @spec new() :: t
  def new, do: %__MODULE__{}

  @doc """
  Fold one answer into the style signals. `typical_seconds` is the expected
  time for a question (default 60), used to normalise `pace`.
  """
  @spec update(t, event, number) :: t
  def update(%__MODULE__{} = s, event, typical_seconds \\ 60) do
    attempts = Map.get(event, :attempts, 1)
    hints = Map.get(event, :hints_used, 0)
    correct = event.correct

    s
    |> Map.update!(:hint_reliance, &ewma(&1, if(hints > 0, do: 1.0, else: 0.0)))
    |> retry(attempts, correct)
    |> pace(Map.get(event, :seconds), typical_seconds)
    |> kind(Map.get(event, :kind), correct)
    |> reading(Map.get(event, :read_first), correct)
    |> Map.update!(:samples, &(&1 + 1))
  end

  @doc """
  Plain labels for the strategy and the UI. Returns an empty map until there
  are enough answers (4 or more) to say anything.
  """
  @spec summary(t) :: map
  def summary(%__MODULE__{samples: n} = s) when n >= @min_samples do
    %{
      needs_hints: s.hint_reliance >= 0.4,
      learns_from_mistakes: s.retry_gain >= 0.65,
      pace: pace_label(s.pace),
      strongest_kind: best_kind(s.kinds),
      weakest_kind: worst_kind(s.kinds),
      reading_helps: reading_helps(s.reading)
    }
  end

  def summary(%__MODULE__{}), do: %{}

  @doc "Serialize to a JSON-safe map."
  @spec to_map(t) :: map
  def to_map(%__MODULE__{} = s) do
    %{
      "hint_reliance" => s.hint_reliance,
      "retry_gain" => s.retry_gain,
      "pace" => s.pace,
      "kinds" => s.kinds,
      "reading" => s.reading,
      "samples" => s.samples
    }
  end

  @doc "Rebuild from `to_map/1` output. Tolerates missing keys."
  @spec from_map(map) :: t
  def from_map(map) when is_map(map) do
    d = new()

    %__MODULE__{
      hint_reliance: num(map["hint_reliance"], d.hint_reliance),
      retry_gain: num(map["retry_gain"], d.retry_gain),
      pace: num(map["pace"], d.pace),
      kinds: if(is_map(map["kinds"]), do: map["kinds"], else: d.kinds),
      reading:
        if(is_map(map["reading"]), do: Map.merge(d.reading, map["reading"]), else: d.reading),
      samples: trunc(num(map["samples"], 0))
    }
  end

  # --- signal updates -------------------------------------------------------

  defp retry(s, attempts, correct) when attempts > 1,
    do: %{s | retry_gain: ewma(s.retry_gain, if(correct, do: 1.0, else: 0.0))}

  defp retry(s, _attempts, _correct), do: s

  defp pace(s, nil, _typical), do: s

  defp pace(s, seconds, typical) when is_number(seconds) and seconds >= 0 do
    ratio = (seconds / max(typical, 1)) |> min(4.0) |> max(0.1)
    %{s | pace: ewma(s.pace, ratio)}
  end

  defp pace(s, _seconds, _typical), do: s

  defp kind(s, nil, _correct), do: s

  defp kind(s, kind, correct) do
    entry = Map.get(s.kinds, kind, %{"right" => 0, "total" => 0})

    entry = %{
      "right" => entry["right"] + if(correct, do: 1, else: 0),
      "total" => entry["total"] + 1
    }

    %{s | kinds: Map.put(s.kinds, kind, entry)}
  end

  defp reading(s, nil, _correct), do: s

  defp reading(s, read_first, correct) do
    key = if read_first, do: "read", else: "unread"
    entry = s.reading[key]

    entry = %{
      "right" => entry["right"] + if(correct, do: 1, else: 0),
      "total" => entry["total"] + 1
    }

    %{s | reading: Map.put(s.reading, key, entry)}
  end

  # --- summary helpers ------------------------------------------------------

  defp pace_label(p) when p < 0.7, do: :fast
  defp pace_label(p) when p > 1.4, do: :deliberate
  defp pace_label(_), do: :steady

  defp rates(kinds) do
    for {kind, %{"right" => r, "total" => t}} <- kinds, t >= 3, do: {kind, r / t}
  end

  defp best_kind(kinds) do
    case rates(kinds) do
      [] -> nil
      rs -> rs |> Enum.max_by(&elem(&1, 1)) |> elem(0)
    end
  end

  defp worst_kind(kinds) do
    case rates(kinds) do
      rs when length(rs) < 2 -> nil
      rs -> rs |> Enum.min_by(&elem(&1, 1)) |> elem(0)
    end
  end

  defp reading_helps(%{
         "read" => %{"total" => rt, "right" => rr},
         "unread" => %{"total" => ut, "right" => ur}
       })
       when rt >= 3 and ut >= 3,
       do: rr / rt - ur / ut >= 0.15

  defp reading_helps(_), do: nil

  defp ewma(old, new), do: old * (1.0 - @alpha) + new * @alpha

  defp num(n, _default) when is_number(n), do: n * 1.0
  defp num(_, default), do: default * 1.0
end
