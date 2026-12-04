# =============================================================================
# Test: text_wrap
# =============================================================================

"""
Tests for rite.text.manipulation.text_wrap.
"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Libraries
import pytest

# Import | Local Modules
from rite.text.manipulation.text_wrap import (
    text_wrap,
)

# =============================================================================
# Test Functions
# =============================================================================


def test_text_wrap() -> None:
    """Test text_wrap() function."""
    # Wrap short text
    result = text_wrap("Hello World", 5)
    assert result == ["Hello", "World"]

    # Wrap longer text
    result = text_wrap("A long sentence", 10)
    assert result == ["A long", "sentence"]

    # No wrap needed
    result = text_wrap("Hi", 10)
    assert result == ["Hi"]


def test_text_wrap_empty() -> None:
    """Blank text gives no lines, in both modes."""
    assert text_wrap("") == []
    assert text_wrap("   \n ", keep_paragraphs=True) == []


def test_text_wrap_long_words() -> None:
    """Long words are cut by default and kept whole on request."""
    assert text_wrap("abcdefgh ij", 4) == ["abcd", "efgh", "ij"]
    assert text_wrap("abcdefgh ij", 4, break_long_words=False) == [
        "abcdefgh",
        "ij",
    ]


def test_text_wrap_keep_paragraphs() -> None:
    """Each input line is wrapped on its own; blank lines stay."""
    text = "one two three\n\nfour"
    assert text_wrap(text, 8) == ["one two", "three", "four"]
    assert text_wrap(text, 8, keep_paragraphs=True) == [
        "one two",
        "three",
        "",
        "four",
    ]


@pytest.mark.parametrize("width", [0, -1])
def test_text_wrap_bad_width(width: int) -> None:
    """The width must be positive."""
    with pytest.raises(ValueError):
        text_wrap("hello", width)
