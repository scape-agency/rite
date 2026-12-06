# =============================================================================
# Test: coordinates_utm_zone
# =============================================================================

"""
Tests for rite.numeric.coordinates.coordinates_utm_zone.
"""

# =============================================================================
# Imports
# =============================================================================


# Import | Future
from __future__ import annotations

# Import | Libraries
import pytest

# Import | Local Modules
from rite.numeric.coordinates.coordinates_utm_zone import coordinates_utm_zone

# =============================================================================
# Test Functions
# =============================================================================


@pytest.mark.parametrize(
    ("lat", "lon", "zone"),
    [
        (52.37, 4.89, 31),
        (0.0, -180.0, 1),
        (0.0, 180.0, 1),
        (0.0, 179.99, 60),
        (0.0, 539.0, 60),
        (-80.0, 0.0, 31),
        (40.7, -74.0, 18),
        (60.0, 5.0, 32),
        (56.0, 3.0, 32),
        (64.0, 5.0, 31),
        (60.0, 2.9, 31),
        (78.0, 5.0, 31),
        (78.0, 15.0, 33),
        (78.0, 25.0, 35),
        (78.0, 40.0, 37),
        (84.0, 42.0, 38),
        (72.0, -1.0, 30),
    ],
)
def test_coordinates_utm_zone(lat: float, lon: float, zone: int) -> None:
    """Six-degree zones with the Norway and Svalbard exceptions."""
    assert coordinates_utm_zone(lat=lat, lon=lon) == zone


@pytest.mark.parametrize(
    ("lat", "lon", "match"),
    [
        (84.01, 0.0, "UTM range"),
        (-80.01, 0.0, "UTM range"),
        (float("nan"), 0.0, "latitude"),
        (0.0, float("nan"), "angle"),
    ],
)
def test_coordinates_utm_zone_refuses(
    lat: float, lon: float, match: str
) -> None:
    """Polar and non-finite positions raise ValueError."""
    with pytest.raises(ValueError, match=match):
        coordinates_utm_zone(lat=lat, lon=lon)


def test_coordinates_utm_zone_is_keyword_only() -> None:
    """Positional arguments are refused (copies disagree on the order)."""
    with pytest.raises(TypeError):
        coordinates_utm_zone(52.0, 4.0)  # type: ignore[misc]
