# =============================================================================
# Test: text_fold
# =============================================================================

"""
Tests for rite.text.normalize.text_fold.
"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Local Modules
from rite.text.normalize.text_fold import text_fold

# =============================================================================
# Test Functions
# =============================================================================


def test_text_fold_default() -> None:
    """White space collapsed, case folded, NULs dropped."""
    assert text_fold("  Ada   LOVELACE ") == "ada lovelace"
    assert text_fold("Straße") == text_fold("STRASSE")
    assert text_fold("a\x00b") == "ab"
    assert text_fold("Café!") == "café!"


def test_text_fold_options() -> None:
    """Accents and punctuation can be stripped."""
    assert text_fold("Café", strip_accents=True) == "cafe"
    assert text_fold("a-b,c", strip_punctuation=True) == "a b c"
    assert (
        text_fold(
            "Café, s'il vous plaît!",
            strip_accents=True,
            strip_punctuation=True,
        )
        == "cafe s il vous plait"
    )
    assert text_fold("snake_case", strip_punctuation=True) == "snake_case"


def test_text_fold_any_value() -> None:
    """None gives an empty string; others are read with str()."""
    assert text_fold(None) == ""
    assert text_fold(3) == "3"
