# =============================================================================
# Test: coordinates_to_degree_minute_second
# =============================================================================

"""
Tests for rite.numeric.coordinates.coordinates_to_degree_minute_second.
"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Libraries
import pytest

# Import | Local Modules
from rite.numeric.coordinates.coordinates_to_degree_minute_second import (
    coordinates_to_degree_minute_second,
)

# =============================================================================
# Test Functions
# =============================================================================


def test_coordinates_to_degree_minute_second_positive() -> None:
    """Test positive values conversion to DMS format."""
    assert coordinates_to_degree_minute_second(12.5) == (12, 30, 0.0)
    assert coordinates_to_degree_minute_second(0.0) == (0, 0, 0.0)


def test_coordinates_to_degree_minute_second_negative() -> None:
    """Test negative values keep sign when absolute is False."""
    result = coordinates_to_degree_minute_second(-12.508333)
    assert result[0] == -12
    assert result[1] == 30
    assert result[2] == pytest.approx(29.9988, abs=0.001)


def test_coordinates_to_degree_minute_second_absolute() -> None:
    """Test negative values are made absolute when requested."""
    assert coordinates_to_degree_minute_second(-12.5, absolute=True) == (
        12,
        30,
        0.0,
    )


@pytest.mark.parametrize(
    "value, expected",
    [
        (-0.5, (0, -30, 0.0)),
        (-0.25, (0, -15, 0.0)),
        (-1.5, (-1, 30, 0.0)),
    ],
)
def test_coordinates_to_degree_minute_second_small_negative(
    value: float, expected: tuple[int, int, float]
) -> None:
    """Values between -1 and 0 keep their sign on the first non-zero part."""
    assert coordinates_to_degree_minute_second(value) == expected


def test_coordinates_to_degree_minute_second_sign_on_seconds() -> None:
    """With zero degrees and minutes the seconds carry the sign."""
    degrees, minutes, seconds = coordinates_to_degree_minute_second(-0.001)
    assert (degrees, minutes) == (0, 0)
    assert seconds == pytest.approx(-3.6)


def test_coordinates_to_degree_minute_second_small_negative_absolute() -> None:
    """absolute=True drops the sign also for small values."""
    assert coordinates_to_degree_minute_second(-0.5, absolute=True) == (
        0,
        30,
        0.0,
    )


@pytest.mark.parametrize("value", [float("nan"), float("inf"), float("-inf")])
def test_coordinates_to_degree_minute_second_non_finite(value: float) -> None:
    """NaN and infinities raise."""
    with pytest.raises(ValueError):
        coordinates_to_degree_minute_second(value)
