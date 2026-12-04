# =============================================================================
# Docstring
# =============================================================================

"""
Month Bounds
============

The first and last day of a date's month.

Examples
--------
>>> from datetime import date
>>> from rite.temporal.calendar import calendar_month_bounds
>>> calendar_month_bounds(date(2028, 2, 10))
(datetime.date(2028, 2, 1), datetime.date(2028, 2, 29))

"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Standard Library
import calendar
from datetime import date, datetime

# =============================================================================
# Functions
# =============================================================================


def calendar_month_bounds(day: date) -> tuple[date, date]:
    """
    Return the first and the last day of ``day``'s calendar month.

    Args:
        day: A date (a datetime counts as its date).

    Returns:
        ``(first, last)`` as dates.

    Examples:
        >>> calendar_month_bounds(date(2023, 12, 31))
        (datetime.date(2023, 12, 1), datetime.date(2023, 12, 31))
    """
    if isinstance(day, datetime):
        day = day.date()
    last = calendar.monthrange(day.year, day.month)[1]
    return day.replace(day=1), day.replace(day=last)


# =============================================================================
# Exports
# =============================================================================

__all__: list[str] = ["calendar_month_bounds"]
