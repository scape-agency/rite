# =============================================================================
# Test: text_truncate
# =============================================================================

"""
Tests for rite.text.manipulation.text_truncate.
"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Libraries
import pytest

# Import | Local Modules
from rite.text.manipulation.text_truncate import text_truncate

# =============================================================================
# Test Functions
# =============================================================================


def test_text_truncate_basic() -> None:
    """A long text is cut so that text plus suffix fit."""
    assert text_truncate("Hello World", 8) == "Hello..."
    assert text_truncate("Hi", 10) == "Hi"
    assert text_truncate("Hello", 5) == "Hello"


def test_text_truncate_never_longer_than_max_length() -> None:
    """The suffix is cut when it alone does not fit."""
    assert text_truncate("hello world", 1) == "."
    assert text_truncate("hello world", 3) == "..."
    for limit in range(0, 15):
        for suffix in ("", "…", "...", "[more]"):
            result = text_truncate("hello wonderful world", limit, suffix)
            assert len(result) <= max(limit, 0)


@pytest.mark.parametrize("limit", [0, -1, -50])
def test_text_truncate_non_positive(limit: int) -> None:
    """A limit of zero or below gives an empty string."""
    assert text_truncate("hello", limit) == ""


def test_text_truncate_strips_before_suffix() -> None:
    """White space before the suffix is dropped."""
    assert text_truncate("Hello World", 9) == "Hello..."
    assert text_truncate("ab cd", 4, "…") == "ab…"


def test_text_truncate_custom_suffix() -> None:
    """Any suffix, including none."""
    assert text_truncate("Hello World", 5, "") == "Hello"
    assert text_truncate("Hello World", 6, "…") == "Hello…"


def test_text_truncate_word_boundary() -> None:
    """The cut moves back to the last space when that keeps enough."""
    text = "The quick brown fox"
    assert text_truncate(text, 14, word_boundary=True) == "The quick..."
    # The cut falls on a space: nothing to move.
    assert text_truncate(text, 12, word_boundary=True) == "The quick..."
    # A long word is cut mid-word rather than losing most of the room.
    assert (
        text_truncate("a supercalifragilistic", 12, word_boundary=True)
        == "a superca..."
    )
    assert (
        text_truncate("one\ntwo three", 10, word_boundary=True)
        == "one\ntwo..."
    )


def test_text_truncate_any_value() -> None:
    """None gives an empty string; other values are read with str()."""
    assert text_truncate(None, 5) == ""
    assert text_truncate(1234567, 5) == "12..."
