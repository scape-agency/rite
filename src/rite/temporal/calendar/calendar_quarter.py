# =============================================================================
# Docstring
# =============================================================================

"""
Calendar Quarter
================

The calendar quarter (1-4) of a date.

Examples
--------
>>> from datetime import date
>>> from rite.temporal.calendar import calendar_quarter
>>> calendar_quarter(date(2026, 8, 1))
3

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


def calendar_quarter(day: date) -> int:
    """
    Return the calendar quarter of ``day``: Jan-Mar is 1, Oct-Dec is 4.

    Args:
        day: A date or datetime.

    Returns:
        The quarter, 1-4. Format it as needed: ``f"{d.year}Q{q}"`` for a
        series key, ``f"Q{q} {d.year}"`` for display.

    Examples:
        >>> calendar_quarter(date(2026, 1, 15))
        1
        >>> calendar_quarter(date(2026, 12, 31))
        4
    """
    return (day.month - 1) // 3 + 1


# =============================================================================
# Exports
# =============================================================================

__all__: list[str] = ["calendar_quarter"]
