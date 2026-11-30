defmodule Oli.Dot.Markdown do
  @moduledoc """
  Renders DOT replies (Markdown with MathJax) to HTML.

  Math spans (`\\( ... \\)` inline and `$$ ... $$` display, including `\\ce{...}`
  chemistry) are lifted out before Markdown runs, because Markdown would eat the
  backslashes and treat underscores as emphasis, then restored HTML-escaped so the
  MathJax hook can typeset them.

  Only render text DOT itself produced; it is not sanitized for arbitrary user input.
  """

  defp math_regex, do: ~r/\\\((.+?)\\\)|\$\$(.+?)\$\$/s

  def to_html(text) when is_binary(text) do
    spans = math_regex() |> Regex.scan(text) |> Enum.map(&hd/1)

    protected =
      spans
      |> Enum.with_index()
      |> Enum.reduce(text, fn {span, i}, acc ->
        String.replace(acc, span, placeholder(i), global: false)
      end)

    html = Earmark.as_html!(protected)

    spans
    |> Enum.with_index()
    |> Enum.reduce(html, fn {span, i}, acc ->
      escaped = span |> Phoenix.HTML.html_escape() |> Phoenix.HTML.safe_to_string()
      String.replace(acc, placeholder(i), escaped)
    end)
  end

  def to_html(_), do: ""

  defp placeholder(i), do: "DOTMATH#{i}END"
end
