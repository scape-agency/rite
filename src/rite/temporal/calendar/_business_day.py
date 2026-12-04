# =============================================================================
# Docstring
# =============================================================================

"""
Business Day Helpers
====================

Private helpers shared by the business-day functions.

"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Standard Library
from collections.abc import Callable, Iterable
from datetime import date, datetime

# =============================================================================
# Constants
# =============================================================================

#: Consecutive non-business days searched before giving up (ten years): a
#: predicate that never accepts a day would otherwise loop forever.
MAX_NON_BUSINESS_DAYS = 3660

#: Saturday and Sunday (Monday is 0).
WEEKEND: tuple[int, ...] = (5, 6)

# =============================================================================
# Functions
# =============================================================================


def as_date(value: date) -> date:
    """Return the calendar date of a date or datetime."""
    return value.date() if isinstance(value, datetime) else value


def business_day_predicate(
    holidays: Iterable[date] | None,
    weekend: Iterable[int],
    is_business_day: Callable[[date], bool] | None,
) -> Callable[[date], bool]:
    """
    Return the function that tells whether a date is a business day.

    Args:
        holidays: Dates that are never business days.
        weekend: Weekday numbers (Monday=0) that are never business days.
        is_business_day: When given, used as is; ``holidays`` and
            ``weekend`` are then ignored.

    Raises:
        ValueError: When ``weekend`` names a day outside 0-6 or all seven.
    """
    if is_business_day is not None:
        return is_business_day
    weekend_days = frozenset(weekend)
    if not weekend_days <= frozenset(range(7)):
        raise ValueError("weekend days must be weekday numbers 0-6")
    if len(weekend_days) == 7:
        raise ValueError("weekend cannot hold all seven weekdays")
    holiday_dates = frozenset(as_date(day) for day in holidays or ())

    def predicate(day: date) -> bool:
        """Return whether ``day`` is neither a weekend day nor a holiday."""
        return day.weekday() not in weekend_days and day not in holiday_dates

    return predicate


# =============================================================================
# Exports
# =============================================================================

__all__: list[str] = [
    "MAX_NON_BUSINESS_DAYS",
    "WEEKEND",
    "as_date",
    "business_day_predicate",
]
