# =============================================================================
# Docstring
# =============================================================================

"""
Geometry Polygon Signed Area
============================

The signed area of a planar polygon (shoelace formula).

"""

# =============================================================================
# Imports
# =============================================================================


# Import | Future
from __future__ import annotations

# Import | Standard Library
from collections.abc import Iterable, Sequence

# =============================================================================
# Functions
# =============================================================================


def geometry_polygon_signed_area(
    points: Iterable[Sequence[float]],
) -> float:
    """
    Return the signed area of the polygon through ``points``.

    The shoelace formula over ``(x, y)`` points (further items, such
    as ``z``, are ignored). The ring may be open or closed (a repeated
    first point adds nothing). The area is positive when the points
    run counter-clockwise in a y-up system, negative when clockwise;
    take ``abs()`` for the area itself. Fewer than three points give
    ``0.0``.

    Args:
        points: The polygon's vertices.

    Returns:
        The signed area.

    Examples:
        >>> geometry_polygon_signed_area([(0, 0), (4, 0), (4, 3), (0, 3)])
        12.0
        >>> geometry_polygon_signed_area([(0, 0), (0, 3), (4, 3), (4, 0)])
        -12.0
    """
    ring = [(float(p[0]), float(p[1])) for p in points]
    if len(ring) < 3:
        return 0.0
    twice = 0.0
    for (x1, y1), (x2, y2) in zip(ring, ring[1:] + ring[:1]):
        twice += x1 * y2 - x2 * y1
    return twice / 2.0


# =============================================================================
# Exports
# =============================================================================

__all__: list[str] = ["geometry_polygon_signed_area"]
