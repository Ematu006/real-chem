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

  test "non-binary input renders as empty" do
    assert Markdown.to_html(nil) == ""
  end
end
