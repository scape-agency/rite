# =============================================================================
# Test: coordinates_from_degree_minute_second
# =============================================================================

"""
Tests for rite.numeric.coordinates.coordinates_from_degree_minute_second.
"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Libraries
import pytest

# Import | Local Modules
from rite.numeric.coordinates.coordinates_from_degree_minute_second import (
    coordinates_from_degree_minute_second,
)
from rite.numeric.coordinates.coordinates_to_degree_minute_second import (
    coordinates_to_degree_minute_second,
)

# =============================================================================
# Test Functions
# =============================================================================


def test_coordinates_from_degree_minute_second_basic() -> None:
    """Test basic DMS to float conversion."""
    assert coordinates_from_degree_minute_second(12, 30, 0) == 12.5
    assert (
        coordinates_from_degree_minute_second(0, 0, 30) == 0.008333333333333333
    )


def test_coordinates_from_degree_minute_second_negative() -> None:
    """Test negative degrees are handled with sign on result."""
    result = coordinates_from_degree_minute_second(-12, 30, 30)
    assert result == -12.508333333333333


@pytest.mark.parametrize(
    "parts, expected",
    [
        ((0, -30, 0), -0.5),
        ((0, 0, -36), -0.01),
        ((-0.0, 30, 0), -0.5),
        ((52,), 52.0),
    ],
)
def test_coordinates_from_degree_minute_second_signed_parts(
    parts: tuple[float, ...], expected: float
) -> None:
    """The sign may sit on any part."""
    assert coordinates_from_degree_minute_second(*parts) == pytest.approx(
        expected
    )


@pytest.mark.parametrize(
    "direction, expected",
    [("S", -0.5), ("w", -0.5), (" N ", 0.5), ("e", 0.5)],
)
def test_coordinates_from_degree_minute_second_direction(
    direction: str, expected: float
) -> None:
    """S and W make the value negative; N and E keep it."""
    assert coordinates_from_degree_minute_second(0, 30, 0, direction) == (
        expected
    )


def test_coordinates_from_degree_minute_second_direction_and_sign() -> None:
    """A negative part stays negative with N, and S never doubles back."""
    assert coordinates_from_degree_minute_second(-52, 0, 0, "N") == -52.0
    assert coordinates_from_degree_minute_second(-52, 0, 0, "S") == -52.0


@pytest.mark.parametrize("direction", ["X", "", "north"])
def test_coordinates_from_degree_minute_second_bad_direction(
    direction: str,
) -> None:
    """An unknown direction letter raises."""
    with pytest.raises(ValueError):
        coordinates_from_degree_minute_second(1, 0, 0, direction)


def test_coordinates_round_trip() -> None:
    """Splitting and joining gives the value back, small negatives too."""
    for value in (-0.5, -0.001, -12.75, 0.0, 179.999, -89.5):
        parts = coordinates_to_degree_minute_second(value)
        assert coordinates_from_degree_minute_second(*parts) == pytest.approx(
            value
        )
