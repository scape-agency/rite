# =============================================================================
# Test: types_to_percentage
# =============================================================================

"""
Tests for rite.conversion.types.types_to_percentage.
"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Standard Library
from decimal import Decimal
import math

# Import | Libraries
import pytest

# Import | Local Modules
from rite.conversion.types.types_to_percentage import (
    types_to_percentage,
)

# =============================================================================
# Test Functions
# =============================================================================


@pytest.mark.parametrize(
    "value, clamp, default, expected",
    [
        (None, True, None, None),
        (None, True, 0.0, 0.0),
        (35, True, None, 35.0),
        ("35", True, None, 35.0),
        ("35%", True, None, 35.0),
        (0.35, True, None, 35.0),
        (1.0, True, None, 100.0),
        (0.5, True, None, 50.0),
        (150, True, None, 100.0),
        (-10, True, None, 0.0),
        (150, False, None, 150.0),
        ("0.5", True, None, 50.0),
        ("invalid", True, None, None),
        ("invalid", True, 0.0, 0.0),
        ([1, 2, 3], True, None, None),  # Non-numeric type returns default
        (
            {"key": "value"},
            True,
            50.0,
            50.0,
        ),  # Non-numeric type returns default
    ],
)
def test_types_to_percentage(
    value: object,
    clamp: bool,
    default: float | None,
    expected: float | None,
) -> None:
    """Test types_to_percentage() normalization and clamping behaviour."""
    assert types_to_percentage(value, default=default, clamp=clamp) == expected


@pytest.mark.parametrize(
    "value, expected",
    [
        ("1%", 1.0),
        ("0.5%", 0.5),
        ("0.5 %", 0.5),
        ("1", 100.0),
        ("1e1%", 10.0),
        (" 35 % ", 35.0),
        (Decimal("0.2"), 20.0),
        (True, None),
        (False, None),
        (float("nan"), None),
        ("nan", None),
        ("%", None),
        ("35%%", None),
        (math.inf, 100.0),
        (-math.inf, 0.0),
    ],
)
def test_types_to_percentage_rules(
    value: object, expected: float | None
) -> None:
    """An explicit % is taken as is; booleans and NaN give the default."""
    assert types_to_percentage(value) == expected


def test_types_to_percentage_unclamped_keeps_value() -> None:
    """clamp=False returns the scaled value unchanged."""
    assert types_to_percentage("250%", clamp=False) == 250.0
    assert types_to_percentage(-0.5, clamp=False) == -0.5
