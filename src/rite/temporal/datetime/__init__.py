# =============================================================================
# Docstring
# =============================================================================

"""
DateTime Module
===============

Date and time operations.

This submodule provides utilities for working with datetime objects
including creation, parsing, formatting, and conversions.

Examples
--------
>>> from datetime import datetime
>>> from rite.temporal.datetime import datetime_format
>>> datetime_format(datetime(2024, 12, 27, 15, 30))
'2024-12-27 15:30:00'

"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Local Modules
from .date_parse import date_parse
from .date_parse_iso import date_parse_iso
from .datetime_format import datetime_format
from .datetime_from_timestamp import datetime_from_timestamp
from .datetime_now import datetime_now
from .datetime_parse import datetime_parse
from .datetime_parse_iso import datetime_parse_iso
from .datetime_parse_lenient import (
    datetime_parse_lenient,
    LENIENT_DATETIME_EMPTY,
    LENIENT_DATETIME_FORMATS,
)
from .datetime_parse_rfc3339 import datetime_parse_rfc3339
from .datetime_to_timestamp import datetime_to_timestamp

# =============================================================================
# Exports
# =============================================================================

__all__: list[str] = [
    "LENIENT_DATETIME_EMPTY",
    "LENIENT_DATETIME_FORMATS",
    "date_parse",
    "date_parse_iso",
    "datetime_format",
    "datetime_from_timestamp",
    "datetime_now",
    "datetime_parse",
    "datetime_parse_iso",
    "datetime_parse_lenient",
    "datetime_parse_rfc3339",
    "datetime_to_timestamp",
]
