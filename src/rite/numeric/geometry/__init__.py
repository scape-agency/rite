# =============================================================================
# Docstring
# =============================================================================

"""
Planar Geometry
===============

Plain 2-D polygon helpers on ``(x, y)`` points: signed area and
point-in-polygon.

"""

# =============================================================================
# Imports
# =============================================================================


# Import | Future
from __future__ import annotations

# Import | Local Modules
from .geometry_point_in_polygon import geometry_point_in_polygon
from .geometry_polygon_signed_area import geometry_polygon_signed_area

# =============================================================================
# Exports
# =============================================================================

__all__: list[str] = [
    "geometry_point_in_polygon",
    "geometry_polygon_signed_area",
]
