defmodule Oli.QuestionBank.Sessions do
  @moduledoc """
  The in-progress question sets of one student, one per unit.

  Stored in `Oli.QuestionBank.ProfileRecord.session` as

      %{"units" => %{"1" => session, "2" => session}, "last_unit" => "2"}

  so starting Unit 2 mid-way through Unit 1's diagnostic does not wipe Unit
  1's progress. The earlier single-session shape (`%{"unit" => "1", ...}`) is
  upgraded on read. Pure functions only.
  """

  @type raw :: map | nil
  @type session :: map

  @doc "Upgrade any stored value to the per-unit shape."
  @spec normalize(raw) :: %{String.t() => term}
  def normalize(%{"units" => units} = raw) when is_map(units),
    do: Map.put_new(raw, "last_unit", nil)

  def normalize(%{"unit" => unit} = single) when is_binary(unit),
    do: %{"units" => %{unit => single}, "last_unit" => unit}

  def normalize(_), do: %{"units" => %{}, "last_unit" => nil}

  @doc """
  The session for `unit`, or `%{}` if there is none. With `nil` it is the unit
  worked on most recently.
  """
  @spec get(raw, String.t() | nil) :: session
  def get(raw, unit) do
    %{"units" => units, "last_unit" => last} = normalize(raw)

    case unit || last do
      nil -> %{}
      key -> Map.get(units, key, %{})
    end
  end

  @doc "Store `session` under `unit` and mark it the most recent."
  @spec put(raw, String.t(), session) :: map
  def put(raw, unit, session) when is_binary(unit) and is_map(session) do
    normalized = normalize(raw)

    %{normalized | "units" => Map.put(normalized["units"], unit, session), "last_unit" => unit}
  end

  @doc "Units that currently have a set in progress."
  @spec in_progress_units(raw) :: [String.t()]
  def in_progress_units(raw) do
    for {unit, %{"queue" => queue, "pos" => pos}} <- normalize(raw)["units"],
        pos < length(queue),
        do: unit
  end
end
