# =============================================================================
# Test: rounding_nice_ticks
# =============================================================================

"""
Tests for rite.numeric.rounding.rounding_nice_ticks.
"""

# =============================================================================
# Imports
# =============================================================================


# Import | Future
from __future__ import annotations

# Import | Libraries
import pytest

# Import | Local Modules
from rite.numeric.rounding.rounding_nice_ticks import rounding_nice_ticks

# =============================================================================
# Test Functions
# =============================================================================


@pytest.mark.parametrize(
    ("low", "high", "count", "expected"),
    [
        (0, 87, 5, [0.0, 20.0, 40.0, 60.0, 80.0, 100.0]),
        (0.1, 0.35, 4, [0.1, 0.2, 0.3, 0.4]),
        (-3.7, 12.2, 5, [-5.0, 0.0, 5.0, 10.0, 15.0]),
        (0, 1, 5, [0.0, 0.2, 0.4, 0.6, 0.8, 1.0]),
        (5, 5, 5, [5.0, 5.2, 5.4, 5.6, 5.8, 6.0]),
        (7, 3, 1, [7.0, 8.0]),
        (0, 1e-320, 5, [0.0, 2e-321, 4e-321, 6e-321, 8e-321, 1e-320]),
    ],
)
def test_rounding_nice_ticks(
    low: float, high: float, count: int, expected: list[float]
) -> None:
    """Exact ticks from at most low to at least high."""
    assert rounding_nice_ticks(low, high, count) == expected


def test_rounding_nice_ticks_huge_values() -> None:
    """Near the float limit equal neighbouring ticks are kept once."""
    ticks = rounding_nice_ticks(1.7e308, 1.7e308)
    assert ticks == sorted(set(ticks))
    assert ticks[0] <= 1.7e308 <= ticks[-1]


@pytest.mark.parametrize(
    ("low", "high", "count"),
    [
        (float("nan"), 1, 5),
        (0, float("inf"), 5),
        (-1e308, 1e308, 1),
        (0, 1.7e308, 1),
        (0, 5e-324, 5),
        (1.7976931348623157e308, 0, 5),
        (0, 1, 0),
    ],
)
def test_rounding_nice_ticks_refuses(
    low: float, high: float, count: int
) -> None:
    """Non-finite bounds, ranges no float step fits, and count < 1."""
    with pytest.raises(ValueError):
        rounding_nice_ticks(low, high, count)


@pytest.mark.parametrize("count", [True, 2.0, "5"])
def test_rounding_nice_ticks_refuses_count_type(count: object) -> None:
    """count must be an int."""
    with pytest.raises(TypeError, match="count"):
        rounding_nice_ticks(0, 1, count)  # type: ignore[arg-type]
