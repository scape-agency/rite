# =============================================================================
# Test: date_parse_iso
# =============================================================================

"""
Tests for rite.temporal.datetime.date_parse_iso.
"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Standard Library
from datetime import date, datetime

# Import | Libraries
import pytest

# Import | Local Modules
from rite.temporal.datetime.date_parse_iso import date_parse_iso

# =============================================================================
# Test Functions
# =============================================================================


@pytest.mark.parametrize(
    "value, expected",
    [
        ("2024-02-29", date(2024, 2, 29)),
        (" 2024-01-31\n", date(2024, 1, 31)),
        (date(2024, 1, 1), date(2024, 1, 1)),
        (datetime(2024, 1, 1, 23, 59), date(2024, 1, 1)),
    ],
)
def test_date_parse_iso_accepts(value: object, expected: date) -> None:
    """YYYY-MM-DD text, dates and datetimes."""
    assert date_parse_iso(value) == expected


@pytest.mark.parametrize(
    "value",
    [
        None,
        "",
        "2023-02-29",
        "2024-13-01",
        "20240101",
        "2024-W01-1",
        "2024-1-1",
        "31-01-2024",
        "2024-01-01T00:00",
        "２０２４-01-01",
        "٢٠٢٤-01-01",
        20240101,
        True,
    ],
)
def test_date_parse_iso_refuses(value: object) -> None:
    """Other forms, impossible days and other types give None."""
    assert date_parse_iso(value) is None


def test_date_parse_iso_bounds() -> None:
    """minimum and maximum are inclusive."""
    low, high = date(2024, 1, 1), date(2024, 12, 31)
    assert date_parse_iso("2024-01-01", minimum=low, maximum=high) == low
    assert date_parse_iso("2024-12-31", minimum=low, maximum=high) == high
    assert date_parse_iso("2023-12-31", minimum=low) is None
    assert date_parse_iso("2025-01-01", maximum=high) is None
