# =============================================================================
# Test: types_to_bounded_float
# =============================================================================

"""
Tests for rite.conversion.types.types_to_bounded_float.
"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Standard Library
from decimal import Decimal

# Import | Libraries
import pytest

# Import | Local Modules
from rite.conversion.types.types_to_bounded_float import (
    types_to_bounded_float,
)

# =============================================================================
# Test Functions
# =============================================================================


@pytest.mark.parametrize(
    "value, expected",
    [
        (0.25, 0.25),
        ("0.5", 0.5),
        (Decimal("0.75"), 0.75),
        (2, 1.0),
        (-2, 0.0),
        ("1e400", 0.8),
        ("nan", 0.8),
        (float("nan"), 0.8),
        (float("-inf"), 0.8),
        (None, 0.8),
        (True, 0.8),
        ("high", 0.8),
        ({}, 0.8),
    ],
)
def test_types_to_bounded_float(value: object, expected: float) -> None:
    """Values are read and clamped to 0..1; bad ones give the default."""
    result = types_to_bounded_float(value, 0.0, 1.0, default=0.8)
    assert result == expected
    assert isinstance(result, float)


def test_types_to_bounded_float_int_bounds_give_float() -> None:
    """Integer bounds still give a float."""
    assert types_to_bounded_float(150, 0, 100) == 100.0
    assert isinstance(types_to_bounded_float(150, 0, 100), float)
    assert types_to_bounded_float(-5, 0) == 0.0
    assert types_to_bounded_float(5.5) == 5.5
    assert types_to_bounded_float("x") is None


@pytest.mark.parametrize(
    "minimum, maximum", [(1.0, 0.0), (float("nan"), 1.0), (0.0, float("nan"))]
)
def test_types_to_bounded_float_bad_bounds(
    minimum: float, maximum: float
) -> None:
    """Reversed or NaN bounds raise."""
    with pytest.raises(ValueError):
        types_to_bounded_float(0.5, minimum, maximum)
