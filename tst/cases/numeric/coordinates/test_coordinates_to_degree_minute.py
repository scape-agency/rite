# =============================================================================
# Test: coordinates_to_degree_minute
# =============================================================================

"""
Tests for rite.numeric.coordinates.coordinates_to_degree_minute.
"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Libraries
import pytest

# Import | Local Modules
from rite.numeric.coordinates.coordinates_to_degree_minute import (
    coordinates_to_degree_minute,
)

# =============================================================================
# Test Functions
# =============================================================================


def test_coordinates_to_degree_minute_positive() -> None:
    """Test positive values conversion to degree-minute format."""
    assert coordinates_to_degree_minute(12.5) == (12, 30.0)
    assert coordinates_to_degree_minute(0.0) == (0, 0.0)


def test_coordinates_to_degree_minute_negative() -> None:
    """Test negative values keep sign when absolute is False."""
    assert coordinates_to_degree_minute(-12.5) == (-12, 30.0)


def test_coordinates_to_degree_minute_absolute() -> None:
    """Test negative values are made absolute when requested."""
    assert coordinates_to_degree_minute(-12.5, absolute=True) == (12, 30.0)


def test_coordinates_to_degree_minute_small_negative() -> None:
    """Values between -1 and 0 keep their sign on the minutes."""
    assert coordinates_to_degree_minute(-0.5) == (0, -30.0)
    assert coordinates_to_degree_minute(-0.5, absolute=True) == (0, 30.0)


@pytest.mark.parametrize("value", [float("nan"), float("inf")])
def test_coordinates_to_degree_minute_non_finite(value: float) -> None:
    """NaN and infinities raise."""
    with pytest.raises(ValueError):
        coordinates_to_degree_minute(value)
