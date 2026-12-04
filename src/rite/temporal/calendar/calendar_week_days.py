# =============================================================================
# Docstring
# =============================================================================

"""
Week Days
=========

The seven days of a week, from its first day.

Examples
--------
>>> from datetime import date
>>> from rite.temporal.calendar import calendar_week_days
>>> days = calendar_week_days(date(2026, 11, 2))
>>> days[0], days[-1]
(datetime.date(2026, 11, 2), datetime.date(2026, 11, 8))

"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Standard Library
from datetime import date, datetime, timedelta

# =============================================================================
# Functions
# =============================================================================


def calendar_week_days(start: date) -> list[date]:
    """
    Return the seven days of the week that begins on ``start``.

    ``start`` is taken as the first day as it is; pass
    :func:`calendar_week_start` of a date for the week that date falls in.

    Args:
        start: The week's first day (a datetime counts as its date).

    Returns:
        ``start`` and the six days after it.

    Examples:
        >>> [d.day for d in calendar_week_days(date(2026, 12, 28))]
        [28, 29, 30, 31, 1, 2, 3]
    """
    if isinstance(start, datetime):
        start = start.date()
    return [start + timedelta(days=offset) for offset in range(7)]


# =============================================================================
# Exports
# =============================================================================

__all__: list[str] = ["calendar_week_days"]
