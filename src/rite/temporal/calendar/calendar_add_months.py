# =============================================================================
# Docstring
# =============================================================================

"""
Add Months
==========

Move a date by calendar months.

Examples
--------
>>> from datetime import date
>>> from rite.temporal.calendar import calendar_add_months
>>> calendar_add_months(date(2024, 1, 31), 1)
datetime.date(2024, 2, 29)

"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Standard Library
import calendar
from datetime import date
from typing import TypeVar

# =============================================================================
# Types
# =============================================================================

DateT = TypeVar("DateT", bound=date)

# =============================================================================
# Functions
# =============================================================================


def calendar_add_months(
    start: DateT,
    months: int,
    *,
    max_day: int | None = None,
) -> DateT:
    """
    Return ``start`` moved ``months`` calendar months (negative = back).

    The day of the month is kept when the target month has it, else it
    becomes the target month's last day (Jan 31 + 1 month is Feb 28 or
    29). A datetime keeps its time of day.

    Args:
        start: The start date or datetime.
        months: The number of months to add.
        max_day: Cap the day of the month at this value too, so a
            monthly series stays on one day (``28`` fits every month).

    Returns:
        The shifted date, of the same type as ``start``.

    Raises:
        ValueError: When the result falls outside years 1-9999, or
            ``max_day`` is below 1.

    Examples:
        >>> calendar_add_months(date(2024, 3, 31), -1)
        datetime.date(2024, 2, 29)
        >>> calendar_add_months(date(2024, 1, 30), 2, max_day=28)
        datetime.date(2024, 3, 28)
        >>> calendar_add_months(date(2024, 11, 15), 3)
        datetime.date(2025, 2, 15)
    """
    if max_day is not None and max_day < 1:
        raise ValueError(f"max_day must be at least 1, not {max_day}")
    index = start.month - 1 + months
    year = start.year + index // 12
    month = index % 12 + 1
    if not 1 <= year <= 9999:
        raise ValueError(f"year {year} is out of range")
    last = calendar.monthrange(year, month)[1]
    if max_day is not None:
        last = min(last, max_day)
    return start.replace(year=year, month=month, day=min(start.day, last))


# =============================================================================
# Exports
# =============================================================================

__all__: list[str] = ["calendar_add_months"]
