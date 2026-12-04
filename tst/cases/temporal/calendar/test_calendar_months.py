# =============================================================================
# Test: month helpers
# =============================================================================

"""
Tests for calendar_add_months, calendar_month_bounds, calendar_quarter and
calendar_doy_to_month_day.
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
from rite.temporal.calendar.calendar_add_months import calendar_add_months
from rite.temporal.calendar.calendar_doy_to_month_day import (
    calendar_doy_to_month_day,
)
from rite.temporal.calendar.calendar_month_bounds import (
    calendar_month_bounds,
)
from rite.temporal.calendar.calendar_quarter import calendar_quarter

# =============================================================================
# Test Functions
# =============================================================================


@pytest.mark.parametrize(
    "start, months, expected",
    [
        (date(2024, 1, 31), 1, date(2024, 2, 29)),
        (date(2023, 1, 31), 1, date(2023, 2, 28)),
        (date(2024, 1, 30), 2, date(2024, 3, 30)),
        (date(2024, 3, 31), -1, date(2024, 2, 29)),
        (date(2024, 11, 15), 3, date(2025, 2, 15)),
        (date(2024, 1, 15), -13, date(2022, 12, 15)),
        (date(2024, 5, 5), 0, date(2024, 5, 5)),
        (date(2024, 1, 15), 120, date(2034, 1, 15)),
    ],
)
def test_calendar_add_months(start: date, months: int, expected: date) -> None:
    """The day is kept, or capped at the month's last day."""
    assert calendar_add_months(start, months) == expected


def test_calendar_add_months_max_day_and_datetime() -> None:
    """max_day caps the day; a datetime keeps its time."""
    assert calendar_add_months(date(2024, 1, 30), 2, max_day=28) == date(
        2024, 3, 28
    )
    assert calendar_add_months(date(2024, 1, 10), 1, max_day=28) == date(
        2024, 2, 10
    )
    assert calendar_add_months(datetime(2024, 1, 31, 8, 15), 1) == datetime(
        2024, 2, 29, 8, 15
    )


@pytest.mark.parametrize(
    "start, months, max_day",
    [
        (date(9999, 12, 1), 1, None),
        (date(1, 1, 1), -1, None),
        (date(2024, 1, 1), 1, 0),
    ],
)
def test_calendar_add_months_errors(
    start: date, months: int, max_day: int | None
) -> None:
    """Out-of-range years and a max_day below 1 raise."""
    with pytest.raises(ValueError):
        calendar_add_months(start, months, max_day=max_day)


@pytest.mark.parametrize(
    "day, expected",
    [
        (date(2028, 2, 10), (date(2028, 2, 1), date(2028, 2, 29))),
        (date(2023, 2, 1), (date(2023, 2, 1), date(2023, 2, 28))),
        (date(2023, 12, 31), (date(2023, 12, 1), date(2023, 12, 31))),
        (datetime(2024, 4, 15, 9), (date(2024, 4, 1), date(2024, 4, 30))),
    ],
)
def test_calendar_month_bounds(day: date, expected: tuple[date, date]) -> None:
    """First and last day of the month, as dates."""
    result = calendar_month_bounds(day)
    assert result == expected
    assert all(type(part) is date for part in result)


@pytest.mark.parametrize(
    "month, quarter",
    [(1, 1), (3, 1), (4, 2), (6, 2), (7, 3), (9, 3), (10, 4), (12, 4)],
)
def test_calendar_quarter(month: int, quarter: int) -> None:
    """Jan-Mar is 1 ... Oct-Dec is 4."""
    assert calendar_quarter(date(2026, month, 15)) == quarter


@pytest.mark.parametrize(
    "doy, leap, expected",
    [
        (1, False, (1, 1)),
        (31, False, (1, 31)),
        (32, False, (2, 1)),
        (59, False, (2, 28)),
        (60, False, (3, 1)),
        (60, True, (2, 29)),
        (61, True, (3, 1)),
        (334, False, (11, 30)),
        (335, False, (12, 1)),
        (365, False, (12, 31)),
        (365, True, (12, 30)),
        (366, True, (12, 31)),
    ],
)
def test_calendar_doy_to_month_day(
    doy: int, leap: bool, expected: tuple[int, int]
) -> None:
    """Day of year to (month, day), leap years included."""
    assert calendar_doy_to_month_day(doy, leap=leap) == expected


def test_calendar_doy_to_month_day_matches_stdlib() -> None:
    """Every day of a common and a leap year agrees with datetime."""
    for year, leap in ((2023, False), (2024, True)):
        for doy in range(1, 366 + leap):
            day = date.fromordinal(date(year, 1, 1).toordinal() + doy - 1)
            assert calendar_doy_to_month_day(doy, leap=leap) == (
                day.month,
                day.day,
            )


@pytest.mark.parametrize(
    "doy, leap",
    [(0, False), (366, False), (367, True), (-1, False), (True, False)],
)
def test_calendar_doy_to_month_day_out_of_range(doy: int, leap: bool) -> None:
    """Days outside the year raise."""
    with pytest.raises(ValueError):
        calendar_doy_to_month_day(doy, leap=leap)
