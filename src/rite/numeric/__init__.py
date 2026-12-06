# =============================================================================
# Docstring
# =============================================================================

"""
Numeric Module
==============

Comprehensive numeric operations and utilities.

This module provides utilities organized into semantic submodules:
- math: Basic math operations (clamp, abs, sign, power, linear systems)
- conversion: Type conversions (decimal, percentage)
- coordinates: Geographic coordinates (DMS, bearing)
- formatting: Locale-aware number formatting (decimal, percent)
- rounding: Rounding operations (round, floor, ceil, trunc)
- statistics: Statistical calculations (mean, median, percentile, ...)
- range: Range operations (normalize, scale, in_range, overlap)
- geometry: Planar polygons (signed area, point in polygon)
- vector: Plain-list vectors (normalize)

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
    coordinates_bearing,
    coordinates_from_degree_minute_second,
    coordinates_to_degree_minute,
    coordinates_to_degree_minute_second,
    coordinates_utm_zone,
    coordinates_validate,
    coordinates_wrap_degrees,
)

# Import | Formatting Utilities
from .formatting import (
    format_decimal,
    format_decimal_plain,
    format_number_locale,
    format_number_pattern,
    format_percent,
    format_percent_plain,
    NUMBER_LOCALES,
    NumberLocale,
)

# Import | Geometry Utilities
from .geometry import geometry_point_in_polygon, geometry_polygon_signed_area

# Import | Math Utilities
from .math import math_abs, math_clamp, math_pow, math_sign, math_solve_linear

# Import | Range Utilities
from .range import range_in_range, range_normalize, range_overlap, range_scale

# Import | Rounding Utilities
from .rounding import (
    NICE_STEPS,
    rounding_ceil,
    rounding_floor,
    rounding_nice,
    rounding_nice_ticks,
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

# Import | Vector Utilities
from .vector import vector_normalize, vector_pack_f32, vector_unpack_f32

# =============================================================================
# Exports
# =============================================================================

__all__: list[str] = [
    # Math Utilities
    "math_clamp",
    "math_abs",
    "math_sign",
    "math_pow",
    "math_solve_linear",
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
    "coordinates_bearing",
    # Formatting Utilities
    "NUMBER_LOCALES",
    "NumberLocale",
    "format_decimal",
    "format_number_locale",
    "format_number_pattern",
    "format_percent",
    "format_percent_plain",
    "format_decimal_plain",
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
    "range_overlap",
    # Geometry Utilities
    "geometry_polygon_signed_area",
    "geometry_point_in_polygon",
    # Vector Utilities
    "vector_normalize",
    "coordinates_utm_zone",
    "coordinates_validate",
    "coordinates_wrap_degrees",
    "NICE_STEPS",
    "rounding_nice",
    "rounding_nice_ticks",
    "vector_pack_f32",
    "vector_unpack_f32",
]
