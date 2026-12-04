# =============================================================================
# Docstring
# =============================================================================

"""
DMS to Float Converter
======================

Convert degree-minute-second to float.

Examples
--------
>>> from rite.numeric.coordinates import (
...     coordinates_from_degree_minute_second
... )
>>> coordinates_from_degree_minute_second(12, 30, 0)
12.5

"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Standard Library
import math

# =============================================================================
# Constants
# =============================================================================

_DIRECTIONS: dict[str, int] = {"N": 1, "E": 1, "S": -1, "W": -1}

# =============================================================================
# Functions
# =============================================================================


def coordinates_from_degree_minute_second(
    degrees: float,
    minutes: float = 0,
    seconds: float = 0.0,
    direction: str | None = None,
) -> float:
    """
    Convert degree-minute-second to float.

    The result is negative when ``direction`` is ``"S"`` or ``"W"`` or
    when any part is negative: the sign may sit on the first non-zero
    part, as :func:`coordinates_to_degree_minute_second` writes it, so
    ``(0, -30, 0)`` is ``-0.5``. A direction letter is the only way to
    write a southern or western value whose parts are all written
    unsigned.

    Args:
        degrees: Degrees component.
        minutes: Minutes component (0-59).
        seconds: Seconds component (0-59.999...).
        direction: ``"N"``, ``"E"``, ``"S"``, ``"W"`` (any case) or
            ``None``.

    Returns:
        Float representation (e.g. decimal degrees).

    Raises:
        ValueError: For an unknown direction letter.

    Examples:
        >>> coordinates_from_degree_minute_second(12, 30, 0)
        12.5
        >>> coordinates_from_degree_minute_second(-12, 30, 30)
        -12.508333333333333
        >>> coordinates_from_degree_minute_second(0, -30)
        -0.5
        >>> coordinates_from_degree_minute_second(0, 30, 0, "S")
        -0.5
    """
    magnitude = abs(degrees) + abs(minutes) / 60 + abs(seconds) / 3600

    negative = any(
        math.copysign(1.0, part) < 0 for part in (degrees, minutes, seconds)
    )
    if direction is not None:
        sign = _DIRECTIONS.get(direction.strip().upper())
        if sign is None:
            raise ValueError(f"Unknown direction: {direction!r}")
        negative = negative or sign < 0

    return -magnitude if negative else magnitude


# =============================================================================
# Exports
# =============================================================================

__all__: list[str] = ["coordinates_from_degree_minute_second"]
