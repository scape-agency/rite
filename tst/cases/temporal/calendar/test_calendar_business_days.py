# =============================================================================
# Test: business days
# =============================================================================

"""
Tests for rite.temporal.calendar business-day functions.
"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Standard Library
from datetime import date, datetime, timedelta

# Import | Libraries
import pytest

# Import | Local Modules
from rite.temporal.calendar.calendar_add_business_days import (
    calendar_add_business_days,
)
from rite.temporal.calendar.calendar_business_days_between import (
    calendar_business_days_between,
)
from rite.temporal.calendar.calendar_is_business_day import (
    calendar_is_business_day,
)

# =============================================================================
# Test Functions
# =============================================================================

MONDAY = date(2024, 1, 8)
FRIDAY = date(2024, 1, 5)
SATURDAY = date(2024, 1, 6)


@pytest.mark.parametrize(
    "day, expected",
    [
        (FRIDAY, True),
        (SATURDAY, False),
        (date(2024, 1, 7), False),
        (MONDAY, True),
    ],
)
def test_calendar_is_business_day(day: date, expected: bool) -> None:
    """Weekends are not business days."""
    assert calendar_is_business_day(day) is expected


def test_calendar_is_business_day_holidays_and_weekend() -> None:
    """Holidays (datetimes too) and custom weekends count."""
    assert not calendar_is_business_day(MONDAY, [datetime(2024, 1, 8, 9)])
    assert not calendar_is_business_day(datetime(2024, 1, 8, 12), [MONDAY])
    assert calendar_is_business_day(SATURDAY, weekend=(4,))
    assert not calendar_is_business_day(FRIDAY, weekend=(4,))
    assert calendar_is_business_day(SATURDAY, weekend=())


@pytest.mark.parametrize("weekend", [(7,), (-1,), tuple(range(7))])
def test_calendar_is_business_day_bad_weekend(
    weekend: tuple[int, ...],
) -> None:
    """Weekend days outside 0-6, or all seven, raise."""
    with pytest.raises(ValueError):
        calendar_is_business_day(FRIDAY, weekend=weekend)


@pytest.mark.parametrize(
    "start, n, expected",
    [
        (FRIDAY, 1, MONDAY),
        (SATURDAY, 1, MONDAY),
        (MONDAY, -1, FRIDAY),
        (SATURDAY, -1, FRIDAY),
        (MONDAY, 5, date(2024, 1, 15)),
        (MONDAY, 0, MONDAY),
        (SATURDAY, 0, SATURDAY),
    ],
)
def test_calendar_add_business_days(
    start: date, n: int, expected: date
) -> None:
    """start is never counted; n=0 returns start."""
    assert calendar_add_business_days(start, n) == expected


def test_calendar_add_business_days_holidays_and_type() -> None:
    """Holidays are skipped; a datetime keeps its type and time."""
    assert calendar_add_business_days(FRIDAY, 1, [MONDAY]) == date(2024, 1, 9)
    start = datetime(2024, 1, 5, 17, 30)
    result = calendar_add_business_days(start, 1)
    assert result == datetime(2024, 1, 8, 17, 30)


def test_calendar_add_business_days_predicate_and_guard() -> None:
    """A predicate replaces the rules; one that never accepts gives up."""
    every_day = calendar_add_business_days(
        FRIDAY, 1, is_business_day=lambda day: True
    )
    assert every_day == SATURDAY
    with pytest.raises(ValueError):
        calendar_add_business_days(
            FRIDAY, 1, is_business_day=lambda day: False
        )


@pytest.mark.parametrize(
    "start, end, expected",
    [
        (date(2024, 1, 1), FRIDAY, 4),
        (FRIDAY, MONDAY, 1),
        (MONDAY, FRIDAY, -1),
        (MONDAY, MONDAY, 0),
        (SATURDAY, date(2024, 1, 7), 0),
        (date(2024, 1, 1), date(2024, 1, 31), 22),
    ],
)
def test_calendar_business_days_between(
    start: date, end: date, expected: int
) -> None:
    """Signed count with start excluded and end included."""
    assert calendar_business_days_between(start, end) == expected


def test_calendar_business_days_between_inverse() -> None:
    """It is the inverse of calendar_add_business_days."""
    holidays = [date(2024, 1, 10)]
    for offset in range(-10, 11):
        for n in range(-7, 8):
            start = MONDAY + timedelta(days=offset)
            end = calendar_add_business_days(start, n, holidays)
            assert calendar_business_days_between(start, end, holidays) == n


def test_calendar_business_days_between_inclusive() -> None:
    """inclusive counts both ends and is never negative."""
    week = (date(2024, 1, 1), date(2024, 1, 7))
    assert calendar_business_days_between(*week, inclusive=True) == 5
    assert (
        calendar_business_days_between(
            *week, [date(2024, 1, 1)], inclusive=True
        )
        == 4
    )
    assert calendar_business_days_between(MONDAY, FRIDAY, inclusive=True) == 0
    assert calendar_business_days_between(MONDAY, MONDAY, inclusive=True) == 1


def test_calendar_business_days_between_edges() -> None:
    """Datetimes count as dates; the calendar ends do not overflow."""
    assert (
        calendar_business_days_between(
            datetime(2024, 1, 5, 23), datetime(2024, 1, 8, 1)
        )
        == 1
    )
    assert calendar_business_days_between(date.max, date.max) == 0
    assert (
        calendar_business_days_between(
            date.max - timedelta(days=1), date.max, weekend=()
        )
        == 1
    )
    assert (
        calendar_business_days_between(
            date.max, date.max, weekend=(), inclusive=True
        )
        == 1
    )
    assert (
        calendar_business_days_between(
            FRIDAY, MONDAY, is_business_day=lambda day: True
        )
        == 3
    )
