# =============================================================================
# Test: geometry_polygon_signed_area
# =============================================================================

"""
Tests for rite.numeric.geometry.geometry_polygon_signed_area.
"""

# =============================================================================
# Imports
# =============================================================================


# Import | Future
from __future__ import annotations

# Import | Libraries
import pytest

# Import | Local Modules
from rite.numeric.geometry.geometry_polygon_signed_area import (
    geometry_polygon_signed_area,
)

# =============================================================================
# Test Functions
# =============================================================================


SQUARE = [(0, 0), (2, 0), (2, 2), (0, 2)]


@pytest.mark.parametrize(
    ("points", "expected"),
    [
        (SQUARE, 4.0),
        (list(reversed(SQUARE)), -4.0),
        (SQUARE + [SQUARE[0]], 4.0),
        ([(0, 0, 9), (2, 0, 9), (0, 2, 9)], 2.0),
        ([(0, 0), (1, 1), (2, 2)], 0.0),
        ([(0, 0), (1, 1)], 0.0),
        ([], 0.0),
        (iter([(0.5, 0.5), (1.5, 0.5), (1.5, 1.5)]), 0.5),
    ],
)
def test_geometry_polygon_signed_area(points: object, expected: float) -> None:
    """Counter-clockwise positive, clockwise negative."""
    assert geometry_polygon_signed_area(points) == pytest.approx(expected)  # type: ignore[arg-type]
