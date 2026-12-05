# =============================================================================
# Docstring
# =============================================================================

"""
Coordinates Bearing
===================

The initial great-circle bearing from one point to another.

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


def coordinates_bearing(
    lat1: float,
    lon1: float,
    lat2: float,
    lon2: float,
) -> float:
    """
    Return the initial bearing from point 1 to point 2, in degrees.

    The forward azimuth on a sphere (the haversine family of
    formulas): 0 is north, 90 east, always in ``[0, 360)``. Fine for
    headings and labels; use an ellipsoidal (Vincenty or Karney)
    method for surveying. Identical points give ``0.0``.

    Args:
        lat1: Latitude of the start, in degrees.
        lon1: Longitude of the start, in degrees.
        lat2: Latitude of the end, in degrees.
        lon2: Longitude of the end, in degrees.

    Returns:
        The bearing in degrees.

    Examples:
        >>> round(coordinates_bearing(52.0, 4.0, 52.0, 5.0), 3)
        89.606
        >>> coordinates_bearing(0.0, 0.0, -1.0, 0.0)
        180.0
    """
    phi1, phi2 = math.radians(lat1), math.radians(lat2)
    delta = math.radians(lon2 - lon1)
    east = math.sin(delta) * math.cos(phi2)
    north = math.cos(phi1) * math.sin(phi2) - math.sin(phi1) * math.cos(
        phi2
    ) * math.cos(delta)
    bearing = math.degrees(math.atan2(east, north)) % 360.0
    # A tiny negative angle wraps to 360.0 in floating point.
    return 0.0 if bearing >= 360.0 else bearing


# =============================================================================
# Exports
# =============================================================================

__all__: list[str] = ["coordinates_bearing"]
