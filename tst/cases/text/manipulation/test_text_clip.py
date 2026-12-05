# =============================================================================
# Test: text_clip
# =============================================================================

"""
Tests for rite.text.manipulation.text_clip.
"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Local Modules
from rite.text.manipulation.text_clip import text_clip

# =============================================================================
# Test Functions
# =============================================================================


def test_text_clip_strips_and_cuts() -> None:
    """The text is stripped, then cut hard without an ellipsis."""
    assert text_clip("  hello world  ", 5) == "hello"
    assert text_clip("hi", 5) == "hi"


def test_text_clip_drops_nul_keeps_line_breaks() -> None:
    """NULs go before the cut; inner line breaks stay."""
    assert text_clip("a\x00b\nc", 10) == "ab\nc"
    assert text_clip("\x00\x00abc", 2) == "ab"


def test_text_clip_edge_values() -> None:
    """None, non-strings and non-positive limits."""
    assert text_clip(None, 5) == ""
    assert text_clip(12345, 3) == "123"
    assert text_clip("abc", 0) == ""
    assert text_clip("abc", -1) == ""


def test_text_clip_folds_crlf_and_cr() -> None:
    """CRLF and a lone CR become LF, before the cut."""
    assert text_clip("a\r\nb\rc\nd", 20) == "a\nb\nc\nd"
    assert text_clip("ab\r\ncd", 4) == "ab\nc"
    assert text_clip("\r\n x \r\n", 5) == "x"
