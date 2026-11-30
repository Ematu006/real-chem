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

  test "non-binary input renders as empty" do
    assert Markdown.to_html(nil) == ""
  end
end
