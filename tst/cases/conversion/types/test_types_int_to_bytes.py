# =============================================================================
# Test: types_int_to_bytes
# =============================================================================

"""
Tests for rite.conversion.types.types_int_to_bytes.
"""

# =============================================================================
# Imports
# =============================================================================


# Import | Future
from __future__ import annotations

# Import | Libraries
import pytest

# Import | Local Modules
from rite.conversion.types.types_int_to_bytes import types_int_to_bytes

# =============================================================================
# Test Functions
# =============================================================================


@pytest.mark.parametrize(
    ("value", "length", "expected"),
    [
        (0, None, b"\x00"),
        (255, None, b"\xff"),
        (256, None, b"\x01\x00"),
        (65537, None, b"\x01\x00\x01"),
        (1, 4, b"\x00\x00\x00\x01"),
        (0, 0, b""),
    ],
)
def test_types_int_to_bytes(
    value: int, length: int | None, expected: bytes
) -> None:
    """Minimal big-endian bytes, or padded to length."""
    assert types_int_to_bytes(value, length) == expected


@pytest.mark.parametrize(
    ("value", "length", "message"),
    [
        (-1, None, "non-negative"),
        (True, None, "non-negative"),
        (1.0, None, "non-negative"),
        (256, 1, "does not fit"),
        (1, -1, "does not fit"),
    ],
)
def test_types_int_to_bytes_refuses(
    value: object, length: int | None, message: str
) -> None:
    """Negative, non-int and too-short lengths raise ValueError."""
    with pytest.raises(ValueError, match=message):
        types_int_to_bytes(value, length)  # type: ignore[arg-type]
