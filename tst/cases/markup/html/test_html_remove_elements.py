# =============================================================================
# Test: html_remove_elements
# =============================================================================

"""
Tests for rite.markup.html.html_remove_elements.
"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Libraries
import pytest

# Import | Local Modules
from rite.markup.html.html_remove_elements import html_remove_elements

# =============================================================================
# Test Functions
# =============================================================================


def test_html_remove_elements_basic() -> None:
    """The named elements go with their content; the rest stays."""
    assert (
        html_remove_elements("<div>Keep</div><style>x</style>", ["style"])
        == "<div>Keep</div>"
    )
    assert (
        html_remove_elements(
            "<p>Text</p><script>alert()</script><style>s</style>",
            ["script", "style"],
        )
        == "<p>Text</p>"
    )
    assert html_remove_elements("<p>x</p>", []) == "<p>x</p>"


def test_html_remove_elements_case_and_attributes() -> None:
    """Matching ignores case and allows attributes and spaces."""
    html = '<SCRIPT type="x">a</Script >b<script\n>c</script>d'
    assert html_remove_elements(html, ["script"]) == "bd"


def test_html_remove_elements_unclosed() -> None:
    """An unclosed element takes the rest of the text."""
    assert html_remove_elements("<p>a</p><script>alert(1)", ["script"]) == (
        "<p>a</p>"
    )
    assert html_remove_elements("ok<script", ["script"]) == "ok"


def test_html_remove_elements_nesting() -> None:
    """Nested elements go whole; in script the first end tag closes."""
    assert html_remove_elements("<div><div>a</div>b</div>c", ["div"]) == "c"
    html = '<script>var s = "<script>";</script>after'
    assert html_remove_elements(html, ["script"]) == "after"


def test_html_remove_elements_stray_and_self_closing() -> None:
    """Stray end tags and self-closing tags go."""
    assert html_remove_elements("a</div>b", ["div"]) == "ab"
    assert html_remove_elements("a<div/>b", ["div"]) == "ab"


def test_html_remove_elements_prefix_names_untouched() -> None:
    """A longer tag name sharing the prefix is not matched."""
    assert html_remove_elements("<scripts>x</scripts>", ["script"]) == (
        "<scripts>x</scripts>"
    )


@pytest.mark.parametrize("tag", ["", "a|b", ".*", "1p", "scr ipt"])
def test_html_remove_elements_bad_tag(tag: str) -> None:
    """A tag name that is not valid raises instead of becoming a regex."""
    with pytest.raises(ValueError):
        html_remove_elements("<p>x</p>", [tag])
