defmodule Oli.Dot.MarkdownTest do
  use ExUnit.Case, async: true

  alias Oli.Dot.Markdown

  test "renders markdown" do
    html = Markdown.to_html("**bold** text")
    assert html =~ "<strong>bold</strong>"
  end

  test "keeps inline math delimiters and content intact for MathJax" do
    html = Markdown.to_html(~S"Use \(\ce{H2O}\) and \(x_1 + y_2\) here")

    assert html =~ ~S"\(\ce{H2O}\)"
    assert html =~ ~S"\(x_1 + y_2\)"
    refute html =~ "<em>"
  end

  test "keeps display math intact and escapes angle brackets" do
    html = Markdown.to_html(~S"$$\ce{A -> B}$$")

    assert html =~ "$$"
    assert html =~ "-&gt;"
  end

  describe "sanitizing" do
    test "no live script, image or javascript: link can come out" do
      html =
        Markdown.to_html(
          ~S"hi <script>alert(1)</script> <img src=x onerror=alert(1)> [a](javascript:alert(1))"
        )

      refute html =~ "<script"
      refute html =~ "<img"
      refute html =~ "javascript:"
    end

    test "raw HTML blocks are stripped and the math around them survives" do
      html =
        Markdown.to_html(~S"""
        inline \(x^2 < 3\) and display $$\ce{A -> B}$$

        <script>alert(1)</script>

        <img src=x onerror=alert(1)>
        """)

      refute html =~ "<script"
      refute html =~ "onerror"
      assert html =~ ~S"\(x^2 &lt; 3\)"
      assert html =~ ~S"$$\ce{A -&gt; B}$$"
    end

    test "a markdown error still renders instead of raising" do
      assert is_binary(Markdown.to_html("[unclosed link](<http://x"))
    end
  end

  describe "in-app course links" do
    test "a link to the student's own section survives as a navigation link" do
      html = Markdown.to_html("Read [Aldol Reactions](/sections/chem-8c/lesson/aldol_reactions).")

      assert html =~
               ~s|<a href="/sections/chem-8c/lesson/aldol_reactions" data-phx-link="redirect" data-phx-link-state="push">Aldol Reactions</a>|

      refute html =~ "DOTLINK"
    end

    test "query strings are kept and escaped" do
      html =
        Markdown.to_html(
          "[Unit 2](/sections/chem/learn?target_resource_id=11&selected_view=outline)"
        )

      assert html =~
               ~s|href="/sections/chem/learn?target_resource_id=11&amp;selected_view=outline"|
    end

    test "several links, and a link inside a list with math in its text" do
      html =
        Markdown.to_html(~S"""
        - [Aldol](/sections/chem/lesson/aldol)
        - [Rate of \(\ce{H2O}\)](/sections/chem/lesson/water)
        - [Aldol](/sections/chem/lesson/aldol)
        """)

      assert length(Regex.scan(~r{href="/sections/chem/lesson/aldol"}, html)) == 2
      assert html =~ ~S">Rate of \(\ce{H2O}\)</a>"
    end

    test "other links are not turned into in-app links" do
      html =
        Markdown.to_html("""
        [bad](javascript:alert(1)) [ext](https://example.com/sections/x) [up](/sections/../admin)
        [other](/admin) [proto](//evil.example/sections/x)
        """)

      refute html =~ "javascript:"
      refute html =~ ~s|href="/sections/../admin"|
      refute html =~ ~s|href="/admin"|
      refute html =~ "//evil.example"
      refute html =~ ~s|data-phx-link="redirect" data-phx-link-state="push">ext<|
    end

    test "link text cannot carry markup" do
      html = Markdown.to_html(~S"[<img src=x onerror=alert(1)>](/sections/chem/lesson/aldol)")

      # whatever the text says, it is escaped text inside the link, not live markup
      refute html =~ "<img"
      refute html =~ ~r/<[^>]*onerror/
      assert html =~ "&lt;img"
    end
  end

  test "non-binary input renders as empty" do
    assert Markdown.to_html(nil) == ""
  end
end
