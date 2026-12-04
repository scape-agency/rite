# =============================================================================
# Docstring
# =============================================================================

"""
Degree-Minute Converter
=======================

Convert float to degree-minute format.

Examples
--------
>>> from rite.numeric.coordinates import coordinates_to_degree_minute
>>> coordinates_to_degree_minute(12.5)
(12, 30.0)

"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Standard Library
import math

# =============================================================================
# Functions
# =============================================================================


def coordinates_to_degree_minute(
    value: float, absolute: bool = False
) -> tuple[int, float]:
    """
    Convert float to degree-minute format.

    A negative value carries its sign on the first non-zero part, so a
    value between -1 and 0 keeps it: ``-0.5`` is ``(0, -30.0)``.

    Args:
        value: Float value to convert (e.g. decimal degrees).
        absolute: Drop the sign.

    Returns:
        Tuple of (degrees, minutes).

    Raises:
        ValueError: When ``value`` is NaN or infinite.

    Examples:
        >>> coordinates_to_degree_minute(12.5)
        (12, 30.0)
        >>> coordinates_to_degree_minute(-12.5)
        (-12, 30.0)
        >>> coordinates_to_degree_minute(-0.5)
        (0, -30.0)
        >>> coordinates_to_degree_minute(-12.5, absolute=True)
        (12, 30.0)

    Notes:
        Minutes (as a magnitude) are in range [0, 60).
    """
    if not math.isfinite(value):
        raise ValueError(f"Cannot split a non-finite value: {value!r}")

    negative = not absolute and value < 0
    value = abs(value)

    degrees = int(value)
    minutes = (value - degrees) * 60

    if negative:
        if degrees:
            degrees = -degrees
        else:
            minutes = -minutes

    return degrees, minutes


# =============================================================================
# Exports
# =============================================================================

__all__: list[str] = ["coordinates_to_degree_minute"]
