defmodule Oli.QuestionBank.Strategy do
  @moduledoc """
  The self-improving loop: tunes *how the course adapts* to one student.

  A strategy is a small set of knobs:

    * `review_ratio`      - share of a practice set spent re-checking known concepts
    * `difficulty_target` - mastery below this counts as "needs work"
    * `explain_timing`    - show the explanation `"immediate"` or `"end_of_set"`

  (A `hints_default` knob is deliberately absent: the question banks carry no
  hint text yet. Add it here once they do.)

  Each knob is a multi-armed bandit. When a unit finishes, the improvement
  (checkpoint score minus diagnostic score, in `-1.0..1.0`) is credited to the
  knob values that were in force. When the next unit starts, each knob takes
  its best-performing value, except for a small share of the time (`epsilon`)
  when it tries another one. Untried values get an optimistic starting score,
  so every option is tried before the loop settles.

  Pure functions only. Pass `rand: fn -> float end` (returning `0.0..1.0`) for
  deterministic tests.
  """

  @options %{
    review_ratio: [0.1, 0.25, 0.4],
    difficulty_target: [0.6, 0.7, 0.8],
    explain_timing: ["immediate", "end_of_set"]
  }

  @defaults %{
    review_ratio: 0.25,
    difficulty_target: 0.7,
    explain_timing: "immediate"
  }

  @epsilon 0.2
  @optimistic 0.05
  @log_limit 50

  defstruct current: @defaults, arms: %{}, log: []

  @type knob :: :review_ratio | :difficulty_target | :explain_timing
  @type t :: %__MODULE__{current: %{knob => term}, arms: map, log: [map]}

  @doc "Strategy with default knobs and no history."
  @spec new() :: t
  def new, do: %__MODULE__{}

  @doc "The knob values currently in force."
  @spec knobs(t) :: %{knob => term}
  def knobs(%__MODULE__{current: current}), do: current

  @doc "The values each knob can take."
  @spec options() :: %{knob => [term]}
  def options, do: @options

  @doc """
  Pick knob values for the next unit: best-known value per knob, with an
  `epsilon` chance of exploring a random one instead.
  """
  @spec choose(t, keyword) :: t
  def choose(%__MODULE__{} = s, opts \\ []) do
    rand = Keyword.get(opts, :rand, &:rand.uniform/0)
    epsilon = Keyword.get(opts, :epsilon, @epsilon)

    current =
      Map.new(@options, fn {knob, values} ->
        {knob, pick(s, knob, values, rand, epsilon)}
      end)

    %{s | current: current}
  end

  @doc """
  Credit `reward` (typically checkpoint minus diagnostic score) to the knob
  values currently in force, and log it for the student's progress view.
  """
  @spec record(t, term, number, map | nil) :: t
  def record(%__MODULE__{} = s, unit, reward, knobs \\ nil) when is_number(reward) do
    reward = reward |> max(-1.0) |> min(1.0)
    knobs = knobs || s.current

    arms =
      Enum.reduce(knobs, s.arms, fn {knob, value}, arms ->
        update_in(
          arms,
          [Access.key(knob, %{}), Access.key(key(value), %{"n" => 0, "sum" => 0.0})],
          fn arm ->
            %{"n" => arm["n"] + 1, "sum" => arm["sum"] + reward}
          end
        )
      end)

    entry = %{"unit" => to_string(unit), "knobs" => stringify(knobs), "reward" => reward}
    %{s | arms: arms, log: Enum.take([entry | s.log], @log_limit)}
  end

  @doc "Estimated reward of one value of one knob (optimistic when untried)."
  @spec score(t, knob, term) :: float
  def score(%__MODULE__{arms: arms}, knob, value) do
    case get_in(arms, [knob, key(value)]) do
      %{"n" => n, "sum" => sum} when n > 0 -> sum / n
      _ -> @optimistic
    end
  end

  @doc "Serialize to a JSON-safe map."
  @spec to_map(t) :: map
  def to_map(%__MODULE__{} = s) do
    %{
      "current" => stringify(s.current),
      "arms" => Map.new(s.arms, fn {knob, vals} -> {to_string(knob), vals} end),
      "log" => s.log
    }
  end

  @doc "Rebuild from `to_map/1` output. Unknown knobs and values fall back to defaults."
  @spec from_map(map) :: t
  def from_map(map) when is_map(map) do
    current =
      Map.new(@options, fn {knob, values} ->
        raw = get_in(map, ["current", to_string(knob)])
        {knob, Enum.find(values, @defaults[knob], &(key(&1) == to_string(raw)))}
      end)

    arms =
      for {knob, _} <- @options, into: %{} do
        {knob, get_in(map, ["arms", to_string(knob)]) || %{}}
      end

    %__MODULE__{current: current, arms: arms, log: List.wrap(map["log"])}
  end

  # --- internals ------------------------------------------------------------

  defp pick(s, knob, values, rand, epsilon) do
    if rand.() < epsilon do
      Enum.at(values, trunc(rand.() * length(values)) |> min(length(values) - 1))
    else
      best(s, knob, values)
    end
  end

  # Highest score wins; ties keep the value already in force, so the loop is
  # stable until the evidence says otherwise.
  defp best(s, knob, values) do
    held = Map.get(s.current, knob)

    Enum.max_by(values, fn v -> {score(s, knob, v), v == held} end)
  end

  defp key(value), do: to_string(value)

  defp stringify(map), do: Map.new(map, fn {k, v} -> {to_string(k), v} end)
end
