# =============================================================================
# Docstring
# =============================================================================

"""
Timezone Module
===============

Timezone operations.

This submodule provides utilities for working with timezones
using the standard library zoneinfo module (Python 3.9+).

Examples
--------
>>> from rite.temporal.timezone import timezone_get, timezone_convert
>>> from datetime import datetime, timezone
>>> dt = datetime.now(timezone.utc)
>>> timezone_convert(dt, "Europe/Amsterdam")

"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Local Modules
from .timezone_as_utc_instant import timezone_as_utc_instant
from .timezone_assume_utc import timezone_assume_utc
from .timezone_convert import timezone_convert
from .timezone_format_offset import timezone_format_offset
from .timezone_get import timezone_get
from .timezone_list import timezone_list
from .timezone_normalize_wall_time import timezone_normalize_wall_time
from .timezone_to_naive_utc import timezone_to_naive_utc

# =============================================================================
# Exports
# =============================================================================

__all__: list[str] = [
    "timezone_as_utc_instant",
    "timezone_assume_utc",
    "timezone_convert",
    "timezone_format_offset",
    "timezone_get",
    "timezone_list",
    "timezone_normalize_wall_time",
    "timezone_to_naive_utc",
]
