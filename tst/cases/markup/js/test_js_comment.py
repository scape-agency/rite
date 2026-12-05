# =============================================================================
# Test: js_comment
# =============================================================================

"""
Tests for rite.markup.js.js_comment.
"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Libraries
import pytest

# Import | Local Modules
from rite.markup.js.js_comment import js_comment

# =============================================================================
# Test Functions
# =============================================================================


@pytest.mark.parametrize(
    ("text", "expected"),
    [
        ("plain note", "plain note"),
        ("one\ntwo", "one two"),
        ("one\r\n\r\ntwo", "one two"),
        ("a" + chr(0x2028) + "b" + chr(0x2029) + "c", "a b c"),
        ("a\x85b\x0bc\x0cd", "a b c d"),
        ("a\x00\x7f\x9fb", "a b"),
        ("a" + chr(0xDFFF) + "b", "a b"),
        ("  \n padded \n ", "padded"),
        ("keep\ttabs? no", "keep tabs? no"),
        ("caf" + chr(0xE9), "caf" + chr(0xE9)),
        ("", ""),
    ],
)
def test_js_comment(text: str, expected: str) -> None:
    """Runs of breaks and controls become one space; ends stripped."""
    assert js_comment(text) == expected
