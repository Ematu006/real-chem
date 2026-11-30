defmodule Oli.Dot.Markdown do
  @moduledoc """
  Renders DOT replies (Markdown with MathJax) to safe HTML.

  Math spans (`\\( ... \\)` inline and `$$ ... $$` display, including `\\ce{...}`
  chemistry) are lifted out before Markdown runs, because Markdown would eat the
  backslashes and treat underscores as emphasis. The rendered HTML is then sanitized
  (`HtmlSanitizeEx.basic_html/1`, which drops scripts, event handlers and unsafe URLs),
  and only after that are the math spans restored HTML-escaped so the MathJax hook can
  typeset them.

  Links to the student's own course (`[Aldol](/sections/<slug>/lesson/<page>)`) are the one
  kind of link DOT writes. Rather than rely on how the sanitizer treats relative URLs, they
  are handled like math: a link whose target is a plain `/sections/...` path (no `..`, no
  scheme, only URL-safe characters) is lifted out before sanitizing and rebuilt afterwards as
  an in-app navigation link. Every other link goes through the sanitizer as before, so
  `javascript:` and external URLs are still dropped or stripped by it.
  """

  defp math_regex, do: ~r/\\\((.+?)\\\)|\$\$(.+?)\$\$/s

  defp link_regex, do: ~r/<a href="(\/sections\/[^"\s<>]*)">([^<]*)<\/a>/

  defp safe_path_regex, do: ~r/\A\/sections\/[A-Za-z0-9_\-.\/]*(\?[A-Za-z0-9_\-.=&%]*)?\z/

  @doc "Converts Markdown (with MathJax spans) to sanitized HTML."
  def to_html(text) when is_binary(text) do
    spans = math_regex() |> Regex.scan(text) |> Enum.map(&hd/1)

    protected =
      spans
      |> Enum.with_index()
      |> Enum.reduce(text, fn {span, i}, acc ->
        String.replace(acc, span, placeholder(i), global: false)
      end)

    {rendered, links} = protected |> render() |> lift_links()

    html =
      rendered
      |> HtmlSanitizeEx.basic_html()
      |> unlink_other_relative_links()
      |> restore_links(links)

    spans
    |> Enum.with_index()
    |> Enum.reduce(html, fn {span, i}, acc ->
      escaped = span |> Phoenix.HTML.html_escape() |> Phoenix.HTML.safe_to_string()
      String.replace(acc, placeholder(i), escaped)
    end)
  end

  def to_html(_), do: ""

  # Pulls safe in-app links out of the rendered HTML, leaving a placeholder for each.
  defp lift_links(html) do
    link_regex()
    |> Regex.scan(html)
    |> Enum.reduce({html, []}, fn [whole, href, text], {acc, links} ->
      path = String.replace(href, "&amp;", "&")

      case safe_path?(path) do
        true ->
          placeholder = link_placeholder(length(links))
          {String.replace(acc, whole, placeholder, global: false), links ++ [{path, text}]}

        false ->
          {acc, links}
      end
    end)
  end

  # Defence in depth: the only relative links DOT shows are the whitelisted ones lifted
  # above. A relative link that is still here (`/admin`, `//host/x`, `/sections/../x`)
  # is reduced to its text; http(s) and mailto links stay as the sanitizer left them.
  defp unlink_other_relative_links(html) do
    Regex.replace(~r/<a href="(?!https?:\/\/|mailto:)[^"]*">(.*?)<\/a>/s, html, "\\1")
  end

  defp safe_path?(path),
    do: Regex.match?(safe_path_regex(), path) and not String.contains?(path, "..")

  defp restore_links(html, links) do
    links
    |> Enum.with_index()
    |> Enum.reduce(html, fn {{path, text}, i}, acc ->
      href = path |> Phoenix.HTML.html_escape() |> Phoenix.HTML.safe_to_string()

      anchor =
        ~s|<a href="#{href}" data-phx-link="redirect" data-phx-link-state="push">#{text}</a>|

      String.replace(acc, link_placeholder(i), anchor)
    end)
  end

  # Earmark reports problems alongside best-effort HTML; use that rather than crashing.
  defp render(markdown) do
    case Earmark.as_html(markdown) do
      {:ok, html, _messages} -> html
      {:error, html, _messages} -> html
    end
  end

  defp placeholder(i), do: "DOTMATH#{i}END"
  defp link_placeholder(i), do: "DOTLINK#{i}END"
end
