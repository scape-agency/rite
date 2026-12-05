# =============================================================================
# Test: xlsx_column_letter
# =============================================================================

"""
Tests for rite.serialization.xlsx.xlsx_column_letter.
"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Libraries
import pytest

# Import | Local Modules
from rite.serialization.xlsx.xlsx_column_index import xlsx_column_index
from rite.serialization.xlsx.xlsx_column_letter import xlsx_column_letter
from rite.serialization.xlsx.xlsx_error import XlsxError

# =============================================================================
# Test Functions
# =============================================================================


@pytest.mark.parametrize(
    ("index", "expected"),
    [
        (0, "A"),
        (25, "Z"),
        (26, "AA"),
        (27, "AB"),
        (701, "ZZ"),
        (702, "AAA"),
        (16383, "XFD"),
        (16384, "XFE"),
    ],
)
def test_column_letter(index: int, expected: str) -> None:
    """Zero-based index to letters, also past XFD."""
    assert xlsx_column_letter(index) == expected


def test_inverse_of_column_index() -> None:
    """Letters read back as the same index for every Excel column."""
    for index in range(16384):
        assert xlsx_column_index(xlsx_column_letter(index)) == index


def test_negative() -> None:
    """A negative index is refused."""
    with pytest.raises(XlsxError):
        xlsx_column_letter(-1)
