# =============================================================================
# Docstring
# =============================================================================

"""
Add Business Days
=================

Step a number of business days forward or back.

Examples
--------
>>> from datetime import date
>>> from rite.temporal.calendar import calendar_add_business_days
>>> calendar_add_business_days(date(2024, 1, 5), 1)  # Friday
datetime.date(2024, 1, 8)

"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Standard Library
from collections.abc import Callable, Iterable
from datetime import date, timedelta
from typing import TypeVar

# Import | Local Modules
from ._business_day import (
    as_date,
    business_day_predicate,
    MAX_NON_BUSINESS_DAYS,
    WEEKEND,
)

# =============================================================================
# Types
# =============================================================================

DateT = TypeVar("DateT", bound=date)

# =============================================================================
# Functions
# =============================================================================


def calendar_add_business_days(
    start: DateT,
    n: int,
    holidays: Iterable[date] | None = None,
    weekend: Iterable[int] = WEEKEND,
    *,
    is_business_day: Callable[[date], bool] | None = None,
) -> DateT:
    """
    Return the ``n``-th business day after ``start`` (before, if negative).

    ``start`` itself is never counted: a positive ``n`` steps to the
    following business days, a negative one to the preceding ones, and
    ``n == 0`` returns ``start`` unchanged even when it is not a business
    day. So Friday + 1 is Monday and Saturday + 1 is Monday too. The
    next business day is ``n=1``; subtracting is a negative ``n``. This
    is the inverse of :func:`calendar_business_days_between`.

    Args:
        start: The date to count from. A datetime keeps its time of day.
        n: Business days to move; negative moves back.
        holidays: Dates that are not business days (datetimes count as
            their date).
        weekend: Weekday numbers (Monday=0) that are not business days;
            ``()`` for none.
        is_business_day: A predicate that replaces ``holidays`` and
            ``weekend``, e.g. a work calendar's ``is_workday``.

    Returns:
        The business day reached, of the same type as ``start``.

    Raises:
        ValueError: When ``weekend`` is invalid, or no business day is
            found within ten years of consecutive non-business days.

    Examples:
        >>> calendar_add_business_days(date(2024, 1, 8), -1)  # Monday
        datetime.date(2024, 1, 5)
        >>> calendar_add_business_days(date(2024, 1, 5), 1, [date(2024, 1, 8)])
        datetime.date(2024, 1, 9)
    """
    test = business_day_predicate(holidays, weekend, is_business_day)
    step = timedelta(days=1 if n > 0 else -1)
    remaining = abs(n)
    current = start
    skipped = 0
    while remaining:
        current += step
        if test(as_date(current)):
            remaining -= 1
            skipped = 0
            continue
        skipped += 1
        if skipped >= MAX_NON_BUSINESS_DAYS:
            raise ValueError(
                f"no business day within {MAX_NON_BUSINESS_DAYS} days"
            )
    return current


# =============================================================================
# Exports
# =============================================================================

__all__: list[str] = ["calendar_add_business_days"]
