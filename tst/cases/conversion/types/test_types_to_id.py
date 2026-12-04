# =============================================================================
# Test: types_to_id
# =============================================================================

"""
Tests for rite.conversion.types.types_to_id.
"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Libraries
import pytest

# Import | Local Modules
from rite.conversion.types.types_to_id import INT64_MAX, types_to_id

# =============================================================================
# Test Functions
# =============================================================================


@pytest.mark.parametrize(
    "value, expected",
    [
        ("0", 0),
        ("42", 42),
        ("007", 7),
        (42, 42),
        (0, 0),
        ("9223372036854775807", INT64_MAX),
        (INT64_MAX, INT64_MAX),
    ],
)
def test_types_to_id_accepts(value: object, expected: int) -> None:
    """Plain ASCII digits and non-negative ints up to int64 max."""
    assert types_to_id(value) == expected


@pytest.mark.parametrize(
    "value",
    [
        True,
        False,
        -1,
        INT64_MAX + 1,
        "9223372036854775808",
        "1" * 20,
        "9" * 5000,
        "",
        " 42",
        "42 ",
        "42\n",
        "+42",
        "-42",
        "4.2",
        "1_000",
        "1e3",
        "4²",
        "٤٢",
        "４２",
        "0x1f",
        b"42",
        4.0,
        None,
        [],
    ],
)
def test_types_to_id_rejects(value: object) -> None:
    """Hostile or ambiguous input fails closed with None."""
    assert types_to_id(value) is None


def test_types_to_id_maximum() -> None:
    """A smaller maximum is enforced for strings and ints."""
    assert types_to_id("2147483647", maximum=2**31 - 1) == 2**31 - 1
    assert types_to_id("2147483648", maximum=2**31 - 1) is None
    assert types_to_id(10, maximum=9) is None
