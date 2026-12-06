# =============================================================================
# Test: coordinates_validate
# =============================================================================

"""
Tests for rite.numeric.coordinates.coordinates_validate.
"""

# =============================================================================
# Imports
# =============================================================================


# Import | Future
from __future__ import annotations

# Import | Standard Library
from decimal import Decimal
from fractions import Fraction

# Import | Libraries
import pytest

# Import | Local Modules
from rite.numeric.coordinates.coordinates_validate import coordinates_validate

# =============================================================================
# Test Functions
# =============================================================================


@pytest.mark.parametrize(
    ("lat", "lon", "expected"),
    [
        (52.37, 4.89, (52.37, 4.89)),
        (90, -180, (90.0, -180.0)),
        (-90, 180, (-90.0, 180.0)),
        (Decimal("1.5"), Fraction(1, 4), (1.5, 0.25)),
    ],
)
def test_coordinates_validate(
    lat: object, lon: object, expected: tuple[float, float]
) -> None:
    """Numbers in range come back as floats."""
    result = coordinates_validate(lat, lon)
    assert result == expected
    assert all(type(value) is float for value in result)


@pytest.mark.parametrize(
    ("lat", "lon", "match"),
    [
        (90.0001, 0, "latitude must lie"),
        (0, -180.5, "longitude must lie"),
        (float("nan"), 0, "latitude: expected a finite number"),
        (0, float("inf"), "longitude: expected a finite number"),
        (Decimal("NaN"), 0, "latitude"),
        (10**400, 0, "latitude: number too large"),
    ],
)
def test_coordinates_validate_refuses(
    lat: object, lon: object, match: str
) -> None:
    """Out of range and non-finite values raise ValueError."""
    with pytest.raises(ValueError, match=match):
        coordinates_validate(lat, lon)


@pytest.mark.parametrize(("lat", "lon"), [(True, 0), (0, "4.5"), (None, 0)])
def test_coordinates_validate_refuses_types(lat: object, lon: object) -> None:
    """Booleans, strings and None raise TypeError."""
    with pytest.raises(TypeError, match="must be a number"):
        coordinates_validate(lat, lon)
