defmodule Oli.Dot.Responder.ClaudeTest do
  # Sets ANTHROPIC_API_KEY / DOT_MODEL and swaps the HTTP client: global state.
  use ExUnit.Case, async: false

  import ExUnit.CaptureLog
  import Mox

  alias Oli.Dot.Responder.Claude
  alias Oli.Dot.StudentProfile
  alias Oli.Test.MockHTTP

  setup :verify_on_exit!

  setup do
    original_http = Application.get_env(:oli, :http_client)
    original_key = System.get_env("ANTHROPIC_API_KEY")
    original_model = System.get_env("DOT_MODEL")

    Application.put_env(:oli, :http_client, MockHTTP)
    System.put_env("ANTHROPIC_API_KEY", "test-key-123")
    System.delete_env("DOT_MODEL")

    on_exit(fn ->
      restore_app_env(:http_client, original_http)
      restore_env("ANTHROPIC_API_KEY", original_key)
      restore_env("DOT_MODEL", original_model)
    end)
  end

  defp restore_app_env(key, nil), do: Application.delete_env(:oli, key)
  defp restore_app_env(key, value), do: Application.put_env(:oli, key, value)

  defp restore_env(key, nil), do: System.delete_env(key)
  defp restore_env(key, value), do: System.put_env(key, value)

  defp profile do
    %StudentProfile{
      user_id: 1,
      source: :question_bank,
      answered: 12,
      cluster_key: "fast-independent-balanced",
      learning_style: ["fast_paced"],
      style_notes: ["You tend to answer quickly."],
      struggling: [
        %{
          topic: "bank_aldol",
          label: "aldol",
          unit: "2",
          unit_title: "Alpha Carbon Chemistry",
          mastery: 0.31,
          seen: 6,
          missed: [
            %{
              title: "Aldol condensation after dehydration",
              unit: "Unit 2: Alpha Carbon Chemistry",
              href: "/sections/chem/question_bank?unit=2"
            }
          ]
        }
      ]
    }
  end

  defp suggestion do
    %{
      intent: :progress,
      pages: [
        %{
          "title" => "Aldol Reactions",
          "unit" => "Unit 2: Alpha Carbon Chemistry",
          "href" => "/sections/chem/lesson/aldol"
        }
      ],
      practice: [
        %{
          "title" => "Aldol condensation after dehydration",
          "unit" => "Unit 2: Alpha Carbon Chemistry",
          "href" => "/sections/chem/question_bank?unit=2"
        }
      ]
    }
  end

  defp context(overrides \\ %{}) do
    Map.merge(
      %{
        profile: profile(),
        section_slug: "chem",
        suggestion: suggestion(),
        history: [],
        has_image: false,
        last_topic: nil,
        last_level: nil
      },
      overrides
    )
  end

  defp reply(text) do
    body = Jason.encode!(%{"content" => [%{"type" => "text", "text" => text}]})
    {:ok, %{status_code: 200, body: body}}
  end

  describe "with an API key" do
    test "asks Claude with the profile, the hint level and the allowed links" do
      expect(MockHTTP, :post, fn url, body, headers, _opts ->
        send(self(), {:request, url, Jason.decode!(body), headers})

        reply(
          "You are weakest at aldol. Start with [Aldol Reactions](/sections/chem/lesson/aldol)."
        )
      end)

      assert {:ok, response} = Claude.respond("Where am I weak?", context())

      assert_received {:request, url, body, headers}
      assert url == "https://api.anthropic.com/v1/messages"
      assert {"x-api-key", "test-key-123"} in headers
      assert {"anthropic-version", "2023-06-01"} in headers
      assert body["model"] == "claude-sonnet-5-5"
      assert body["messages"] == [%{"role" => "user", "content" => "Where am I weak?"}]

      system = body["system"]
      assert system =~ "hint level is 1 of 3"
      assert system =~ "fast-independent-balanced"
      assert system =~ "**aldol** (Alpha Carbon Chemistry): about 31% mastery over 6 tries"
      assert system =~ "Aldol condensation after dehydration"
      assert system =~ "You tend to answer quickly."
      assert system =~ "/sections/chem/lesson/aldol"
      assert system =~ "/sections/chem/question_bank?unit=2"

      assert response.text =~ "[Aldol Reactions](/sections/chem/lesson/aldol)"
      assert response.topic == "progress"
      assert response.hint_level == 1

      # link cards are built from real data, not by the model
      assert Enum.map(response.blocks, & &1["kind"]) == ["course_pages", "practice"]
    end

    test "the key never appears in the prompt or the reply" do
      expect(MockHTTP, :post, fn _url, body, _headers, _opts ->
        refute body =~ "test-key-123"
        reply("ok")
      end)

      assert {:ok, %{text: text}} = Claude.respond("explain periodic trends", context())
      refute text =~ "test-key-123"
    end

    test "links the model invents are reduced to their text" do
      text =
        "Read [Aldol](/sections/chem/lesson/aldol), [Admin](/admin), " <>
          "[Ext](https://evil.example/x) and ![pic](/sections/chem/lesson/aldol)."

      expect(MockHTTP, :post, fn _url, _body, _headers, _opts -> reply(text) end)

      assert {:ok, %{text: cleaned}} = Claude.respond("where am I weak", context())
      assert cleaned == "Read [Aldol](/sections/chem/lesson/aldol), Admin, Ext and pic."
    end

    test "the ladder level and topic come from the scripted ladder" do
      expect(MockHTTP, :post, fn _url, body, _headers, _opts ->
        assert Jason.decode!(body)["system"] =~ "hint level is 2 of 3"
        reply("Think about effective nuclear charge.")
      end)

      ctx = context(%{last_topic: "periodic_table", last_level: 1})

      assert {:ok, %{topic: "periodic_table", hint_level: 2, text: "Think about" <> _}} =
               Claude.respond("explain periodic trends", ctx)
    end

    test "recent turns are sent as alternating turns starting with the student" do
      expect(MockHTTP, :post, fn _url, body, _headers, _opts ->
        roles = for %{"role" => role} <- Jason.decode!(body)["messages"], do: role
        assert roles == ["user", "assistant", "user"]
        reply("ok")
      end)

      history = [
        %{role: :assistant, content: "Hi, I am DOT."},
        %{role: :user, content: "explain periodic trends"},
        %{role: :assistant, content: "Which trend?"}
      ]

      assert {:ok, _} = Claude.respond("atomic radius", context(%{history: history}))
    end

    test "DOT_MODEL overrides the model" do
      System.put_env("DOT_MODEL", "claude-opus-5-5")

      expect(MockHTTP, :post, fn _url, body, _headers, _opts ->
        assert Jason.decode!(body)["model"] == "claude-opus-5-5"
        reply("ok")
      end)

      assert {:ok, _} = Claude.respond("hello", context())
    end
  end

  describe "falls back to the script" do
    test "without a key, and makes no request" do
      System.delete_env("ANTHROPIC_API_KEY")

      assert {:ok, %{text: text, topic: "periodic_table"}} =
               Claude.respond("explain periodic trends", context())

      assert text =~ "predict"

      System.put_env("ANTHROPIC_API_KEY", "   ")
      assert {:ok, %{text: ^text}} = Claude.respond("explain periodic trends", context())
    end

    test "for an attached image, and makes no request" do
      assert {:ok, %{topic: "image", text: text}} =
               Claude.respond("", context(%{has_image: true}))

      assert text =~ "image"
    end

    test "when the API fails, times out or answers with nonsense" do
      failures = [
        {:ok, %{status_code: 500, body: "boom"}},
        {:ok, %{status_code: 429, body: "{}"}},
        {:error, %HTTPoison.Error{reason: :timeout}},
        {:ok, %{status_code: 200, body: "not json"}},
        {:ok, %{status_code: 200, body: Jason.encode!(%{"content" => []})}}
      ]

      for failure <- failures do
        expect(MockHTTP, :post, fn _url, _body, _headers, _opts -> failure end)

        log =
          capture_log(fn ->
            assert {:ok, %{text: text, topic: "periodic_table"}} =
                     Claude.respond("explain periodic trends", context())

            assert text =~ "predict"
          end)

        assert log =~ "replying from the script"
        refute log =~ "test-key-123"
      end
    end
  end

  test "the scripted responder stays the default" do
    assert Oli.Dot.responder() == Oli.Dot.Responder.Scripted
  end
end
