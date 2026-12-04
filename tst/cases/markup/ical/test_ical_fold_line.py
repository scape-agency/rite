# =============================================================================
# Test: ical_fold_line
# =============================================================================

"""
Tests for rite.markup.ical.ical_fold_line.
"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Libraries
import pytest

# Import | Local Modules
from rite.markup.ical.ical_fold_line import ical_fold_line, MAX_LINE_OCTETS

# =============================================================================
# Test Functions
# =============================================================================


def _unfold(text: str) -> str:
    """Undo folding as RFC 5545 readers do."""
    return text.replace("\r\n ", "")


def test_ical_fold_line_short() -> None:
    """A line within the limit is unchanged."""
    line = "SUMMARY:" + "x" * 67
    assert MAX_LINE_OCTETS == 75
    assert ical_fold_line(line) == line


def test_ical_fold_line_ascii() -> None:
    """Continuation lines start with a space that counts."""
    folded = ical_fold_line("DESCRIPTION:" + "x" * 200)
    parts = folded.split("\r\n")
    assert [len(p) for p in parts] == [75, 75, 64]
    assert all(p.startswith(" ") for p in parts[1:])
    assert _unfold(folded) == "DESCRIPTION:" + "x" * 200


@pytest.mark.parametrize("char", ["é", "€", "\U0001f600"])
def test_ical_fold_line_multibyte(char: str) -> None:
    """No physical line exceeds the limit; no character is split."""
    line = "SUMMARY:" + char * 100
    folded = ical_fold_line(line)
    for part in folded.split("\r\n"):
        assert len(part.encode("utf-8")) <= 75
    assert _unfold(folded) == line


def test_ical_fold_line_custom_limit() -> None:
    """A smaller limit folds sooner; below 5 is refused."""
    assert ical_fold_line("abcdefgh", 5) == "abcde\r\n fgh"
    with pytest.raises(ValueError):
        ical_fold_line("abc", 4)
