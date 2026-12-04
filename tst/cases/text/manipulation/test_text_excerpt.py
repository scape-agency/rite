# =============================================================================
# Test: text_excerpt
# =============================================================================

"""
Tests for rite.text.manipulation.text_excerpt.
"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Libraries
import pytest

# Import | Local Modules
from rite.text.manipulation.text_excerpt import text_excerpt

# =============================================================================
# Test Functions
# =============================================================================


def test_text_excerpt_cuts_at_word() -> None:
    """The cut falls after the last whole word, with an ellipsis."""
    assert text_excerpt("The quick brown fox jumps", 12) == "The quick…"
    assert text_excerpt("short", 12) == "short"


def test_text_excerpt_flattens_first() -> None:
    """White space is collapsed and NULs dropped before measuring."""
    assert text_excerpt("The\n\nquick\x00 brown", 50) == "The quick brown"
    assert text_excerpt(None, 5) == ""


def test_text_excerpt_long_word_cut_mid_word() -> None:
    """When the last space is too early, the word is cut."""
    assert text_excerpt("a abcdefghijklmnop", 10) == "a abcdefg…"


@pytest.mark.parametrize(("limit", "expected"), [(1, "…"), (0, "")])
def test_text_excerpt_tiny_limit(limit: int, expected: str) -> None:
    """A limit without room gives the ellipsis or nothing."""
    assert text_excerpt("hello world", limit) == expected


def test_text_excerpt_custom_suffix() -> None:
    """Another suffix can be given."""
    assert text_excerpt("The quick brown fox", 12, "...") == "The quick..."
