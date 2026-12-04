# =============================================================================
# Test: format_decimal
# =============================================================================

"""
Tests for rite.numeric.formatting.format_decimal.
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
from rite.numeric.formatting.format_decimal import format_decimal
from rite.numeric.formatting.number_locale import NumberLocale

# =============================================================================
# Test Functions
# =============================================================================


@pytest.mark.parametrize(
    "value, places, locale, expected",
    [
        (1234.5, 2, "en", "1,234.50"),
        (1234.5, 2, "nl", "1.234,50"),
        (1234567.891, 1, "de-AT", "1 234 567,9"),
        (1234567, 0, "de-CH", "1’234’567"),
        (1450, 0, "es", "1450"),
        (14500, 0, "es", "14.500"),
        (999, 0, "en", "999"),
        (0.125, 2, "en", "0.13"),
        (-0.125, 2, "en", "-0.13"),
        (2.675, 2, "en", "2.68"),
        (-0.001, 2, "en", "0.00"),
        (0, 0, "en", "0"),
        ("1234.5", 1, "en", "1,234.5"),
        (" 7 ", 0, "en", "7"),
        (Decimal("1e3"), 0, "en", "1,000"),
        (10**30, 0, "en", "1" + ",000" * 10),
    ],
)
def test_format_decimal(
    value: object, places: int, locale: str, expected: str
) -> None:
    """Half-up rounding, grouping and locale separators."""
    assert format_decimal(value, places, locale) == expected


def test_format_decimal_shift_and_trim() -> None:
    """shift scales by powers of ten; trim drops trailing zeros."""
    assert format_decimal(0.215, 0, shift=2) == "22"
    assert format_decimal(2.5, 3, trim=True) == "2.5"
    assert format_decimal(2.0, 3, trim=True) == "2"
    assert format_decimal(2.0, 3, "nl", trim=True) == "2"


def test_format_decimal_locale_object() -> None:
    """A NumberLocale is used as it is."""
    loc = NumberLocale(decimal="|", group="_")
    assert format_decimal(12345.6, 1, loc) == "12_345|6"


@pytest.mark.parametrize(
    "value",
    [
        None,
        "",
        "  ",
        True,
        "abc",
        float("nan"),
        float("inf"),
        "Infinity",
        [],
        "1e99999",
    ],
)
def test_format_decimal_unknown(value: object) -> None:
    """Values that are not finite numbers give the unknown text."""
    assert format_decimal(value, 2, unknown="–") == "–"


@pytest.mark.parametrize(
    "value, error",
    [
        (None, TypeError),
        (True, TypeError),
        ([], TypeError),
        ("abc", ValueError),
        (float("nan"), ValueError),
        ("1e99999", ValueError),
    ],
)
def test_format_decimal_raises(value: object, error: type) -> None:
    """Without unknown, bad values raise."""
    with pytest.raises(error):
        format_decimal(value, 2)


def test_format_decimal_negative_places() -> None:
    """Negative places are a programming error."""
    with pytest.raises(ValueError):
        format_decimal(1, -1)
