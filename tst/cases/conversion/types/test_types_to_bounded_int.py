# =============================================================================
# Test: types_to_bounded_int
# =============================================================================

"""
Tests for rite.conversion.types.types_to_bounded_int.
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
from rite.conversion.types.types_to_bounded_int import (
    types_to_bounded_int,
)

# =============================================================================
# Test Functions
# =============================================================================


@pytest.mark.parametrize(
    "value, expected",
    [
        (5, 5),
        (0, 1),
        (99, 10),
        ("7", 7),
        (" 7 ", 7),
        ("12.7", 10),
        ("3.9", 3),
        ("-3.9", 1),
        ("1e1", 10),
        (3.9, 3),
        (Decimal("4.5"), 4),
        (Fraction(9, 2), 4),
        ("9" * 30, 10),
        (10**100, 10),
        (None, -1),
        (True, -1),
        (False, -1),
        ("abc", -1),
        ("", -1),
        ("nan", -1),
        ("inf", -1),
        ("1e400", -1),
        (float("inf"), -1),
        ([], -1),
    ],
)
def test_types_to_bounded_int(value: object, expected: int) -> None:
    """Values are read, cut toward zero and clamped to 1..10."""
    assert types_to_bounded_int(value, 1, 10, default=-1) == expected


@pytest.mark.parametrize(
    "value, expected",
    [("2.5", 2), ("3.5", 4), (2.6, 3), ("-2.5", -2), ("4", 4)],
)
def test_types_to_bounded_int_rounding(value: object, expected: int) -> None:
    """rounding=True rounds half to even instead of cutting."""
    assert types_to_bounded_int(value, rounding=True) == expected


def test_types_to_bounded_int_open_bounds() -> None:
    """Missing bounds do not clamp; the default comes back unclamped."""
    assert types_to_bounded_int("-50") == -50
    assert types_to_bounded_int("50", minimum=1) == 50
    assert types_to_bounded_int("50", maximum=10) == 10
    assert types_to_bounded_int("x", 1, 10) is None
    assert types_to_bounded_int("x", 1, 10, default=99) == 99


def test_types_to_bounded_int_bad_bounds() -> None:
    """minimum above maximum is a programming error."""
    with pytest.raises(ValueError):
        types_to_bounded_int(5, 10, 1)
