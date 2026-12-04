# =============================================================================
# Docstring
# =============================================================================

"""
iCalendar Module
================

iCalendar (RFC 5545) and vCard (RFC 6350) text: escape and unescape
values, fold and unfold content lines, write UTC date-times and build
VTIMEZONE components.

"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Local Modules
from .ical_build_vtimezone import (
    ical_build_vtimezone,
    MAX_VTIMEZONE_SPAN_YEARS,
)
from .ical_escape_text import ical_escape_text
from .ical_fold_line import ical_fold_line, MAX_LINE_OCTETS
from .ical_format_utc import ical_format_utc, ICAL_UTC_FORMAT
from .ical_unescape_text import ical_unescape_text
from .ical_unfold_lines import ical_unfold_lines

# =============================================================================
# Exports
# =============================================================================

__all__: list[str] = [
    "ICAL_UTC_FORMAT",
    "MAX_LINE_OCTETS",
    "MAX_VTIMEZONE_SPAN_YEARS",
    "ical_build_vtimezone",
    "ical_escape_text",
    "ical_fold_line",
    "ical_format_utc",
    "ical_unescape_text",
    "ical_unfold_lines",
]
