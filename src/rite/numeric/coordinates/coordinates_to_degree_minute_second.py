# =============================================================================
# Docstring
# =============================================================================

"""
Degree-Minute-Second Converter
===============================

Convert float to degree-minute-second format.

Examples
--------
>>> from rite.numeric.coordinates import (
...     coordinates_to_degree_minute_second
... )
>>> coordinates_to_degree_minute_second(12.5)
(12, 30, 0.0)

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


def coordinates_to_degree_minute_second(
    value: float, absolute: bool = False
) -> tuple[int, int, float]:
    """
    Convert float to degree-minute-second format.

    A negative value carries its sign on the first non-zero part, so a
    value between -1 and 0 keeps it: ``-0.5`` is ``(0, -30, 0.0)`` and
    ``-0.001`` is ``(0, 0, -3.6)``.

    Args:
        value: Float value to convert (e.g. decimal degrees).
        absolute: Drop the sign.

    Returns:
        Tuple of (degrees, minutes, seconds).

    Raises:
        ValueError: When ``value`` is NaN or infinite.

    Examples:
        >>> coordinates_to_degree_minute_second(12.5)
        (12, 30, 0.0)
        >>> coordinates_to_degree_minute_second(-12.5)
        (-12, 30, 0.0)
        >>> coordinates_to_degree_minute_second(-0.5)
        (0, -30, 0.0)
        >>> coordinates_to_degree_minute_second(-12.5, absolute=True)
        (12, 30, 0.0)

    Notes:
        Minutes and seconds (as magnitudes) are in range [0, 60).
    """
    if not math.isfinite(value):
        raise ValueError(f"Cannot split a non-finite value: {value!r}")

    negative = not absolute and value < 0
    value = abs(value)

    degrees = int(value)
    minutes_float = (value - degrees) * 60
    minutes = int(minutes_float)
    seconds = (minutes_float - minutes) * 60

    if negative:
        if degrees:
            degrees = -degrees
        elif minutes:
            minutes = -minutes
        else:
            seconds = -seconds

    return degrees, minutes, seconds


# =============================================================================
# Exports
# =============================================================================

__all__: list[str] = ["coordinates_to_degree_minute_second"]
