# =============================================================================
# Test: types_is_number
# =============================================================================

"""
Tests for rite.conversion.types.types_is_number.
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
from typing import Any

# Import | Libraries
import pytest

# Import | Local Modules
from rite.conversion.types.types_is_number import types_is_number

# =============================================================================
# Test Functions
# =============================================================================


@pytest.mark.parametrize(
    ("value", "expected"),
    [
        (0, True),
        (-3, True),
        (2.5, True),
        (math.nan, True),
        (math.inf, True),
        (10**400, True),
        (True, False),
        (False, False),
        ("3", False),
        (None, False),
        (Decimal("1"), False),
        (Fraction(1, 2), False),
        (1j, False),
    ],
)
def test_is_number(value: Any, expected: bool) -> None:
    """Only int and float pass, never bool."""
    assert types_is_number(value) is expected
