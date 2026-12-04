# =============================================================================
# Test: types_to_float
# =============================================================================

"""
Tests for rite.conversion.types.types_to_float.
"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Standard Library
from decimal import Decimal
from fractions import Fraction
import math

# Import | Libraries
import pytest

# Import | Local Modules
from rite.conversion.types.types_to_float import (
    types_to_float,
)

# =============================================================================
# Test Functions
# =============================================================================


@pytest.mark.parametrize(
    "value, default, expected",
    [
        (None, None, None),
        (None, 0.0, 0.0),
        (0, None, 0.0),
        (42, None, 42.0),
        (-7, None, -7.0),
        (3.14, None, 3.14),
        (True, None, 1.0),
        (False, None, 0.0),
        ("3.14", None, 3.14),
        ("  3.14  ", None, 3.14),
        ("1.5e3", None, 1500.0),
        ("  -2.5  ", None, -2.5),
        ("invalid", None, None),
        ("invalid", 1.5, 1.5),
        ([], None, None),  # List -> default (line 71->78)
        ({}, 0.0, 0.0),  # Dict -> default
    ],
)
def test_types_to_float(
    value: object,
    default: float | None,
    expected: float | None,
) -> None:
    """Test types_to_float() for numeric and string inputs."""
    assert types_to_float(value, default) == expected


def test_types_to_float_pattern_match() -> None:
    """Test types_to_float with pattern match fallback (line 88)."""
    # String that fails direct conversion but matches pattern
    result = types_to_float("  3.14abc", None)
    assert result is None  # Pattern won't match with trailing chars

    # Valid float with whitespace uses pattern
    result = types_to_float("  42.5  ", None)
    assert result == 42.5


@pytest.mark.parametrize(
    "value, expected",
    [
        (Decimal("2.5"), 2.5),
        (Fraction(1, 4), 0.25),
        (10**400, math.inf),
        (-(10**400), -math.inf),
        ("1e400", math.inf),
        ("inf", math.inf),
        (Decimal("1e400"), math.inf),
    ],
)
def test_types_to_float_numbers(value: object, expected: float) -> None:
    """Decimal and Fraction convert; overflow becomes an infinity."""
    assert types_to_float(value) == expected


def test_types_to_float_nan_passes_without_finite() -> None:
    """NaN is a float unless finite=True."""
    result = types_to_float("nan")
    assert result is not None and math.isnan(result)
    assert types_to_float(Decimal("sNaN"), -1.0) == -1.0


@pytest.mark.parametrize(
    "value",
    ["nan", "inf", "-inf", "1e400", float("nan"), 10**400, Decimal("NaN")],
)
def test_types_to_float_finite_only(value: object) -> None:
    """finite=True turns NaN and infinities into the default."""
    assert types_to_float(value, 0.0, finite=True) == 0.0


def test_types_to_float_finite_keeps_finite() -> None:
    """finite=True keeps a finite number."""
    assert types_to_float(" 2.5 ", finite=True) == 2.5
