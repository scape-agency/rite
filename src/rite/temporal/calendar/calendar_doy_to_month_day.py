# =============================================================================
# Docstring
# =============================================================================

"""
Day of Year to Month and Day
============================

Turn a day-of-year number into a month and day.

Examples
--------
>>> from rite.temporal.calendar import calendar_doy_to_month_day
>>> calendar_doy_to_month_day(60)
(3, 1)
>>> calendar_doy_to_month_day(60, leap=True)
(2, 29)

"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# =============================================================================
# Constants
# =============================================================================

_DAYS = (31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31)

# =============================================================================
# Functions
# =============================================================================


def calendar_doy_to_month_day(
    doy: int, *, leap: bool = False
) -> tuple[int, int]:
    """
    Convert a day of the year (1 = January 1) to ``(month, day)``.

    Args:
        doy: The day of the year: 1-365, or 1-366 in a leap year.
        leap: Whether the year is a leap year (``calendar.isleap(year)``).

    Returns:
        ``(month, day)``, both 1-based.

    Raises:
        ValueError: When ``doy`` is outside the year.

    Examples:
        >>> calendar_doy_to_month_day(1)
        (1, 1)
        >>> calendar_doy_to_month_day(365)
        (12, 31)
        >>> calendar_doy_to_month_day(366, leap=True)
        (12, 31)
    """
    length = 366 if leap else 365
    if isinstance(doy, bool) or not 1 <= doy <= length:
        raise ValueError(f"day of year must be 1-{length}, not {doy!r}")
    remaining = doy
    for month, days in enumerate(_DAYS[:-1], start=1):
        if month == 2 and leap:
            days += 1
        if remaining <= days:
            return month, remaining
        remaining -= days
    return 12, remaining


# =============================================================================
# Exports
# =============================================================================

__all__: list[str] = ["calendar_doy_to_month_day"]
