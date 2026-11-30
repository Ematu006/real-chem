defmodule Oli.Dot.ProfilesTest do
  use ExUnit.Case, async: true

  alias Oli.Dot.{Profiles, StudentProfile}

  test "stub profile is built for a student" do
    profile = Profiles.get(%{id: 42}, %{slug: "chem"})

    assert %StudentProfile{user_id: 42, cluster_key: cluster} = profile
    assert is_binary(cluster)
    assert Enum.any?(profile.struggling, &(&1.topic == "periodic_table"))
  end

  test "stub profile works without a user (admin preview)" do
    assert %StudentProfile{user_id: nil, struggling: [_ | _]} = Profiles.get(nil, %{slug: "chem"})
  end

  test "snapshot is JSON-safe" do
    snapshot = %{id: 1} |> Profiles.get(%{slug: "chem"}) |> StudentProfile.snapshot()

    assert snapshot["cluster_key"] == "visual-worked-examples"
    assert [%{"topic" => "periodic_table"} | _] = snapshot["struggling"]
  end

  describe "provider selection" do
    test "follows the Question Bank switch unless a provider is configured" do
      assert Profiles.default_impl(true) == Oli.Dot.Profiles.QuestionBank
      assert Profiles.default_impl(false) == Oli.Dot.Profiles.Stub
    end

    test "config/test.exs pins the stub so tests do not depend on QUESTION_BANK_ENABLED" do
      assert Profiles.impl() == Oli.Dot.Profiles.Stub
    end
  end
end
