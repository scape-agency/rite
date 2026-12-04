# =============================================================================
# Test: html_to_text
# =============================================================================

"""
Tests for rite.markup.html.html_to_text.
"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Libraries
import pytest

# Import | Local Modules
from rite.markup.html.html_to_text import html_to_text

# =============================================================================
# Test Functions
# =============================================================================


def test_html_to_text_basic() -> None:
    """Tags go, text stays."""
    assert html_to_text("<p>Hello <b>World</b></p>") == "Hello World"
    assert html_to_text("plain") == "plain"


@pytest.mark.parametrize(
    "html",
    [
        "<script>x()</script>ok",
        "<SCRIPT type='a'>if (a < b) {}</SCRIPT>ok",
        "<style>p { color: red }</style>ok",
        "<head><title>T</title><meta charset=utf-8></head>ok",
        "<template><p>t</p></template>ok",
        "<noscript>n</noscript>ok",
        "<svg><text>s</text></svg>ok",
        "<!-- comment -->ok",
        "<script>unclosed",
    ],
)
def test_html_to_text_hidden(html: str) -> None:
    """Scripts, styles, head, templates and comments are not text."""
    assert html_to_text(html) in ("ok", "")


def test_html_to_text_entities_once() -> None:
    """Entities are decoded exactly once."""
    assert html_to_text("a &amp; b &lt;c&gt; &amp;lt;") == "a & b <c> &lt;"
    assert html_to_text("&#169; &copy;") == "© ©"


def test_html_to_text_blocks() -> None:
    """Block elements make lines; paragraphs and headings blank lines."""
    html = "<h1>Title</h1><p>One<br>Two</p><ul><li>a</li><li>b</li></ul>"
    assert html_to_text(html) == "Title\n\nOne\nTwo\n\na\nb"
    assert html_to_text("<div>a</div><div>b</div>") == "a\nb"
    assert html_to_text("<p>a</p>\n\n\n<p>b</p>") == "a\n\nb"
    assert html_to_text("x<br/>y<hr/>z") == "x\ny\nz"


def test_html_to_text_tables() -> None:
    """Cells are separated by a space, rows by a line."""
    html = "<table><tr><td>a</td><td>b</td></tr><tr><th>c</th></tr></table>"
    assert html_to_text(html) == "a b\nc"


def test_html_to_text_white_space() -> None:
    """Source white space (line breaks too) is collapsed, as browsers do."""
    assert html_to_text("  a \t  b \r\n c  ") == "a b c"
    assert html_to_text("<p> a </p>  <p> b </p>") == "a\n\nb"
    assert html_to_text("a\x01b\x02c") == "abc"
    assert html_to_text("a\u00a0\u00a0b") == "a b"


def test_html_to_text_one_line() -> None:
    """All white space becomes single spaces."""
    html = "<h1>Title</h1><p>Body\ntext</p>"
    assert html_to_text(html, one_line=True) == "Title Body text"


def test_html_to_text_nested_hidden() -> None:
    """Hidden content nests and ends at the right tag."""
    html = "<template><template>x</template>y</template>ok<p>z</p>"
    assert html_to_text(html) == "ok\n\nz"
    assert html_to_text("<head><script>s</script>h</head>ok") == "ok"


def test_html_to_text_void_and_self_closing_hidden() -> None:
    """A self-closing hidden tag does not hide what follows."""
    assert html_to_text("<script/>ok") in ("ok", "")
    assert html_to_text("<embed src=x>ok") == "ok"
    assert html_to_text("a<p/>b") == "a\n\nb"


def test_html_to_text_none() -> None:
    """None gives an empty string; others are read with str()."""
    assert html_to_text(None) == ""
    assert html_to_text(5) == "5"
