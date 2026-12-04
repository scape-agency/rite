# =============================================================================
# Test: calendar_easter_sunday
# =============================================================================

"""
Tests for rite.temporal.calendar.calendar_easter_sunday.
"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Standard Library
from datetime import date

# Import | Libraries
import pytest

# Import | Local Modules
from rite.temporal.calendar.calendar_easter_sunday import (
    calendar_easter_sunday,
)

# =============================================================================
# Test Functions
# =============================================================================


@pytest.mark.parametrize(
    "year, expected",
    [
        (1583, date(1583, 4, 10)),
        (1818, date(1818, 3, 22)),
        (1943, date(1943, 4, 25)),
        (2000, date(2000, 4, 23)),
        (2024, date(2024, 3, 31)),
        (2025, date(2025, 4, 20)),
        (2026, date(2026, 4, 5)),
        (2285, date(2285, 3, 22)),
        (9999, date(9999, 3, 28)),
    ],
)
def test_calendar_easter_sunday(year: int, expected: date) -> None:
    """Known Easter dates, including the earliest and latest possible."""
    result = calendar_easter_sunday(year)
    assert result == expected
    assert result.weekday() == 6


@pytest.mark.parametrize("year", [1582, 0, -1, 10000, True])
def test_calendar_easter_sunday_out_of_range(year: int) -> None:
    """Years outside the Gregorian range raise."""
    with pytest.raises(ValueError):
        calendar_easter_sunday(year)


def test_calendar_easter_sunday_matches_oudin() -> None:
    """Agrees with Oudin's algorithm for every Gregorian year."""

    def oudin(year: int) -> date:
        """Easter Sunday by Oudin (1940)."""
        golden = year % 19
        century = year // 100
        h = (
            century
            - century // 4
            - (8 * century + 13) // 25
            + 19 * golden
            + 15
        ) % 30
        i = h - (h // 28) * (1 - (29 // (h + 1)) * ((21 - golden) // 11))
        j = (year + year // 4 + i + 2 - century + century // 4) % 7
        lunar = i - j
        month = 3 + (lunar + 40) // 44
        return date(year, month, lunar + 28 - 31 * (month // 4))

    for year in range(1583, 10000):
        assert calendar_easter_sunday(year) == oudin(year)
