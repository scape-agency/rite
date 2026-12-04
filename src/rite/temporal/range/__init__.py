# =============================================================================
# Docstring
# =============================================================================

"""
Date Range Module
=================

Operations on date periods.

Examples
--------
>>> from datetime import date
>>> from rite.temporal.range import range_clamp_dates
>>> range_clamp_dates(date(2024, 1, 1), date(2024, 1, 31), max_days=10)
(datetime.date(2024, 1, 22), datetime.date(2024, 1, 31))

"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Local Modules
from .range_clamp_dates import range_clamp_dates

# =============================================================================
# Exports
# =============================================================================

__all__: list[str] = ["range_clamp_dates"]
