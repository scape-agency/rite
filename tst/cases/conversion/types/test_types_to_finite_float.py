# =============================================================================
# Test: types_to_finite_float
# =============================================================================

"""
Tests for rite.conversion.types.types_to_finite_float.
"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Standard Library
from decimal import Decimal
from typing import Any

# Import | Libraries
import pytest

# Import | Local Modules
from rite.conversion.types.types_to_finite_float import types_to_finite_float

# =============================================================================
# Helpers
# =============================================================================


class _Custom(Exception):
    """A caller's own error class."""


# =============================================================================
# Test Functions
# =============================================================================


@pytest.mark.parametrize(
    ("value", "expected"),
    [
        (1, 1.0),
        ("2.5", 2.5),
        (" -3 ", -3.0),
        (Decimal("0.25"), 0.25),
        (True, 1.0),
        (1e308, 1e308),
    ],
)
def test_finite(value: Any, expected: float) -> None:
    """Finite numbers come back as floats."""
    assert types_to_finite_float(value) == expected


@pytest.mark.parametrize(
    "value", [float("nan"), float("inf"), "-inf", "1e400"]
)
def test_not_finite(value: Any) -> None:
    """NaN and infinities raise, naming what and the value."""
    with pytest.raises(ValueError) as caught:
        types_to_finite_float(value, "width")
    assert str(caught.value) == (
        f"width: expected a finite number, got {value!r}"
    )


def test_overflow() -> None:
    """An int too large for a float is reported, cut to 20 characters."""
    with pytest.raises(ValueError) as caught:
        types_to_finite_float(10**400)
    assert str(caught.value) == "number too large (10000000000000000000…)"


def test_error_class() -> None:
    """The caller's error class is raised, with the same message."""
    with pytest.raises(_Custom, match="^x: expected a finite number"):
        types_to_finite_float("nan", "x", error=_Custom)
    with pytest.raises(_Custom, match="^number too large"):
        types_to_finite_float(10**400, error=_Custom)


def test_unreadable_passes_float_errors() -> None:
    """What float() cannot read raises what float() raises."""
    with pytest.raises(ValueError, match="could not convert"):
        types_to_finite_float("abc", error=_Custom)
    with pytest.raises(TypeError):
        types_to_finite_float(None, error=_Custom)
