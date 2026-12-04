# =============================================================================
# Test: ical_unfold_lines
# =============================================================================

"""
Tests for rite.markup.ical.ical_unfold_lines.
"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Local Modules
from rite.markup.ical.ical_fold_line import ical_fold_line
from rite.markup.ical.ical_unfold_lines import ical_unfold_lines

# =============================================================================
# Test Functions
# =============================================================================


def test_unfold_crlf_space_and_tab() -> None:
    """A leading space or tab continues the previous line."""
    text = "BEGIN:VEVENT\r\nSUMMARY:Lo\r\n ng\r\n\tday\r\nEND:VEVENT\r\n"
    assert ical_unfold_lines(text) == [
        "BEGIN:VEVENT",
        "SUMMARY:Longday",
        "END:VEVENT",
    ]


def test_unfold_only_one_character_is_removed() -> None:
    """Only the first white space character of a continuation goes."""
    assert ical_unfold_lines("A:x\n  y") == ["A:x y"]


def test_unfold_line_break_kinds() -> None:
    """CRLF, CR and LF all end a line; empty lines are dropped."""
    assert ical_unfold_lines("A:1\rB:2\nC:3\r\n\r\n\nD:4") == [
        "A:1",
        "B:2",
        "C:3",
        "D:4",
    ]
    assert ical_unfold_lines("") == []


def test_unfold_leading_continuation_is_kept() -> None:
    """A continuation with no line before it stays as it is."""
    assert ical_unfold_lines(" A:1\nB:2") == [" A:1", "B:2"]


def test_unfold_reverses_fold() -> None:
    """Unfolding a folded line gives the line back."""
    line = "DESCRIPTION:" + "é" * 120
    assert ical_unfold_lines(ical_fold_line(line) + "\r\n") == [line]
