# =============================================================================
# Test: sanitize_css
# =============================================================================

"""
Tests for rite.markup.sanitize.sanitize_css.
"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Standard Library
from typing import Any

# Import | Libraries
import pytest

# Import | Local Modules
from rite.markup.sanitize.sanitize_css import sanitize_css

# =============================================================================
# Test Functions
# =============================================================================


@pytest.mark.parametrize(
    ("css", "expected"),
    [
        ("p{color:#f00}", "p{color:#f00}"),
        ("a/* note */b", "a b"),
        ("a/* x */b/* y */c", "a b c"),
        ("a/* open", "a/* open"),
        ("a{background:url(x.png)}", "a{background:none}"),
        ('a{background:url( "x).png" )}', 'a{background:none.png" )}'),
        ("a{background:url('x).png')}", "a{background:none}"),
        ("a{background:URL(x)}", "a{background:none}"),
        ("@import 'x.css'; p{}", " p{}"),
        ("@IMPORT url(x.css) screen;p{}", "p{}"),
        ("@import 'x.css'", ""),
        ("p{b:image-set('a.png' 1x)}", "p{b:none('a.png' 1x)}"),
        ("p{w:expression(alert(1))}", "p{w:none(alert(1))}"),
        ("p{-moz-binding:x}", "p{none(:x}"),
        ("p{behavior : x}", "p{none( x}"),
        ("@font-face{src (x)}", "@font-face{none(x)}"),
        ("p{b:u\\rl(x)}", "p{b:none}"),
        ("p{b:\\75 rl(x)}", "p{b:75 rl(x)}"),
        ("p{content:'</style><script>'}", "p{content:'<\\/style><script>'}"),
        ("", ""),
        (None, ""),
    ],
)
def test_sanitize_css(css: Any, expected: str) -> None:
    """Comments, backslashes, imports, url() and risky constructs go."""
    assert sanitize_css(css) == expected


def test_comment_becomes_space() -> None:
    """A comment inside url cannot join it back into a function."""
    assert sanitize_css("a{b:url/**/(x)}") == "a{b:url (x)}"
