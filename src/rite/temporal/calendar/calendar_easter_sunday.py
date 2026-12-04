# =============================================================================
# Docstring
# =============================================================================

"""
Easter Sunday
=============

The date of western (Gregorian) Easter Sunday.

Examples
--------
>>> from rite.temporal.calendar import calendar_easter_sunday
>>> calendar_easter_sunday(2024)
datetime.date(2024, 3, 31)

"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Standard Library
from datetime import date

# =============================================================================
# Functions
# =============================================================================


def calendar_easter_sunday(year: int) -> date:
    """
    Return the date of (western) Easter Sunday in ``year``.

    Uses the anonymous Gregorian computus (Meeus/Jones/Butcher), valid
    for every year of the Gregorian calendar.

    Args:
        year: The year, 1583 to 9999.

    Returns:
        Easter Sunday.

    Raises:
        ValueError: When ``year`` is before 1583 or after 9999.

    Examples:
        >>> calendar_easter_sunday(2025)
        datetime.date(2025, 4, 20)
        >>> calendar_easter_sunday(2038)
        datetime.date(2038, 4, 25)
    """
    if isinstance(year, bool) or not 1583 <= year <= 9999:
        raise ValueError("year must be in the Gregorian calendar (1583-9999)")
    golden = year % 19
    century, year_of_century = divmod(year, 100)
    leap_centuries, century_rest = divmod(century, 4)
    correction = (century + 8) // 25
    moon_correction = (century - correction + 1) // 3
    epact = (
        19 * golden + century - leap_centuries - moon_correction + 15
    ) % 30
    leap_years, year_rest = divmod(year_of_century, 4)
    weekday = (32 + 2 * century_rest + 2 * leap_years - epact - year_rest) % 7
    offset = (golden + 11 * epact + 22 * weekday) // 451
    month, day = divmod(epact + weekday - 7 * offset + 114, 31)
    return date(year, month, day + 1)


# =============================================================================
# Exports
# =============================================================================

__all__: list[str] = ["calendar_easter_sunday"]
