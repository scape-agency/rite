# =============================================================================
# Test: week and month iteration helpers
# =============================================================================

"""
Tests for calendar_week_start, calendar_week_days, calendar_weeks_from and
calendar_month_starts.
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
from rite.temporal.calendar.calendar_month_starts import (
    calendar_month_starts,
)
from rite.temporal.calendar.calendar_week_days import calendar_week_days
from rite.temporal.calendar.calendar_week_start import calendar_week_start
from rite.temporal.calendar.calendar_weeks_from import calendar_weeks_from

# =============================================================================
# Test Functions
# =============================================================================


@pytest.mark.parametrize(
    "day, expected",
    [
        (date(2026, 11, 4), date(2026, 11, 2)),
        (date(2026, 11, 2), date(2026, 11, 2)),
        (date(2026, 11, 8), date(2026, 11, 2)),
        (date(2027, 1, 1), date(2026, 12, 28)),
        (datetime(2026, 11, 4, 13, 30), date(2026, 11, 2)),
    ],
)
def test_week_start(day: date, expected: date) -> None:
    """The Monday on or before the day; a datetime gives a date."""
    result = calendar_week_start(day)
    assert result == expected
    assert type(result) is date


def test_week_start_first_weekday() -> None:
    """Weeks may start on another day."""
    assert calendar_week_start(date(2026, 11, 4), first_weekday=6) == date(
        2026, 11, 1
    )
    assert calendar_week_start(date(2026, 11, 1), first_weekday=6) == date(
        2026, 11, 1
    )
    assert calendar_week_start(date(2026, 11, 4), first_weekday=2) == date(
        2026, 11, 4
    )
    with pytest.raises(ValueError):
        calendar_week_start(date(2026, 11, 4), first_weekday=7)


def test_week_days() -> None:
    """Seven days from the start, across a month and year end."""
    days = calendar_week_days(date(2026, 11, 2))
    assert len(days) == 7
    assert days[0] == date(2026, 11, 2) and days[-1] == date(2026, 11, 8)
    assert calendar_week_days(date(2026, 12, 28))[-1] == date(2027, 1, 3)
    assert calendar_week_days(datetime(2026, 11, 2, 9))[0] == date(2026, 11, 2)


def test_weeks_from() -> None:
    """Count week starts, the first that of the day's week."""
    assert calendar_weeks_from(date(2026, 11, 4), 3) == [
        date(2026, 11, 2),
        date(2026, 11, 9),
        date(2026, 11, 16),
    ]
    assert calendar_weeks_from(date(2026, 11, 4), 0) == []
    assert calendar_weeks_from(date(2026, 11, 4), -2) == []
    assert calendar_weeks_from(date(2026, 11, 4), 1, first_weekday=6) == [
        date(2026, 11, 1)
    ]


def test_month_starts() -> None:
    """First of each month from start's month up to end (inclusive)."""
    assert list(
        calendar_month_starts(date(2026, 11, 15), date(2027, 2, 1))
    ) == [
        date(2026, 11, 1),
        date(2026, 12, 1),
        date(2027, 1, 1),
        date(2027, 2, 1),
    ]
    assert list(calendar_month_starts(date(2026, 11, 15), date(2027, 1, 31)))[
        -1
    ] == date(2027, 1, 1)
    assert list(
        calendar_month_starts(date(2026, 1, 31), date(2026, 1, 1))
    ) == [date(2026, 1, 1)]
    assert (
        list(calendar_month_starts(date(2026, 3, 1), date(2026, 2, 28))) == []
    )
    assert list(
        calendar_month_starts(datetime(2026, 1, 5, 8), datetime(2026, 2, 1, 0))
    ) == [date(2026, 1, 1), date(2026, 2, 1)]


def test_month_starts_stops_at_the_last_year() -> None:
    """December 9999 is the last month; nothing overflows."""
    assert list(calendar_month_starts(date(9999, 11, 1), date.max)) == [
        date(9999, 11, 1),
        date(9999, 12, 1),
    ]
