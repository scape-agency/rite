# =============================================================================
# Test: coordinates_wrap_degrees
# =============================================================================

"""
Tests for rite.numeric.coordinates.coordinates_wrap_degrees.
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
from rite.numeric.coordinates.coordinates_wrap_degrees import (
    coordinates_wrap_degrees,
)

# =============================================================================
# Test Functions
# =============================================================================


@pytest.mark.parametrize(
    ("value", "expected"),
    [
        (0, 0.0),
        (359.5, 359.5),
        (360, 0.0),
        (-90, 270.0),
        (725, 5.0),
        (-0.0, 0.0),
        (-1e-20, 0.0),
        (-720, 0.0),
    ],
)
def test_coordinates_wrap_degrees(value: float, expected: float) -> None:
    """Folded into [0, 360), never 360.0 or -0.0."""
    result = coordinates_wrap_degrees(value)
    assert result == expected
    assert 0.0 <= result < 360.0
    assert math.copysign(1.0, result) == 1.0


@pytest.mark.parametrize(
    ("value", "expected"),
    [
        (0, 0.0),
        (179.5, 179.5),
        (180, -180.0),
        (-180, -180.0),
        (190, -170.0),
        (540, -180.0),
        (-190, 170.0),
        (-360, 0.0),
    ],
)
def test_coordinates_wrap_degrees_signed(
    value: float, expected: float
) -> None:
    """Folded into [-180, 180)."""
    result = coordinates_wrap_degrees(value, signed=True)
    assert result == expected
    assert -180.0 <= result < 180.0
    assert math.copysign(1.0, result) == math.copysign(1.0, expected)


@pytest.mark.parametrize("value", [float("nan"), float("-inf")])
def test_coordinates_wrap_degrees_refuses(value: float) -> None:
    """NaN and infinities raise ValueError."""
    with pytest.raises(ValueError, match="angle"):
        coordinates_wrap_degrees(value)


@pytest.mark.parametrize("value", [True, "90", None])
def test_coordinates_wrap_degrees_refuses_types(value: object) -> None:
    """Booleans, strings and None raise TypeError."""
    with pytest.raises(TypeError, match="must be a number"):
        coordinates_wrap_degrees(value)
