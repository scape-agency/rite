# =============================================================================
# Test: math_clamp
# =============================================================================

"""
Tests for rite.numeric.math.math_clamp.
"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Libraries
import pytest

# Import | Local Modules
from rite.numeric.math.math_clamp import (
    math_clamp,
)

# =============================================================================
# Test Functions
# =============================================================================


@pytest.mark.parametrize(
    "value,minimum,maximum,expected",
    [
        (5, 0, 10, 5),  # Value in range
        (-5, 0, 10, 0),  # Value below minimum
        (15, 0, 10, 10),  # Value above maximum
        (0, 0, 10, 0),  # Value equals minimum
        (10, 0, 10, 10),  # Value equals maximum
        (5.5, 0, 10, 5.5),  # Float in range
    ],
)
def test_math_clamp(
    value: float, minimum: float, maximum: float, expected: float
) -> None:
    """Test math_clamp() with various values."""
    assert math_clamp(value, minimum, maximum) == expected


def test_math_clamp_none_passes_through() -> None:
    """None comes back as None."""
    assert math_clamp(None, 0, 10) is None


def test_math_clamp_nan_passes_through() -> None:
    """NaN is not turned into a bound."""
    result = math_clamp(float("nan"), 0, 10)
    assert result != result


def test_math_clamp_infinities() -> None:
    """Infinities clamp to the bounds."""
    assert math_clamp(float("inf"), 0, 10) == 10
    assert math_clamp(float("-inf"), 0, 10) == 0


def test_math_clamp_equal_bounds() -> None:
    """Equal bounds pin the value."""
    assert math_clamp(7, 3, 3) == 3


@pytest.mark.parametrize(
    "minimum, maximum", [(10, 0), (float("nan"), 1), (0, float("nan"))]
)
def test_math_clamp_bad_bounds(minimum: float, maximum: float) -> None:
    """Reversed or NaN bounds raise."""
    with pytest.raises(ValueError):
        math_clamp(5, minimum, maximum)
