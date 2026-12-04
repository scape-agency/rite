# =============================================================================
# Test: ical_escape_text, ical_unescape_text
# =============================================================================

"""
Tests for rite.markup.ical.ical_escape_text and ical_unescape_text.
"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Libraries
import pytest

# Import | Local Modules
from rite.markup.ical.ical_escape_text import ical_escape_text
from rite.markup.ical.ical_unescape_text import ical_unescape_text

# =============================================================================
# Test Functions
# =============================================================================


@pytest.mark.parametrize(
    ("text", "expected"),
    [
        ("Room 1; floor 2, east", r"Room 1\; floor 2\, east"),
        ("C:\\new", r"C:\\new"),
        ("a\r\nb\nc\rd", r"a\nb\nc\nd"),
        ("plain", "plain"),
        ("", ""),
    ],
)
def test_ical_escape_text(text: str, expected: str) -> None:
    """Backslash, semicolon, comma and every line break are escaped."""
    assert ical_escape_text(text) == expected


def test_ical_escape_text_one_line() -> None:
    """The result never holds a line break (no content-line injection)."""
    out = ical_escape_text("x\r\nATTENDEE:mailto:evil@example.org\rEND:VEVENT")
    assert "\r" not in out and "\n" not in out


def test_ical_escape_text_any_value() -> None:
    """None gives an empty string; others are read with str()."""
    assert ical_escape_text(None) == ""
    assert ical_escape_text(1.5) == "1.5"


@pytest.mark.parametrize(
    ("text", "expected"),
    [
        (r"a\, b\; c", "a, b; c"),
        (r"line\nnext\Nlast", "line\nnext\nlast"),
        (r"C:\\new", "C:\\new"),
        (r"a\:b", "a:b"),
        (r"keep\x", r"keep\x"),
        ("", ""),
    ],
)
def test_ical_unescape_text(text: str, expected: str) -> None:
    """One pass: an escaped backslash before n is not a line break."""
    assert ical_unescape_text(text) == expected


@pytest.mark.parametrize(
    "text", ["a,b;c\\d\ne", "\\n", "\\\\,", "\u00e9\U0001f600", "x\r\ny"]
)
def test_ical_round_trip(text: str) -> None:
    """Unescape undoes escape (CRLF and CR read back as LF)."""
    expected = text.replace("\r\n", "\n").replace("\r", "\n")
    assert ical_unescape_text(ical_escape_text(text)) == expected
