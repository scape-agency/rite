# =============================================================================
# Test: sanitize_html
# =============================================================================

"""
Tests for rite.markup.sanitize.sanitize_html (hostile input included).
"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Libraries
import pytest

# Import | Local Modules
from rite.markup.sanitize.sanitize_html import LINK_REL, sanitize_html

# =============================================================================
# Test Functions
# =============================================================================


def test_sanitize_html_keeps_allowed() -> None:
    """Allowed tags stay, text is escaped."""
    assert sanitize_html("<p>Safe &amp; <b>sound</b></p>") == (
        "<p>Safe &amp; <b>sound</b></p>"
    )
    assert sanitize_html("<ul><li>a</li></ul>") == "<ul><li>a</li></ul>"
    assert sanitize_html("a<br>b<br/>c<hr>") == "a<br>b<br>c<hr>"


@pytest.mark.parametrize(
    ("html", "expected"),
    [
        ("<p>Safe</p><script>Bad</script>", "<p>Safe</p>"),
        ("<p>x<script>alert(1)", "<p>x</p>"),
        ("<script>alert(1)</script >after", "after"),
        ("<SCRIPT>a</SCRIPT>b", "b"),
        ("<style>p{}</style><iframe src=x>i</iframe>ok", "ok"),
        ("<svg><script>x</script></svg>ok", "ok"),
        ("<template><p>t</p></template>ok", "ok"),
        ("<object><object></object>still</object>ok", "ok"),
        ("<script/>visible", "visible"),
        ("<embed src=x>ok", "ok"),
        ("<!-- <script>x</script> -->ok", "ok"),
        ("<!DOCTYPE html>ok", "ok"),
    ],
)
def test_sanitize_html_drops_active_content(html: str, expected: str) -> None:
    """Script-like tags go with their content, even unclosed."""
    assert sanitize_html(html) == expected


@pytest.mark.parametrize(
    "html",
    [
        "<p onclick='x()'>t</p>",
        "<p onmouseover=x>t</p>",
        '<p ONLOAD="x">t</p>',
        "<b style='background:url(javascript:x)'>t</b>",
    ],
)
def test_sanitize_html_drops_handlers(html: str) -> None:
    """Event handlers and styles are never kept."""
    out = sanitize_html(html, attributes={"*": {"onclick", "onload", "style"}})
    low = out.lower()
    assert "onclick" not in low and "onmouseover" not in low
    assert (
        "onload" not in low
        and "style" not in low
        and "javascript" not in low
        and "x()" not in low
    )


def test_sanitize_html_links() -> None:
    """Safe links get rel; unsafe ones are unwrapped."""
    assert sanitize_html('<a href="https://x.org">l</a>') == (
        f'<a href="https://x.org" rel="{LINK_REL}">l</a>'
    )
    assert sanitize_html('<a href="javascript:alert(1)">x</a>') == "x"
    assert sanitize_html('<a href="java&#9;script:alert(1)">x</a>') == "x"
    assert sanitize_html('<a href="/rel">x</a>') == "x"
    assert sanitize_html('<a href="/rel">x</a>', allow_relative=True) == (
        f'<a href="/rel" rel="{LINK_REL}">x</a>'
    )
    assert sanitize_html("<a>x</a>") == "x"
    out = sanitize_html(
        '<a href="https://x.org" rel="opener" target="_top" title="t">l</a>',
        attributes={"a": {"href", "rel", "target", "title"}},
        link_target="_blank",
    )
    assert out == (
        f'<a href="https://x.org" title="t" target="_blank" rel="{LINK_REL}">'
        "l</a>"
    )
    kept = sanitize_html(
        '<a href="https://x.org" target="_top">l</a>',
        attributes={"a": {"href", "target"}},
    )
    assert 'target="_top"' in kept


def test_sanitize_html_url_attributes_checked() -> None:
    """URL attributes on other tags pass through sanitize_url."""
    tags = {"blockquote", "p"}
    attributes = {"blockquote": {"cite"}, "p": {"title", "title"}}
    out = sanitize_html(
        '<blockquote cite="javascript:x">q</blockquote>'
        '<blockquote cite="https://s.org">q</blockquote>',
        tags,
        attributes=attributes,
    )
    assert out == (
        "<blockquote>q</blockquote>"
        '<blockquote cite="https://s.org">q</blockquote>'
    )
    out = sanitize_html(
        '<p title="a" title="b" lang=x>t</p>', tags, attributes=attributes
    )
    assert out == '<p title="a">t</p>'
    assert sanitize_html("<p title>t</p>", tags, attributes=attributes) == (
        '<p title="">t</p>'
    )


def test_sanitize_html_attribute_escaping() -> None:
    """Attribute values are escaped; quotes cannot break out."""
    out = sanitize_html(
        "<p title='a\" onclick=\"x'>t</p>", attributes={"p": {"title"}}
    )
    assert out == '<p title="a&quot; onclick=&quot;x">t</p>'


def test_sanitize_html_images() -> None:
    """Images become labels, alt text or allowed data images."""
    assert sanitize_html('<img src="x.png" alt="A&B">') == "[image: A&amp;B]"
    assert sanitize_html("<img src=x>") == "[image]"
    assert sanitize_html('<img alt="<b>">', images="alt") == "&lt;b&gt;"
    data = "data:image/png;base64,iVBO"
    assert sanitize_html(f'<img src="{data}" alt="a">', data_images=True) == (
        f'<img src="{data}" alt="a">'
    )
    assert sanitize_html(
        '<img src="data:image/svg+xml,x" alt="a">', data_images=True
    ) == ("[image: a]")
    with pytest.raises(ValueError):
        sanitize_html("x", images="html")


def test_sanitize_html_custom_tags() -> None:
    """Custom allowlists; other tags are unwrapped, text kept."""
    assert sanitize_html("<div>Text</div>", ["div"]) == "<div>Text</div>"
    assert sanitize_html("<div><p>T</p></div>", []) == "T"
    assert sanitize_html("<DIV>x</DIV>", ["DIV"]) == "<div>x</div>"
    assert sanitize_html("<script>x</script>", ["script"]) == ""
    assert sanitize_html("a<wbr>b<col>", ["wbr"]) == "a<wbr>b"


def test_sanitize_html_structure_repaired() -> None:
    """Open tags are closed; stray end tags dropped; nesting fixed."""
    assert sanitize_html("<p><b>x") == "<p><b>x</b></p>"
    assert sanitize_html("</p>x</b>") == "x"
    assert sanitize_html("<p><b>x</p>y") == "<p><b>x</b></p>y"
    assert sanitize_html('<p><a href="javascript:x">y</p>z') == "<p>y</p>z"


def test_sanitize_html_text_escaped() -> None:
    """Entities are decoded once and written escaped."""
    assert sanitize_html("&lt;script&gt;") == "&lt;script&gt;"
    assert sanitize_html("a < b > c") == "a &lt; b &gt; c"
    assert sanitize_html("<p onclick=x") in ("", "&lt;p onclick=x")


def test_sanitize_html_non_strings() -> None:
    """None gives an empty string; others are read with str()."""
    assert sanitize_html(None) == ""
    assert sanitize_html(42) == "42"
