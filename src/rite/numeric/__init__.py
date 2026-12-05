# =============================================================================
# Docstring
# =============================================================================

"""
Numeric Module
==============

Comprehensive numeric operations and utilities.

This module provides utilities organized into semantic submodules:
- math: Basic math operations (clamp, abs, sign, power)
- conversion: Type conversions (decimal, percentage)
- coordinates: Geographic coordinate conversions (DMS)
- formatting: Locale-aware number formatting (decimal, percent)
- rounding: Rounding operations (round, floor, ceil, trunc)
- statistics: Statistical calculations (mean, median, percentile, ...)
- range: Range operations (normalize, scale, in_range)

Examples
--------
>>> from rite.numeric import math_clamp, statistics_mean
>>> math_clamp(5, 0, 10)
5
>>> statistics_mean([1, 2, 3, 4, 5])
3.0

"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Local Modules
# Import | Conversion Utilities
from .conversion import (
    conversion_from_percentage,
    conversion_looks_like_number,
    conversion_parse_decimal,
    conversion_to_decimal,
    conversion_to_percentage,
)

# Import | Coordinate Utilities
from .coordinates import (
    coordinates_from_degree_minute_second,
    coordinates_to_degree_minute,
    coordinates_to_degree_minute_second,
)

# Import | Formatting Utilities
from .formatting import (
    format_decimal,
    format_number_locale,
    format_number_pattern,
    format_percent,
    format_percent_plain,
    NUMBER_LOCALES,
    NumberLocale,
)

# Import | Math Utilities
from .math import math_abs, math_clamp, math_pow, math_sign

# Import | Range Utilities
from .range import range_in_range, range_normalize, range_scale

# Import | Rounding Utilities
from .rounding import (
    rounding_ceil,
    rounding_floor,
    rounding_round,
    rounding_trunc,
)

# Import | Statistics Utilities
from .statistics import (
    statistics_max,
    statistics_mean,
    statistics_median,
    statistics_min,
    statistics_percentile,
    statistics_sum,
    statistics_weighted_mean,
)

# =============================================================================
# Exports
# =============================================================================

__all__: list[str] = [
    # Math Utilities
    "math_clamp",
    "math_abs",
    "math_sign",
    "math_pow",
    # Conversion Utilities
    "conversion_to_decimal",
    "conversion_to_percentage",
    "conversion_from_percentage",
    "conversion_looks_like_number",
    "conversion_parse_decimal",
    # Coordinate Utilities
    "coordinates_to_degree_minute",
    "coordinates_to_degree_minute_second",
    "coordinates_from_degree_minute_second",
    # Formatting Utilities
    "NUMBER_LOCALES",
    "NumberLocale",
    "format_decimal",
    "format_number_locale",
    "format_number_pattern",
    "format_percent",
    "format_percent_plain",
    # Rounding Utilities
    "rounding_round",
    "rounding_floor",
    "rounding_ceil",
    "rounding_trunc",
    # Statistics Utilities
    "statistics_mean",
    "statistics_median",
    "statistics_percentile",
    "statistics_weighted_mean",
    "statistics_sum",
    "statistics_min",
    "statistics_max",
    # Range Utilities
    "range_in_range",
    "range_normalize",
    "range_scale",
]
