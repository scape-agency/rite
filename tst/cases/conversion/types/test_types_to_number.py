# =============================================================================
# Test: types_to_number
# =============================================================================

"""
Tests for rite.conversion.types.types_to_number.
"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Standard Library
import math
import time

# Import | Libraries
import pytest

# Import | Local Modules
from rite.conversion.types.types_to_number import (
    types_to_number,
)

# =============================================================================
# Test Functions
# =============================================================================


@pytest.mark.parametrize(
    "value, default, expected",
    [
        (None, None, None),
        (None, 0.0, 0.0),
        (10, None, 10.0),
        (3.5, None, 3.5),
        ("20", None, 20.0),
        (" 20 m", None, 20.0),
        ("45.5 %", None, 45.5),
        ("100/ha", None, 100.0),
        ("-2.5 kg", None, -2.5),
        ("1.5e3 m", None, 1500.0),
        ("invalid", None, None),
        ("invalid", 1.0, 1.0),
        ([], None, None),  # List -> default (line 76->81)
        ({}, 0.0, 0.0),  # Dict -> default
    ],
)
def test_types_to_number(
    value: object,
    default: float | None,
    expected: float | None,
) -> None:
    """Test types_to_number() parsing numeric prefixes from strings."""
    assert types_to_number(value, default) == expected


@pytest.mark.parametrize(
    "value, expected",
    [
        ("1e3", 1000.0),
        ("1E-2 m", 0.01),
        ("1.", 1.0),
        (".5", 0.5),
        ("+3", 3.0),
        ("1e", 1.0),
        ("1,5", None),
        ("1,234.50", None),
        ("1 2", None),
        ("- 1", None),
        ("", None),
        ("1e400", math.inf),
        (10**400, math.inf),
        (True, 1.0),
    ],
)
def test_types_to_number_formats(
    value: object, expected: float | None
) -> None:
    """Exponents, bare points and overflow; grouping is refused."""
    assert types_to_number(value) == expected


@pytest.mark.parametrize("value", ["1e400", "-1e400", 10**400, "nan"])
def test_types_to_number_finite_only(value: object) -> None:
    """finite=True refuses infinities and NaN."""
    assert types_to_number(value, -1.0, finite=True) == -1.0


@pytest.mark.parametrize(
    "value",
    ["1" * 50000 + "!", "1" + " " * 50000 + "!", "1" + "m" * 50000 + "!"],
)
def test_types_to_number_hostile_input_is_fast(value: str) -> None:
    """Long hostile strings fail in linear time."""
    start = time.perf_counter()
    assert types_to_number(value) is None
    assert time.perf_counter() - start < 1.0
