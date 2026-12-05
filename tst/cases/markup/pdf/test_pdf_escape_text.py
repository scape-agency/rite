# =============================================================================
# Test: pdf_escape_text
# =============================================================================

"""
Tests for rite.markup.pdf.pdf_escape_text.
"""

# =============================================================================
# Imports
# =============================================================================


# Import | Future
from __future__ import annotations

# Import | Libraries
import pytest

# Import | Local Modules
from rite.markup.pdf.pdf_escape_text import pdf_escape_text

# =============================================================================
# Test Functions
# =============================================================================


@pytest.mark.parametrize(
    ("text", "expected"),
    [
        ("plain text", "plain text"),
        ("a(b)c", "a\\(b\\)c"),
        ("back\\slash", "back\\\\slash"),
        ("caf" + chr(0xE9), "caf?"),
        ("line\nbreak\r\x00\x7f", "line?break???"),
        ("", ""),
        (None, ""),
        (42, "42"),
    ],
)
def test_pdf_escape_text(text: object, expected: str) -> None:
    """Delimiters escaped; only printable ASCII kept."""
    assert pdf_escape_text(text) == expected


def test_pdf_escape_text_replacement() -> None:
    """An empty replacement drops the characters."""
    assert pdf_escape_text("a" + chr(0x2603) + "b", "") == "ab"
