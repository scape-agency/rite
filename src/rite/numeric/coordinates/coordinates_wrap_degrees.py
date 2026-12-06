# =============================================================================
# Docstring
# =============================================================================

"""
Coordinates Wrap Degrees
========================

Fold an angle into one turn.

"""

# =============================================================================
# Imports
# =============================================================================


# Import | Future
from __future__ import annotations

# Import | Standard Library
from decimal import Decimal
import math
from numbers import Real
from typing import Any

# Import | Local Modules
from rite.conversion.types.types_to_finite_float import types_to_finite_float

# =============================================================================
# Functions
# =============================================================================


def coordinates_wrap_degrees(value: Any, *, signed: bool = False) -> float:
    """
    Return the angle ``value`` folded into ``[0, 360)`` degrees.

    With ``signed`` the range is ``[-180, 180)``, the convention for
    longitudes (``180`` becomes ``-180``). Bearings, hues, rotations
    and wind directions use the default. The fold is exact
    (``math.fmod`` and ``math.remainder``), and a tiny negative angle
    that rounds up to a full turn gives ``0.0``, never ``360.0``.

    Args:
        value: The angle in degrees (an ``int``, ``float``,
            ``Decimal`` or ``Fraction``; not a ``bool`` or a string).
        signed: Fold into ``[-180, 180)`` instead.

    Returns:
        The folded angle.

    Raises:
        TypeError: When ``value`` is not a number.
        ValueError: When ``value`` is NaN or infinite.

    Examples:
        >>> coordinates_wrap_degrees(-90)
        270.0
        >>> coordinates_wrap_degrees(190, signed=True)
        -170.0
        >>> coordinates_wrap_degrees(180, signed=True)
        -180.0
    """
    if isinstance(value, bool) or not isinstance(value, (Real, Decimal)):
        raise TypeError(f"an angle must be a number, not {value!r}")
    number = types_to_finite_float(value, "angle")
    if signed:
        folded = math.remainder(number, 360.0)
        return -180.0 if folded >= 180.0 else folded + 0.0
    folded = math.fmod(number, 360.0)
    if folded < 0.0:
        folded += 360.0
    return 0.0 if folded >= 360.0 else folded + 0.0


# =============================================================================
# Exports
# =============================================================================

__all__: list[str] = ["coordinates_wrap_degrees"]
