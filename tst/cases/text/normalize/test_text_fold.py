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

# Import | Standard Library
import unicodedata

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


def test_text_fold_alnum_only() -> None:
    """Only letters and digits stay: the header-matching form."""
    fold = text_fold
    assert fold("Invoice Date", alnum_only=True) == "invoicedate"
    assert fold(" Bedrag_(EUR) ", alnum_only=True) == "bedrageur"
    assert fold("Café", alnum_only=True) == "café"
    assert fold("Café", strip_accents=True, alnum_only=True) == "cafe"
    assert fold("Straße", strip_accents=True, alnum_only=True) == "strasse"
    assert fold("Nr.²", strip_accents=True, alnum_only=True) == "nr2"
    assert fold("ﬁle", strip_accents=True, alnum_only=True) == "file"
    assert fold(None, alnum_only=True) == ""
    assert fold("a\x00b", alnum_only=True) == "ab"


def test_text_fold_alnum_only_matches_nfkd_casefold() -> None:
    """With strip_accents it equals NFKD, casefold, keep alphanumerics."""

    def reference(text: str) -> str:
        folded = unicodedata.normalize("NFKD", text).casefold()
        return "".join(c for c in folded if c.isalnum())

    for text in ("Ελληνικά ᾳ", "한국어", "Ⓐ⒝", "Œuvre", "İstanbul", "x_y-Z"):
        assert text_fold(text, strip_accents=True, alnum_only=True) == (
            reference(text)
        )
