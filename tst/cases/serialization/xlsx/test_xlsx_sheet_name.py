# =============================================================================
# Test: xlsx_sheet_name
# =============================================================================

"""
Tests for rite.serialization.xlsx.xlsx_sheet_name.
"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Libraries
import pytest

# Import | Local Modules
from rite.serialization.xlsx.xlsx_sheet_name import xlsx_sheet_name

# =============================================================================
# Test Functions
# =============================================================================

EMOJI = chr(0x1F600)


@pytest.mark.parametrize(
    ("title", "expected"),
    [
        ("Budget", "Budget"),
        ("Q1/Q2: [draft] *?\\", "Q1Q2 draft"),
        ("  'quoted'  ", "quoted"),
        ("it's", "it's"),
        ("a\x00b\x1fc\x7fd", "abcd"),
        ("a" + chr(0xFFFE) + chr(0xFFFF) + chr(0xD800), "a"),
        ("x" * 40, "x" * 31),
        ("x" * 30 + "'y", "x" * 30),
        ("x" * 30 + EMOJI, "x" * 30),
        ("x" * 29 + EMOJI, "x" * 29 + EMOJI),
        ("", "Sheet1"),
        ("[]:*?/", "Sheet1"),
        ("'''", "Sheet1"),
        ("History", "Sheet1"),
        ("HISTORY", "Sheet1"),
        ("History 2", "History 2"),
    ],
)
def test_sheet_name(title: str, expected: str) -> None:
    """Forbidden characters out, 31 UTF-16 units, Sheet1 fallback."""
    assert xlsx_sheet_name(title) == expected
