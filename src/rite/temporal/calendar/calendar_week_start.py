# =============================================================================
# Docstring
# =============================================================================

"""
Week Start
==========

The first day (Monday by default) of a date's week.

Examples
--------
>>> from datetime import date
>>> from rite.temporal.calendar import calendar_week_start
>>> calendar_week_start(date(2026, 11, 4))
datetime.date(2026, 11, 2)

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


def calendar_week_start(day: date, *, first_weekday: int = 0) -> date:
    """
    Return the first day of the week ``day`` falls in.

    Args:
        day: A date (a datetime counts as its date).
        first_weekday: The weekday weeks start on (0 = Monday, as in ISO
            8601, to 6 = Sunday).

    Returns:
        The date of the week's first day, on or before ``day``.

    Raises:
        ValueError: When ``first_weekday`` is not 0 to 6.

    Examples:
        >>> calendar_week_start(date(2026, 11, 8))
        datetime.date(2026, 11, 2)
        >>> calendar_week_start(date(2026, 11, 4), first_weekday=6)
        datetime.date(2026, 11, 1)
    """
    if not 0 <= first_weekday <= 6:
        raise ValueError(f"first_weekday must be 0 to 6, not {first_weekday}")
    if isinstance(day, datetime):
        day = day.date()
    return day - timedelta(days=(day.weekday() - first_weekday) % 7)


# =============================================================================
# Exports
# =============================================================================

__all__: list[str] = ["calendar_week_start"]
