# =============================================================================
# Docstring
# =============================================================================

"""
Weeks From
==========

Consecutive week starts, beginning with the week of a date.

Examples
--------
>>> from datetime import date
>>> from rite.temporal.calendar import calendar_weeks_from
>>> calendar_weeks_from(date(2026, 11, 4), 2)
[datetime.date(2026, 11, 2), datetime.date(2026, 11, 9)]

"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Standard Library
from datetime import date, timedelta

# Import | Local Modules
from .calendar_week_start import calendar_week_start

# =============================================================================
# Functions
# =============================================================================


def calendar_weeks_from(
    day: date,
    count: int,
    *,
    first_weekday: int = 0,
) -> list[date]:
    """
    Return the first days of ``count`` consecutive weeks.

    The first is the start of the week ``day`` falls in
    (:func:`calendar_week_start`).

    Args:
        day: A date in the first week (a datetime counts as its date).
        count: How many weeks; zero or less gives an empty list.
        first_weekday: The weekday weeks start on (0 = Monday to
            6 = Sunday).

    Returns:
        The week starts, one week apart.

    Raises:
        ValueError: When ``first_weekday`` is not 0 to 6.

    Examples:
        >>> calendar_weeks_from(date(2026, 12, 30), 2)
        [datetime.date(2026, 12, 28), datetime.date(2027, 1, 4)]
        >>> calendar_weeks_from(date(2026, 12, 30), 0)
        []
    """
    first = calendar_week_start(day, first_weekday=first_weekday)
    return [first + timedelta(weeks=week) for week in range(max(0, count))]


# =============================================================================
# Exports
# =============================================================================

__all__: list[str] = ["calendar_weeks_from"]
