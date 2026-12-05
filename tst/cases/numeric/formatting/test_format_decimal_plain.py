# =============================================================================
# Test: format_decimal_plain
# =============================================================================

"""
Tests for rite.numeric.formatting.format_decimal_plain.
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
from rite.numeric.formatting.format_decimal_plain import format_decimal_plain

# =============================================================================
# Test Functions
# =============================================================================


@pytest.mark.parametrize(
    ("value", "expected"),
    [
        (3, "3"),
        (3.0, "3"),
        (2.5, "2.5"),
        (0.1, "0.1"),
        (-0.0, "0"),
        (Decimal("-0.00"), "0"),
        (Decimal("2.50"), "2.5"),
        (Decimal("1E+3"), "1000"),
        (Decimal("1.23E-7"), "0.000000123"),
        (10**40, "1" + "0" * 40),
        (Decimal(10**40), "1" + "0" * 40),
        (1e22, "10000000000000000000000"),
        (" 12.500 ", "12.5"),
        ("1e3", "1000"),
        (-12.75, "-12.75"),
    ],
)
def test_format_decimal_plain(value: object, expected: str) -> None:
    """Plain notation, exact for big integers, trailing zeros gone."""
    assert format_decimal_plain(value) == expected


@pytest.mark.parametrize(
    "value",
    [
        None,
        True,
        "junk",
        "",
        [1],
        float("nan"),
        float("inf"),
        Decimal("Infinity"),
        Decimal("NaN"),
        "-inf",
        "1e999999999",
        Decimal("1e-4301"),
    ],
)
def test_format_decimal_plain_unknown(value: object) -> None:
    """Non-finite and non-numbers raise, or give unknown."""
    with pytest.raises(ValueError, match="not a finite number"):
        format_decimal_plain(value)
    assert format_decimal_plain(value, unknown="n/a") == "n/a"
