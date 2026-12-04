# =============================================================================
# Test: types_to_bool
# =============================================================================

"""
Tests for rite.conversion.types.types_to_bool.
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
from rite.conversion.types.types_to_bool import (
    FALSY,
    TRUTHY,
    types_to_bool,
)

# =============================================================================
# Test Functions
# =============================================================================


@pytest.mark.parametrize(
    "value, default, expected",
    [
        (None, None, None),
        (None, False, False),
        (True, None, True),
        (False, None, False),
        (1, None, True),
        (0, None, False),
        (2.5, None, True),
        (0.0, None, False),
        ("yes", None, True),
        ("YES", None, True),
        (" no ", None, False),
        ("Off", None, False),
        ("true", None, True),
        ("false", None, False),
        ("invalid", None, None),
        ("invalid", True, True),
        ("", False, False),  # Empty string -> default
        ("random", False, False),  # Unrecognized -> default
        (-1, None, True),  # Negative number is truthy
        ([], None, None),  # List -> not str, falls to default (branch 83->92)
        ({}, False, False),  # Dict -> not str, falls to default
    ],
)
def test_types_to_bool(
    value: object, default: bool | None, expected: bool | None
) -> None:
    """Test types_to_bool() for common truthy/falsy and default cases."""
    assert types_to_bool(value, default) is expected


@pytest.mark.parametrize(
    "value, expected",
    [
        ("ja", True),
        ("Oui", True),
        ("si", True),
        ("on", True),
        ("nee", False),
        ("NEIN", False),
        ("non", False),
        ("off", False),
        (0.5, True),
        (-0.0, False),
        (float("inf"), True),
        (float("-inf"), True),
        (Decimal("0"), False),
        (Decimal("0.1"), True),
        (Fraction(1, 3), True),
        (b"yes", None),
        ("já", None),
    ],
)
def test_types_to_bool_words_and_numbers(
    value: object, expected: bool | None
) -> None:
    """Test the merged word list and number handling."""
    assert types_to_bool(value) is expected


@pytest.mark.parametrize(
    "value", [float("nan"), Decimal("NaN"), Decimal("sNaN")]
)
def test_types_to_bool_nan_gives_default(value: object) -> None:
    """NaN is neither true nor false: the default comes back."""
    assert types_to_bool(value) is None
    assert types_to_bool(value, False) is False


def test_types_to_bool_word_sets_are_frozen() -> None:
    """TRUTHY and FALSY are immutable and disjoint."""
    assert isinstance(TRUTHY, frozenset)
    assert isinstance(FALSY, frozenset)
    assert not TRUTHY & FALSY


@pytest.mark.parametrize(
    "value, expected",
    [
        ("1", True),
        ("Ja", True),
        ("J", True),
        ("yes", True),
        ("Y", True),
        ("true", True),
        ("Waar", True),
        ("on", True),
        ("0", False),
        ("nee", False),
        ("N", False),
        ("no", False),
        ("false", False),
        ("ONWAAR", False),
        ("off", False),
        ("", False),
        ("  ", False),
        ("misschien", None),
        ("x", None),
    ],
)
def test_types_to_bool_dutch_spreadsheet_words(
    value: str, expected: bool | None
) -> None:
    """The yes/no words of Dutch spreadsheets ("x" needs true_words)."""
    assert types_to_bool(value) is expected


def test_types_to_bool_custom_words() -> None:
    """true_words and false_words replace the default sets."""
    assert types_to_bool("x", true_words=TRUTHY | {"x"}) is True
    assert types_to_bool(" X ", true_words=TRUTHY | {"x"}) is True
    assert types_to_bool("yes", true_words={"x"}) is None
    assert types_to_bool("-", false_words={"-"}) is False
    assert types_to_bool("no", false_words={"-"}) is None
    assert types_to_bool(1, true_words=set(), false_words=set()) is True
