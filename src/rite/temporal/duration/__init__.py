# =============================================================================
# Docstring
# =============================================================================

"""
Duration Module
===============

Time duration operations.

This submodule provides utilities for creating and manipulating
time durations using timedelta objects.

Examples
--------
>>> from rite.temporal.duration import duration_from_hours
>>> from rite.temporal.duration import duration_to_seconds
>>> dur = duration_from_hours(2)
>>> duration_to_seconds(dur)
7200.0

"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Local Modules
from .duration_format import duration_format
from .duration_format_clock import duration_format_clock
from .duration_format_compact import duration_format_compact
from .duration_format_minutes import duration_format_minutes
from .duration_format_timestamp import duration_format_timestamp
from .duration_from_days import duration_from_days
from .duration_from_hours import duration_from_hours
from .duration_from_minutes import duration_from_minutes
from .duration_from_seconds import duration_from_seconds
from .duration_parse import duration_parse
from .duration_parse_rate import duration_parse_rate
from .duration_parse_timestamp import duration_parse_timestamp
from .duration_to_seconds import duration_to_seconds

# =============================================================================
# Exports
# =============================================================================

__all__: list[str] = [
    "duration_format",
    "duration_format_clock",
    "duration_format_compact",
    "duration_format_minutes",
    "duration_from_days",
    "duration_from_hours",
    "duration_from_minutes",
    "duration_from_seconds",
    "duration_parse",
    "duration_parse_timestamp",
    "duration_to_seconds",
    "duration_format_timestamp",
    "duration_parse_rate",
]
