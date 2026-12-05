# =============================================================================
# Test: geometry_point_in_polygon
# =============================================================================

"""
Tests for rite.numeric.geometry.geometry_point_in_polygon.
"""

# =============================================================================
# Imports
# =============================================================================


# Import | Future
from __future__ import annotations

# Import | Libraries
import pytest

# Import | Local Modules
from rite.numeric.geometry.geometry_point_in_polygon import (
    geometry_point_in_polygon,
)

# =============================================================================
# Test Functions
# =============================================================================


SQUARE = [(0, 0), (4, 0), (4, 4), (0, 4)]
# A "U" shape: the notch between x=1 and x=3 above y=1 is outside.
U_SHAPE = [(0, 0), (4, 0), (4, 4), (3, 4), (3, 1), (1, 1), (1, 4), (0, 4)]


@pytest.mark.parametrize(
    ("point", "ring", "expected"),
    [
        ((2, 2), SQUARE, True),
        ((5, 2), SQUARE, False),
        ((-1, 2), SQUARE, False),
        ((2, 5), SQUARE, False),
        ((2, 2, 7), SQUARE, True),
        ((2, 2), list(reversed(SQUARE)), True),
        ((2, 2), SQUARE + [SQUARE[0]], True),
        ((2, 3), U_SHAPE, False),
        ((0.5, 3), U_SHAPE, True),
        ((2, 0.5), U_SHAPE, True),
        ((1, 1), [(0, 0), (2, 2)], False),
        ((0, 0), [], False),
    ],
)
def test_geometry_point_in_polygon(
    point: tuple[float, ...], ring: list[tuple[float, float]], expected: bool
) -> None:
    """Even-odd ray casting, either orientation, open or closed."""
    assert geometry_point_in_polygon(point, ring) is expected
