# =============================================================================
# Test: text_levenshtein
# =============================================================================

"""
Tests for rite.text.analysis.text_levenshtein.
"""

# =============================================================================
# Imports
# =============================================================================


# Import | Future
from __future__ import annotations

# Import | Libraries
import pytest

# Import | Local Modules
from rite.text.analysis.text_levenshtein import text_levenshtein

# =============================================================================
# Test Functions
# =============================================================================


@pytest.mark.parametrize(
    ("a", "b", "expected"),
    [
        ("", "", 0),
        ("abc", "", 3),
        ("", "abc", 3),
        ("same", "same", 0),
        ("kitten", "sitting", 3),
        ("flaw", "lawn", 2),
        ("Jansen", "Janssen", 1),
        ("abc", "cba", 2),
        ("café", "cafe", 1),
    ],
)
def test_text_levenshtein(a: str, b: str, expected: int) -> None:
    """Known distances, symmetric."""
    assert text_levenshtein(a, b) == expected
    assert text_levenshtein(b, a) == expected
