# =============================================================================
# Test: conversion_to_decimal
# =============================================================================

"""
Tests for rite.numeric.conversion.conversion_to_decimal.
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
from rite.numeric.conversion.conversion_to_decimal import (
    conversion_to_decimal,
)

# =============================================================================
# Test Functions
# =============================================================================


@pytest.mark.parametrize(
    "value,expected",
    [
        ("3.14", "3.14"),
        (3, "3"),
        (3.14, "3.14"),
        ("0", "0"),
        (0, "0"),
    ],
)
def test_conversion_to_decimal(
    value,
    expected: str,
) -> None:
    """Test conversion_to_decimal() with various inputs."""
    result = conversion_to_decimal(value)
    assert str(result) == expected


def test_conversion_to_decimal_invalid() -> None:
    """Test conversion_to_decimal with invalid input (lines 58-59)."""
    result = conversion_to_decimal("not a number")
    assert result is None


def test_conversion_to_decimal_empty() -> None:
    """Test conversion_to_decimal with empty string."""
    result = conversion_to_decimal("")
    assert result is None


@pytest.mark.parametrize(
    "value",
    [
        None,
        True,
        False,
        "NaN",
        "nan",
        "Infinity",
        "-inf",
        "sNaN",
        "none",
        "NULL",
        "  ",
        [],
        object(),
        float("nan"),
        float("inf"),
        Decimal("NaN"),
        Decimal("-Infinity"),
    ],
)
def test_conversion_to_decimal_refuses(value: object) -> None:
    """Missing, boolean and non-finite values give the default."""
    assert conversion_to_decimal(value) is None
    assert conversion_to_decimal(value, Decimal("0")) == Decimal("0")


def test_conversion_to_decimal_non_finite_allowed() -> None:
    """finite=False lets NaN and Infinity through, also with places."""
    result = conversion_to_decimal("NaN", finite=False)
    assert result is not None and result.is_nan()
    assert conversion_to_decimal("-inf", finite=False) == Decimal("-Infinity")
    assert conversion_to_decimal("inf", places=2, finite=False) == Decimal(
        "Infinity"
    )


@pytest.mark.parametrize(
    "value, places, expected",
    [
        ("2.5", 3, "2.500"),
        ("2.0005", 3, "2.000"),
        ("2.0015", 3, "2.002"),
        ("12.6", 0, "13"),
        ("12.6", -2, "13"),
        (Decimal("1.23456"), 2, "1.23"),
        (0.1, 2, "0.10"),
        ("1e30", 3, "1000000000000000000000000000000.000"),
        ("1e-30", 3, "0.000"),
    ],
)
def test_conversion_to_decimal_places(
    value: object, places: int, expected: str
) -> None:
    """places quantizes half to even, with room for large values."""
    assert str(conversion_to_decimal(value, places=places)) == expected


def test_conversion_to_decimal_huge_exponent_with_places() -> None:
    """A value needing an absurd number of digits is refused, not built."""
    assert conversion_to_decimal("1e999999999", places=2) is None
    assert conversion_to_decimal("1e999999999") == Decimal("1e999999999")


def test_conversion_to_decimal_float_uses_repr() -> None:
    """A float is read from its shortest repr."""
    assert conversion_to_decimal(123.45) == Decimal("123.45")
    assert conversion_to_decimal(Decimal("7")) == Decimal("7")
