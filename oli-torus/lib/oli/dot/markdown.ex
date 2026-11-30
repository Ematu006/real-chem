defmodule Oli.Dot.Markdown do
  @moduledoc """
  Renders DOT replies (Markdown with MathJax) to safe HTML.

  Math spans (`\\( ... \\)` inline and `$$ ... $$` display, including `\\ce{...}`
  chemistry) are lifted out before Markdown runs, because Markdown would eat the
  backslashes and treat underscores as emphasis. The rendered HTML is then sanitized
  (`HtmlSanitizeEx.basic_html/1`, which drops scripts, event handlers and unsafe URLs),
  and only after that are the math spans restored HTML-escaped so the MathJax hook can
  typeset them.
  """

  defp math_regex, do: ~r/\\\((.+?)\\\)|\$\$(.+?)\$\$/s

  @doc "Converts Markdown (with MathJax spans) to sanitized HTML."
  def to_html(text) when is_binary(text) do
    spans = math_regex() |> Regex.scan(text) |> Enum.map(&hd/1)

    protected =
      spans
      |> Enum.with_index()
      |> Enum.reduce(text, fn {span, i}, acc ->
        String.replace(acc, span, placeholder(i), global: false)
      end)

    html = protected |> render() |> HtmlSanitizeEx.basic_html()

    spans
    |> Enum.with_index()
    |> Enum.reduce(html, fn {span, i}, acc ->
      escaped = span |> Phoenix.HTML.html_escape() |> Phoenix.HTML.safe_to_string()
      String.replace(acc, placeholder(i), escaped)
    end)
  end

  def to_html(_), do: ""

  # Earmark reports problems alongside best-effort HTML; use that rather than crashing.
  defp render(markdown) do
    case Earmark.as_html(markdown) do
      {:ok, html, _messages} -> html
      {:error, html, _messages} -> html
    end
  end

  defp placeholder(i), do: "DOTMATH#{i}END"
end
