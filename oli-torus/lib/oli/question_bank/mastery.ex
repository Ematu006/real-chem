defmodule Oli.QuestionBank.Mastery do
  @moduledoc """
  Per-concept mastery model for the adaptive Question Bank.

  Each concept (a learning objective, or a question-bank topic) carries a Beta
  posterior `Beta(a, b)` over the chance the student answers it correctly.
  Evidence is decayed toward the prior before each update so recent answers
  count more than old ones. A spaced-review schedule is kept alongside: the
  interval roughly doubles after each correct answer in a row and resets after
  a miss.

  Pure functions only; no database or clock access (callers pass `now`).
  """

  @decay 0.9
  @prior_a 1.0
  @prior_b 1.0
  @review_days [1, 2, 4, 8, 16, 32]

  defstruct a: @prior_a,
            b: @prior_b,
            seen: 0,
            streak: 0,
            last_seen_at: nil,
            next_review_at: nil

  @type t :: %__MODULE__{
          a: float,
          b: float,
          seen: non_neg_integer,
          streak: non_neg_integer,
          last_seen_at: DateTime.t() | nil,
          next_review_at: DateTime.t() | nil
        }

  @doc "A fresh mastery with an uninformative Beta(1, 1) prior."
  @spec new() :: t
  def new, do: %__MODULE__{}

  @doc """
  A mastery seeded from an outside proficiency estimate in `0.0..1.0`
  (for example Torus's per-objective proficiency). `weight` is the number of
  pseudo-observations the estimate is worth (default 2), so real answers
  quickly outweigh it.
  """
  @spec from_prior(float, number) :: t
  def from_prior(proficiency, weight \\ 2) when is_number(proficiency) do
    p = proficiency |> max(0.0) |> min(1.0)
    %__MODULE__{a: @prior_a + p * weight, b: @prior_b + (1.0 - p) * weight}
  end

  @doc "Posterior mean: the estimated chance of a correct answer."
  @spec mean(t) :: float
  def mean(%__MODULE__{a: a, b: b}), do: a / (a + b)

  @doc """
  Posterior standard deviation. High when we know little about the concept
  (few answers), low when we are confident either way.
  """
  @spec uncertainty(t) :: float
  def uncertainty(%__MODULE__{a: a, b: b}) do
    n = a + b
    :math.sqrt(a * b / (n * n * (n + 1)))
  end

  @doc """
  Fold one answer into the mastery. Old evidence is shrunk toward the prior
  first, so the model tracks what the student knows now.
  """
  @spec update(t, boolean, DateTime.t()) :: t
  def update(%__MODULE__{} = m, correct?, %DateTime{} = now) when is_boolean(correct?) do
    a = @prior_a + (m.a - @prior_a) * @decay
    b = @prior_b + (m.b - @prior_b) * @decay

    {a, b, streak} =
      if correct?, do: {a + 1.0, b, m.streak + 1}, else: {a, b + 1.0, 0}

    %__MODULE__{
      m
      | a: a,
        b: b,
        seen: m.seen + 1,
        streak: streak,
        last_seen_at: now,
        next_review_at: DateTime.add(now, interval_days(streak) * 86_400, :second)
    }
  end

  @doc "Days until a concept with this correct-answer streak should be seen again."
  @spec interval_days(non_neg_integer) :: pos_integer
  def interval_days(streak) do
    Enum.at(@review_days, min(streak, length(@review_days) - 1), 1)
  end

  @doc "True when the concept has been seen and its review time has arrived."
  @spec due?(t, DateTime.t()) :: boolean
  def due?(%__MODULE__{seen: 0}, _now), do: false
  def due?(%__MODULE__{next_review_at: nil}, _now), do: false

  def due?(%__MODULE__{next_review_at: at}, %DateTime{} = now),
    do: DateTime.compare(at, now) != :gt

  @doc "Serialize to a JSON-safe map."
  @spec to_map(t) :: map
  def to_map(%__MODULE__{} = m) do
    %{
      "a" => m.a,
      "b" => m.b,
      "seen" => m.seen,
      "streak" => m.streak,
      "last_seen_at" => iso(m.last_seen_at),
      "next_review_at" => iso(m.next_review_at)
    }
  end

  @doc "Rebuild from `to_map/1` output. Tolerates missing keys."
  @spec from_map(map) :: t
  def from_map(map) when is_map(map) do
    %__MODULE__{
      a: num(map["a"], @prior_a),
      b: num(map["b"], @prior_b),
      seen: trunc(num(map["seen"], 0)),
      streak: trunc(num(map["streak"], 0)),
      last_seen_at: parse(map["last_seen_at"]),
      next_review_at: parse(map["next_review_at"])
    }
  end

  defp iso(nil), do: nil
  defp iso(%DateTime{} = dt), do: DateTime.to_iso8601(dt)

  defp parse(nil), do: nil

  defp parse(str) when is_binary(str) do
    case DateTime.from_iso8601(str) do
      {:ok, dt, _offset} -> dt
      _ -> nil
    end
  end

  defp num(n, _default) when is_number(n), do: n * 1.0
  defp num(_, default), do: default * 1.0
end
