# =============================================================================
# Test: sanitize_one_line
# =============================================================================

"""
Tests for rite.text.sanitize.sanitize_one_line.
"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Libraries
import pytest

# Import | Local Modules
from rite.text.sanitize.sanitize_one_line import ELLIPSIS, one_line

# =============================================================================
# Test Functions
# =============================================================================


def test_one_line_collapses_white_space() -> None:
    """Every run of white space becomes one space; ends are stripped."""
    assert one_line("Re:\n  the \t plan\r\n") == "Re: the plan"
    assert one_line("a\u2003\u00a0b") == "a b"


def test_one_line_drops_nul() -> None:
    """NUL characters are left out, not turned into spaces."""
    assert one_line("a\x00b") == "ab"


@pytest.mark.parametrize(
    ("value", "expected"),
    [
        (None, ""),
        ("", ""),
        ("   ", ""),
        (0, "0"),
        (12.5, "12.5"),
        (b"x", "b'x'"),
    ],
)
def test_one_line_any_value(value: object, expected: str) -> None:
    """None gives an empty string; anything else is read with str()."""
    assert one_line(value) == expected


def test_one_line_limit_never_exceeded() -> None:
    """A cut text ends with the ellipsis inside the limit."""
    assert ELLIPSIS == "…"
    assert one_line("a long title", 6) == "a lon…"
    assert one_line("a long title", 12) == "a long title"
    for limit in range(0, 15):
        assert len(one_line("a long title here", limit)) <= limit


def test_one_line_limit_strips_before_ellipsis() -> None:
    """White space before the ellipsis goes."""
    assert one_line("ab cd", 4) == "ab…"


@pytest.mark.parametrize(("limit", "expected"), [(1, "…"), (0, ""), (-3, "")])
def test_one_line_tiny_limits(limit: int, expected: str) -> None:
    """A limit without room for text gives the ellipsis or nothing."""
    assert one_line("hello", limit) == expected


def test_one_line_no_limit() -> None:
    """None means no limit."""
    assert one_line("x " * 1000) == ("x " * 1000).strip()


@pytest.mark.parametrize(
    ("value", "expected"),
    [
        ("a\u200bb", "a b"),
        ("a\u2028b\u2029c", "a b c"),
        ("a\x85b", "a b"),
        ("a\x00b", "a b"),
        ("a\u202eb", "a b"),
        ("a\ue000b", "a b"),
        ("\xa0x\u3000", "x"),
        ("caf\xe9 \u2014 ok", "caf\xe9 \u2014 ok"),
    ],
)
def test_one_line_controls(value: str, expected: str) -> None:
    """With ``controls`` every C* and Z* character becomes a space."""
    assert one_line(value, controls=True) == expected


def test_one_line_controls_off_keeps_format_characters() -> None:
    """Without ``controls`` only white space and NUL are handled."""
    assert one_line("a\u200bb") == "a\u200bb"


def test_one_line_controls_with_limit() -> None:
    """The limit applies after the characters are replaced."""
    assert one_line("abc\u200bdef ghi", 6, controls=True) == "abc d…"
