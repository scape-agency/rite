# =============================================================================
# Test: text_similarity
# =============================================================================

"""
Tests for rite.text.analysis.text_similarity.
"""

# =============================================================================
# Imports
# =============================================================================


# Import | Future
from __future__ import annotations

# Import | Libraries
import pytest

# Import | Local Modules
from rite.text.analysis.text_similarity import text_similarity

# =============================================================================
# Test Functions
# =============================================================================


@pytest.mark.parametrize(
    ("a", "b", "expected"),
    [
        ("hello", "hello", 1.0),
        ("hello", "hallo", 0.8),
        ("abc", "xyz", 0.0),
        ("", "", 1.0),
        ("", "a", 0.0),
        ("a", "", 0.0),
        ("kitten", "sitting", 1 - 3 / 7),
    ],
)
def test_text_similarity(a: str, b: str, expected: float) -> None:
    """One minus the edit distance over the longer length."""
    assert text_similarity(a, b) == pytest.approx(expected)


def test_text_similarity_max_length() -> None:
    """A text over max_length raises ValueError; at the limit it is fine."""
    assert text_similarity("abc", "abd", max_length=3) == pytest.approx(2 / 3)
    with pytest.raises(ValueError, match="longer than 3"):
        text_similarity("abcd", "a", max_length=3)


@pytest.mark.parametrize(("a", "b"), [(None, "a"), ("a", 1)])
def test_text_similarity_refuses_non_strings(a: object, b: object) -> None:
    """Non-strings raise TypeError."""
    with pytest.raises(TypeError, match="two strings"):
        text_similarity(a, b)  # type: ignore[arg-type]
