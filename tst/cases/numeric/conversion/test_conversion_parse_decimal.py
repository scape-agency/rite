# =============================================================================
# Test: conversion_parse_decimal
# =============================================================================

"""
Tests for rite.numeric.conversion.conversion_parse_decimal and
conversion_looks_like_number.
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
from rite.numeric.conversion.conversion_looks_like_number import (
    conversion_looks_like_number,
)
from rite.numeric.conversion.conversion_parse_decimal import (
    conversion_parse_decimal,
)

# =============================================================================
# Test Functions
# =============================================================================


@pytest.mark.parametrize(
    "value, expected",
    [
        ("1.234,56", "1234.56"),
        ("1,234.56", "1234.56"),
        ("-12,5", "-12.5"),
        ("€ -12,50", "-12.50"),
        ("€-12,50", "-12.50"),
        ("-€12", "-12"),
        ("EUR 3", "3"),
        ("eur3", "3"),
        ("€ 3", "3"),
        ("12,50 €", "12.50"),
        ("(5,00)", "-5.00"),
        ("(10.00)", "-10.00"),
        ("(€ 5,00)", "-5.00"),
        ("1 234,50", "1234.50"),
        ("1\u00a0234,50", "1234.50"),
        ("1\u202f234,50", "1234.50"),
        ("1'234.50", "1234.50"),
        ("1,234,567", "1234567"),
        ("1.234.567", "1234567"),
        ("1.234.567,89", "1234567.89"),
        ("1,5", "1.5"),
        ("1,234", "1.234"),
        ("1.234", "1.234"),
        ("+7", "7"),
        ("  42  ", "42"),
        (".5", "0.5"),
        (Decimal("2.50"), "2.50"),
        (3, "3"),
        (0.1, "0.1"),
    ],
)
def test_parse(value: object, expected: str) -> None:
    """Either notation, currency, parentheses and groupings."""
    result = conversion_parse_decimal(value)
    assert result == Decimal(expected)
    assert str(result) == expected


@pytest.mark.parametrize(
    "value",
    [
        "",
        "   ",
        "12abc",
        "abc",
        "1e3",
        "NaN",
        "Infinity",
        "-",
        ".",
        ",",
        "1.234,567,89",
        "1,2,3.4.5",
        "$5",
        True,
        False,
        None,
        Decimal("NaN"),
        Decimal("Infinity"),
        float("nan"),
        float("inf"),
        [1],
    ],
)
def test_refused(value: object) -> None:
    """Text that is no amount, booleans and non-finite numbers."""
    with pytest.raises(ValueError):
        conversion_parse_decimal(value)


@pytest.mark.parametrize(
    "value, separator, expected",
    [
        ("1.234,56", ",", "1234.56"),
        ("12,5", ",", "12.5"),
        ("12.50", ",", "1250"),
        ("1,234.56", ".", "1234.56"),
        ("1,234", ".", "1234"),
        ("1.234", ".", "1.234"),
        ("1 234,5", ",", "1234.5"),
    ],
)
def test_known_separator(value: str, separator: str, expected: str) -> None:
    """A known decimal separator makes the other one a grouping."""
    assert conversion_parse_decimal(
        value, decimal_separator=separator
    ) == Decimal(expected)


def test_known_separator_refuses_two_decimal_marks() -> None:
    """Two decimal separators are no amount."""
    with pytest.raises(ValueError):
        conversion_parse_decimal("1,2,3", decimal_separator=",")


def test_bad_separator() -> None:
    """Only ',', '.' and None are separators."""
    with pytest.raises(ValueError, match="decimal_separator"):
        conversion_parse_decimal("1", decimal_separator=";")


def test_currencies() -> None:
    """Other currency marks can be given; none at all is allowed too."""
    assert conversion_parse_decimal("$5", currencies=("$",)) == 5
    assert conversion_parse_decimal("usd 5", currencies=("USD",)) == 5
    with pytest.raises(ValueError):
        conversion_parse_decimal("€5", currencies=())


@pytest.mark.parametrize(
    "text, expected",
    [
        ("12", True),
        ("+12,50", True),
        ("-1.234,50", True),
        ("-€ 3", True),
        ("+EUR 3", True),
        ("(€ 5,00)", True),
        ("1'234", True),
        ("  -5  ", True),
        ("+A1", False),
        ("=1+2", False),
        ("+SUM(A1)", False),
        ("+", False),
        ("-(  )", False),
        ("€", False),
        ("", False),
        ("12 €", False),
    ],
)
def test_looks_like_number(text: str, expected: bool) -> None:
    """Plain amounts versus formulas and other text."""
    assert conversion_looks_like_number(text) is expected


def test_looks_like_number_currencies() -> None:
    """The currency marks can be given."""
    assert conversion_looks_like_number("+$5", currencies=("$",))
    assert not conversion_looks_like_number("+€5", currencies=())


def test_looks_like_number_is_linear() -> None:
    """Long runs of spaces do not backtrack."""
    assert not conversion_looks_like_number("+" + " " * 50_000 + "1x")
