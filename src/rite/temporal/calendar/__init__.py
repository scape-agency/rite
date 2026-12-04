# =============================================================================
# Docstring
# =============================================================================

"""
Calendar Module
===============

Calendar operations.

This submodule provides utilities for calendar operations
like leap years, days in month, and weekday calculations.

Examples
--------
>>> from rite.temporal.calendar import calendar_is_leap_year
>>> from rite.temporal.calendar import calendar_month_days
>>> calendar_is_leap_year(2024)
True
>>> calendar_month_days(2024, 2)
29

"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Local Modules
from .calendar_add_business_days import calendar_add_business_days
from .calendar_add_months import calendar_add_months
from .calendar_business_days_between import calendar_business_days_between
from .calendar_doy_to_month_day import calendar_doy_to_month_day
from .calendar_easter_sunday import calendar_easter_sunday
from .calendar_is_business_day import calendar_is_business_day
from .calendar_is_leap_year import calendar_is_leap_year
from .calendar_month_bounds import calendar_month_bounds
from .calendar_month_days import calendar_month_days
from .calendar_month_starts import calendar_month_starts
from .calendar_quarter import calendar_quarter
from .calendar_week_days import calendar_week_days
from .calendar_week_start import calendar_week_start
from .calendar_weekday import calendar_weekday
from .calendar_weeks_from import calendar_weeks_from

# =============================================================================
# Exports
# =============================================================================

__all__: list[str] = [
    "calendar_add_business_days",
    "calendar_add_months",
    "calendar_business_days_between",
    "calendar_doy_to_month_day",
    "calendar_easter_sunday",
    "calendar_is_business_day",
    "calendar_is_leap_year",
    "calendar_month_bounds",
    "calendar_month_days",
    "calendar_month_starts",
    "calendar_quarter",
    "calendar_week_days",
    "calendar_week_start",
    "calendar_weekday",
    "calendar_weeks_from",
]
