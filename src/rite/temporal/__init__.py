# =============================================================================
# Docstring
# =============================================================================

"""
Temporal Module
===============

Date, time, and timezone operations.

This module provides comprehensive utilities for working with dates,
times, durations, timezones, calendars, and formatting using only
Python's standard library.

Submodules
----------
- datetime: Date and time operations
- duration: Time duration utilities
- timezone: Timezone conversions
- calendar: Calendar operations
- formatting: Date/time formatting

Examples
--------
>>> from rite.temporal import datetime_now, duration_from_hours
>>> now = datetime_now()
>>> dur = duration_from_hours(2)

Notes
-----
Legacy classes Timestamp, Duration, and Timezone are still
available for backward compatibility.
"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Local Modules
from .calendar import (
    calendar_add_business_days,
    calendar_add_months,
    calendar_business_days_between,
    calendar_doy_to_month_day,
    calendar_easter_sunday,
    calendar_is_business_day,
    calendar_is_leap_year,
    calendar_month_bounds,
    calendar_month_days,
    calendar_month_starts,
    calendar_quarter,
    calendar_week_days,
    calendar_week_start,
    calendar_weekday,
    calendar_weeks_from,
)
from .datetime import (
    date_parse,
    date_parse_iso,
    datetime_format,
    datetime_from_timestamp,
    datetime_now,
    datetime_parse,
    datetime_parse_iso,
    datetime_parse_lenient,
    datetime_parse_rfc3339,
    datetime_to_timestamp,
)
from .duration import (
    duration_format,
    duration_format_clock,
    duration_format_compact,
    duration_format_minutes,
    duration_format_timestamp,
    duration_from_days,
    duration_from_hours,
    duration_from_minutes,
    duration_from_seconds,
    duration_parse,
    duration_parse_rate,
    duration_parse_timestamp,
    duration_to_seconds,
)
from .formatting import (
    format_date_long,
    format_human_readable,
    format_iso8601,
    format_iso8601_utc,
    format_rfc3339,
)
from .range import range_clamp_dates
from .timezone import (
    timezone_as_utc_instant,
    timezone_assume_utc,
    timezone_convert,
    timezone_format_offset,
    timezone_get,
    timezone_list,
    timezone_normalize_wall_time,
    timezone_to_naive_utc,
)

# =============================================================================
# Exports
# =============================================================================

__all__: list[str] = [
    # DateTime
    "date_parse",
    "date_parse_iso",
    "datetime_format",
    "datetime_from_timestamp",
    "datetime_now",
    "datetime_parse",
    "datetime_parse_iso",
    "datetime_parse_lenient",
    "datetime_to_timestamp",
    "datetime_parse_rfc3339",
    # Duration
    "duration_format",
    "duration_format_clock",
    "duration_format_compact",
    "duration_format_minutes",
    "duration_from_days",
    "duration_from_hours",
    "duration_from_minutes",
    "duration_from_seconds",
    "duration_parse",
    "duration_to_seconds",
    "duration_parse_timestamp",
    # Timezone
    "timezone_as_utc_instant",
    "timezone_convert",
    "timezone_format_offset",
    "timezone_get",
    "timezone_list",
    "timezone_normalize_wall_time",
    "timezone_assume_utc",
    "timezone_to_naive_utc",
    # Calendar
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
    # Formatting
    "format_human_readable",
    "format_date_long",
    "format_iso8601",
    "format_iso8601_utc",
    "format_rfc3339",
    # Range
    "range_clamp_dates",
    "duration_format_timestamp",
    "duration_parse_rate",
]
