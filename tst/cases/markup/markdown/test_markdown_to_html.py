# =============================================================================
# Test: markdown_to_html
# =============================================================================

"""
Tests for rite.markup.markdown.markdown_to_html (hostile input included).
"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Libraries
import pytest

# Import | Local Modules
from rite.markup.markdown.markdown_to_html import markdown_to_html

# =============================================================================
# Test Functions
# =============================================================================

REL = 'rel="nofollow noopener noreferrer"'


@pytest.mark.parametrize(
    ("markdown", "expected"),
    [
        ("# Heading", "<h1>Heading</h1>"),
        ("## Sub ##", "<h2>Sub</h2>"),
        ("###### Six", "<h6>Six</h6>"),
        ("####### Seven", "####### Seven"),
        ("#NoSpace", "#NoSpace"),
        ("**bold** and *italic*", "<strong>bold</strong> and <em>italic</em>"),
        ("__bold__ and _em_", "<strong>bold</strong> and <em>em</em>"),
        ("snake_case_name", "snake_case_name"),
        ("2 * 3 * 4", "2 * 3 * 4"),
        ("`a*b*c`", "<code>a*b*c</code>"),
        ("line one\nline two", "line one\nline two"),
    ],
)
def test_markdown_to_html(markdown: str, expected: str) -> None:
    """Headings, emphasis and code."""
    assert markdown_to_html(markdown) == expected


@pytest.mark.parametrize(
    ("markdown", "expected"),
    [
        ("<script>x</script>", "&lt;script&gt;x&lt;/script&gt;"),
        ("<img src=x onerror=alert(1)>", "&lt;img src=x onerror=alert(1)&gt;"),
        ("`<b>`", "<code>&lt;b&gt;</code>"),
        ("\"quotes\" & 'apos'", "&quot;quotes&quot; &amp; &#x27;apos&#x27;"),
        ("a\x00b", "ab"),
        ("# <i>t</i>", "<h1>&lt;i&gt;t&lt;/i&gt;</h1>"),
    ],
)
def test_markdown_to_html_escapes(markdown: str, expected: str) -> None:
    """All input HTML is escaped."""
    assert markdown_to_html(markdown) == expected


def test_markdown_to_html_links() -> None:
    """Safe links become anchors; unsafe ones stay text."""
    assert markdown_to_html("[docs](https://example.org/a_b?x=1&y=2)") == (
        f'<a href="https://example.org/a_b?x=1&amp;y=2" {REL}>docs</a>'
    )
    assert markdown_to_html("[a](/rel)") == f'<a href="/rel" {REL}>a</a>'
    assert markdown_to_html("[x](javascript:alert(1))") == (
        "[x](javascript:alert(1))"
    )
    assert markdown_to_html("[x](//evil.example)") == "[x](//evil.example)"
    assert markdown_to_html('[x](https://a.org/"onclick=)') == (
        f'<a href="https://a.org/&quot;onclick=" {REL}>x</a>'
    )
    assert markdown_to_html("[**b**](https://a.org)") == (
        f'<a href="https://a.org" {REL}><strong>b</strong></a>'
    )
