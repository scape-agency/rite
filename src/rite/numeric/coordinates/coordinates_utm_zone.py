# =============================================================================
# Docstring
# =============================================================================

"""
Coordinates UTM Zone
====================

The UTM zone number of a WGS 84 position.

"""

# =============================================================================
# Imports
# =============================================================================


# Import | Future
from __future__ import annotations

# Import | Standard Library
from typing import Any

# Import | Local Modules
from rite.numeric.coordinates.coordinates_validate import coordinates_validate
from rite.numeric.coordinates.coordinates_wrap_degrees import (
    coordinates_wrap_degrees,
)

# =============================================================================
# Functions
# =============================================================================


def coordinates_utm_zone(*, lat: Any, lon: Any) -> int:
    """
    Return the UTM zone number (1 to 60) of a latitude and longitude.

    Six-degree zones from 180° W, with the two exceptions of the
    grid: zone 32V is widened west over south-west Norway, and
    Svalbard uses 31X, 33X, 35X and 37X only. The arguments are
    keyword-only because copies of this function disagree on the
    order.

    Args:
        lat: The latitude in degrees, from -80 to 84 (the UTM range;
            the polar regions use UPS).
        lon: The longitude in degrees; any finite value is wrapped.

    Returns:
        The zone number.

    Raises:
        TypeError: When a value is not a number.
        ValueError: When a value is not finite or the latitude lies
            outside the UTM range.

    Examples:
        >>> coordinates_utm_zone(lat=52.37, lon=4.89)
        31
        >>> coordinates_utm_zone(lat=60.0, lon=5.0)
        32
    """
    lon = coordinates_wrap_degrees(lon, signed=True)
    lat, lon = coordinates_validate(lat, lon)
    if not -80.0 <= lat <= 84.0:
        raise ValueError(
            f"latitude {lat} lies outside the UTM range (-80 to 84); "
            "use UPS for the polar regions"
        )
    # South-west Norway: zone 32V is widened westwards.
    if 56.0 <= lat < 64.0 and 3.0 <= lon < 12.0:
        return 32
    # Svalbard: zones 32X, 34X and 36X are not used.
    if lat >= 72.0 and 0.0 <= lon < 42.0:
        if lon < 9.0:
            return 31
        if lon < 21.0:
            return 33
        if lon < 33.0:
            return 35
        return 37
    return min(int((lon + 180.0) // 6.0) + 1, 60)


# =============================================================================
# Exports
# =============================================================================

__all__: list[str] = ["coordinates_utm_zone"]
