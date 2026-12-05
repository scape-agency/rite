# =============================================================================
# Test: coordinates_bearing
# =============================================================================

"""
Tests for rite.numeric.coordinates.coordinates_bearing.
"""

# =============================================================================
# Imports
# =============================================================================


# Import | Future
from __future__ import annotations

# Import | Standard Library
import math

# Import | Libraries
import pytest

# Import | Local Modules
from rite.numeric.coordinates.coordinates_bearing import coordinates_bearing

# =============================================================================
# Test Functions
# =============================================================================


@pytest.mark.parametrize(
    ("points", "expected"),
    [
        ((0.0, 0.0, 1.0, 0.0), 0.0),
        ((0.0, 0.0, 0.0, 1.0), 90.0),
        ((0.0, 0.0, -1.0, 0.0), 180.0),
        ((0.0, 0.0, 0.0, -1.0), 270.0),
        ((52.0, 4.0, 52.0, 4.0), 0.0),
        ((51.5074, -0.1278, 40.7128, -74.006), 288.3),
    ],
)
def test_coordinates_bearing(
    points: tuple[float, float, float, float], expected: float
) -> None:
    """Compass bearings in [0, 360)."""
    assert coordinates_bearing(*points) == pytest.approx(expected, abs=0.05)


def test_coordinates_bearing_wraps_to_zero(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    """A tiny negative angle gives 0.0, never 360.0."""
    monkeypatch.setattr(math, "atan2", lambda east, north: -1e-17)
    assert coordinates_bearing(0.0, 0.0, 1.0, 0.0) == 0.0
