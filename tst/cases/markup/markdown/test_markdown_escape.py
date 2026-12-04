# =============================================================================
# Test: markdown_escape
# =============================================================================

"""
Tests for rite.markup.markdown.markdown_escape.
"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Libraries
import pytest

# Import | Local Modules
from rite.markup.markdown.markdown_escape import markdown_escape

# =============================================================================
# Test Functions
# =============================================================================


@pytest.mark.parametrize(
    ("text", "expected"),
    [
        ("# Not a heading", r"\# Not a heading"),
        ("[not](link)", r"\[not\](link)"),
        ("*stars* and `code`", r"\*stars\* and \`code\`"),
        ("a\\b", r"a\\b"),
        ("<b>&amp; & x", r"\<b\>\&amp; & x"),
        ("x|y ~z~", r"x\|y \~z\~"),
        ("snake_case _em_", r"snake_case \_em\_"),
        ("> quote", r"\> quote"),
        ("  - item", r"  \- item"),
        ("+ plus\n= setext", "\\+ plus\n\\= setext"),
        ("1. item", r"1\. item"),
        ("2) item", r"2\) item"),
        ("3.14 is pi", "3.14 is pi"),
        ("plain text", "plain text"),
        ("", ""),
    ],
)
def test_markdown_escape(text: str, expected: str) -> None:
    """One backslash per markup character; plain text unchanged."""
    assert markdown_escape(text) == expected


def test_markdown_escape_single_backslash() -> None:
    """The escape is one backslash, not two."""
    assert markdown_escape("*") == "\\*"
    assert len(markdown_escape("*")) == 2
