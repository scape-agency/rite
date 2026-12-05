# =============================================================================
# Docstring
# =============================================================================

"""
Geometry Point In Polygon
=========================

Test whether a point lies inside a planar polygon (even-odd rule).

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


def geometry_point_in_polygon(
    point: Sequence[float],
    ring: Iterable[Sequence[float]],
) -> bool:
    """
    Return whether ``point`` lies inside the polygon ``ring``.

    A ray cast with the even-odd rule over ``(x, y)`` vertices (more
    items are ignored); the ring may be open or closed and run either
    way, and a self-intersecting ring counts the overlaps as outside.
    A point exactly on an edge may come out either way. A ring of
    fewer than three points contains nothing. For a polygon with
    holes, test the outer ring and each hole.

    Args:
        point: The ``(x, y)`` point.
        ring: The polygon's vertices.

    Returns:
        Whether the point is inside.

    Examples:
        >>> square = [(0, 0), (4, 0), (4, 4), (0, 4)]
        >>> geometry_point_in_polygon((1, 1), square)
        True
        >>> geometry_point_in_polygon((5, 1), square)
        False
    """
    x, y = float(point[0]), float(point[1])
    vertices = [(float(p[0]), float(p[1])) for p in ring]
    if len(vertices) < 3:
        return False
    inside = False
    previous_x, previous_y = vertices[-1]
    for vertex_x, vertex_y in vertices:
        if (vertex_y > y) != (previous_y > y):
            crossing = vertex_x + (y - vertex_y) * (previous_x - vertex_x) / (
                previous_y - vertex_y
            )
            if x < crossing:
                inside = not inside
        previous_x, previous_y = vertex_x, vertex_y
    return inside


# =============================================================================
# Exports
# =============================================================================

__all__: list[str] = ["geometry_point_in_polygon"]
