# =============================================================================
# Docstring
# =============================================================================

"""
Business Day Check
==================

Tell whether a date is a business day.

Examples
--------
>>> from datetime import date
>>> from rite.temporal.calendar import calendar_is_business_day
>>> calendar_is_business_day(date(2024, 1, 6))
False

"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Standard Library
from collections.abc import Iterable
from datetime import date

# Import | Local Modules
from ._business_day import as_date, business_day_predicate, WEEKEND

# =============================================================================
# Functions
# =============================================================================


def calendar_is_business_day(
    day: date,
    holidays: Iterable[date] | None = None,
    weekend: Iterable[int] = WEEKEND,
) -> bool:
    """
    Return whether ``day`` is neither a weekend day nor a holiday.

    Args:
        day: The date (a datetime counts as its date).
        holidays: Dates that are not business days (datetimes count as
            their date).
        weekend: Weekday numbers (Monday=0) that are not business days.

    Returns:
        True for a business day.

    Raises:
        ValueError: When ``weekend`` names a day outside 0-6 or all seven.

    Examples:
        >>> calendar_is_business_day(date(2024, 1, 5))
        True
        >>> calendar_is_business_day(date(2024, 1, 1), [date(2024, 1, 1)])
        False
        >>> calendar_is_business_day(date(2024, 1, 5), weekend=(4, 5))
        False
    """
    return business_day_predicate(holidays, weekend, None)(as_date(day))


# =============================================================================
# Exports
# =============================================================================

__all__: list[str] = ["calendar_is_business_day"]
