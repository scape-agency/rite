# =============================================================================
# Test: units_bytes_to_string
# =============================================================================

"""
Tests for rite.conversion.units.units_bytes.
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
from rite.conversion.units.units_bytes import units_bytes_to_string

# =============================================================================
# Test Functions
# =============================================================================


@pytest.mark.parametrize(
    ("value", "expected"),
    [
        (0, "0.0 B"),
        (1, "1.0 B"),
        (1023, "1023.0 B"),
        (1024, "1.0 KB"),
        (1536, "1.5 KB"),
        (1048576, "1.0 MB"),
        (1024**4, "1.0 TB"),
        (1024**5, "1.0 PB"),
        (1024**6, "1024.0 PB"),
        (Decimal("2048"), "2.0 KB"),
        (512.5, "512.5 B"),
    ],
)
def test_defaults(value: float, expected: str) -> None:
    """Base 1024, one decimal, KB-style labels."""
    assert units_bytes_to_string(value) == expected


def test_rounding_promotes_unit() -> None:
    """A value that rounds up to the base moves to the next unit."""
    assert units_bytes_to_string(1023.99 * 1024) == "1.0 MB"
    assert units_bytes_to_string(1023.96, bytes_precision=0) == "1.0 KB"
    assert units_bytes_to_string(1024**6 - 1) == "1024.0 PB"


def test_precision_options() -> None:
    """precision and bytes_precision control decimals."""
    assert units_bytes_to_string(1572864, precision=2) == "1.50 MB"
    assert units_bytes_to_string(512, bytes_precision=0) == "512 B"
    assert units_bytes_to_string(1536, precision=0) == "2 KB"


def test_base_and_labels() -> None:
    """Base 1000, IEC labels and custom labels."""
    assert units_bytes_to_string(1500, base=1000) == "1.5 KB"
    assert units_bytes_to_string(1536, iec=True) == "1.5 KiB"
    labels = ("bytes", "kB", "MB")
    assert units_bytes_to_string(10, labels=labels) == "10.0 bytes"
    assert units_bytes_to_string(1024**3, labels=labels) == "1024.0 MB"


def test_negative() -> None:
    """Negative sizes keep their sign; tiny ones lose it."""
    assert units_bytes_to_string(-2048) == "-2.0 KB"
    assert units_bytes_to_string(-0.01) == "0.0 B"


@pytest.mark.parametrize("value", [None, "12", True, [1]])
def test_type_errors(value: object) -> None:
    """Non-numbers raise TypeError."""
    with pytest.raises(TypeError):
        units_bytes_to_string(value)  # type: ignore[arg-type]


@pytest.mark.parametrize(
    ("value", "kwargs"),
    [
        (float("nan"), {}),
        (float("inf"), {}),
        (1, {"base": 1023}),
        (1, {"labels": ()}),
    ],
)
def test_value_errors(value: float, kwargs: dict[str, object]) -> None:
    """NaN, infinity, a bad base or empty labels raise ValueError."""
    with pytest.raises(ValueError):
        units_bytes_to_string(value, **kwargs)  # type: ignore[arg-type]
