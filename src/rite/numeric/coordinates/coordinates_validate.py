# =============================================================================
# Docstring
# =============================================================================

"""
Coordinates Validate
====================

Check a WGS 84 latitude and longitude.

"""

# =============================================================================
# Imports
# =============================================================================


# Import | Future
from __future__ import annotations

# Import | Standard Library
from decimal import Decimal
from numbers import Real
from typing import Any

# Import | Local Modules
from rite.conversion.types.types_to_finite_float import types_to_finite_float

# =============================================================================
# Functions
# =============================================================================


def coordinates_validate(lat: Any, lon: Any) -> tuple[float, float]:
    """
    Return ``(lat, lon)`` as floats, raising when they are not a place.

    The latitude must lie in ``[-90, 90]`` and the longitude in
    ``[-180, 180]`` degrees (wrap a longitude first with
    :func:`coordinates_wrap_degrees` to accept any). NaN and
    infinities are refused: they pass no range check written as
    ``not -90 <= lat <= 90`` the wrong way round, and break every
    calculation after it.

    Args:
        lat: The latitude in degrees (an ``int``, ``float``,
            ``Decimal`` or ``Fraction``; not a ``bool`` or a string).
        lon: The longitude in degrees.

    Returns:
        The latitude and longitude.

    Raises:
        TypeError: When a value is not a number.
        ValueError: When a value is not finite or out of range.

    Examples:
        >>> coordinates_validate(52.37, 4.89)
        (52.37, 4.89)
        >>> coordinates_validate(91, 0)
        Traceback (most recent call last):
        ...
        ValueError: latitude must lie in [-90, 90], not 91
    """
    checked = []
    for what, value, limit in (("latitude", lat, 90), ("longitude", lon, 180)):
        if isinstance(value, bool) or not isinstance(value, (Real, Decimal)):
            raise TypeError(f"{what} must be a number, not {value!r}")
        number = types_to_finite_float(value, what)
        if not -limit <= number <= limit:
            raise ValueError(
                f"{what} must lie in [-{limit}, {limit}], not {value!r}"
            )
        checked.append(number)
    return checked[0], checked[1]


# =============================================================================
# Exports
# =============================================================================

__all__: list[str] = ["coordinates_validate"]
