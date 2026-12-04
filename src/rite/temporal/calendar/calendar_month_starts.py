# =============================================================================
# Docstring
# =============================================================================

"""
Month Starts
============

The first day of every month between two dates.

Examples
--------
>>> from datetime import date
>>> from rite.temporal.calendar import calendar_month_starts
>>> list(calendar_month_starts(date(2026, 11, 15), date(2027, 1, 1)))
[datetime.date(2026, 11, 1), datetime.date(2026, 12, 1), \
datetime.date(2027, 1, 1)]

"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Standard Library
from collections.abc import Iterator
from datetime import date, datetime, timedelta

# =============================================================================
# Functions
# =============================================================================


def calendar_month_starts(start: date, end: date) -> Iterator[date]:
    """
    Yield the first day of every month from ``start``'s up to ``end``.

    The first yielded date is the first of ``start``'s month (also when
    ``start`` is later in that month); the last is the latest first of a
    month on or before ``end``. Nothing is yielded when ``end`` is before
    ``start``'s month.

    Args:
        start: A date in the first month (a datetime counts as its date).
        end: The last date that may be yielded (inclusive).

    Yields:
        The first day of each month, in order.

    Examples:
        >>> list(calendar_month_starts(date(2026, 1, 31), date(2026, 2, 28)))
        [datetime.date(2026, 1, 1), datetime.date(2026, 2, 1)]
        >>> list(calendar_month_starts(date(2026, 3, 2), date(2026, 2, 1)))
        []
    """
    if isinstance(start, datetime):
        start = start.date()
    if isinstance(end, datetime):
        end = end.date()
    month = start.replace(day=1)
    while month <= end:
        yield month
        if month.year == date.max.year and month.month == 12:
            return
        month = (month.replace(day=28) + timedelta(days=4)).replace(day=1)


# =============================================================================
# Exports
# =============================================================================

__all__: list[str] = ["calendar_month_starts"]
