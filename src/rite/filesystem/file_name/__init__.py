# =============================================================================
# Docstring
# =============================================================================

"""
File Name Helpers
=================

Sanitize, truncate and de-duplicate file names, and read dates from them.

"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Local Modules
from .filename_date_regex import DATE_DIRECTIVES, filename_date_regex
from .filename_random import filename_random
from .filename_sanitize import filename_sanitize
from .filename_to_date import filename_to_date
from .filename_to_datestring import filename_to_datestring
from .filename_truncate import filename_truncate
from .filename_unique import filename_unique

# =============================================================================
# Module Exports
# =============================================================================

__all__: list[str] = [
    "DATE_DIRECTIVES",
    "filename_date_regex",
    "filename_random",
    "filename_sanitize",
    "filename_to_date",
    "filename_to_datestring",
    "filename_truncate",
    "filename_unique",
]
