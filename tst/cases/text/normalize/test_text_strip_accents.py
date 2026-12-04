# =============================================================================
# Test: text_strip_accents
# =============================================================================

"""
Tests for rite.text.normalize.text_strip_accents.
"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Libraries
import pytest

# Import | Local Modules
from rite.text.normalize.text_strip_accents import text_strip_accents

# =============================================================================
# Test Functions
# =============================================================================


@pytest.mark.parametrize(
    ("text", "expected"),
    [
        ("Crème brûlée", "Creme brulee"),
        ("e\u0301", "e"),
        ("Straße ø ł", "Straße ø ł"),
        ("Αθήνα", "Αθηνα"),
        ("한국어", "한국어"),
        ("ﬁne", "fine"),
        ("", ""),
    ],
)
def test_text_strip_accents(text: str, expected: str) -> None:
    """Accents go; letters without a decomposition and scripts stay."""
    assert text_strip_accents(text) == expected


def test_text_strip_accents_any_value() -> None:
    """None gives an empty string; others are read with str()."""
    assert text_strip_accents(None) == ""
    assert text_strip_accents(12) == "12"
