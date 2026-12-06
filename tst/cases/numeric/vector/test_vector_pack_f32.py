# =============================================================================
# Test: vector_pack_f32
# =============================================================================

"""
Tests for rite.numeric.vector.vector_pack_f32.
"""

# =============================================================================
# Imports
# =============================================================================


# Import | Future
from __future__ import annotations

# Import | Standard Library
from decimal import Decimal
from fractions import Fraction
import struct
from typing import Any

# Import | Libraries
import pytest

# Import | Local Modules
from rite.numeric.vector.vector_pack_f32 import vector_pack_f32
from rite.numeric.vector.vector_unpack_f32 import vector_unpack_f32

# =============================================================================
# Test Functions
# =============================================================================


def test_vector_pack_f32_round_trip() -> None:
    """Values come back rounded to float32."""
    vector = [1.0, -2.5, 0.0, 3, Decimal("0.5"), Fraction(1, 4)]
    blob = vector_pack_f32(vector)
    assert len(blob) == 4 * len(vector)
    assert blob[:8] == bytes.fromhex("0000803f000020c0")
    assert vector_unpack_f32(blob) == [1.0, -2.5, 0.0, 3.0, 0.5, 0.25]
    assert vector_unpack_f32(memoryview(blob)) == vector_unpack_f32(
        bytearray(blob)
    )
    assert vector_pack_f32(iter([])) == b""
    assert vector_unpack_f32(b"") == []


def test_vector_pack_f32_rounds() -> None:
    """0.1 is stored as the nearest float32."""
    (stored,) = vector_unpack_f32(vector_pack_f32([0.1]))
    assert stored == struct.unpack("<f", struct.pack("<f", 0.1))[0]


@pytest.mark.parametrize(
    ("vector", "match"),
    [
        ([float("nan")], "finite"),
        ([1.0, float("inf")], "finite"),
        ([10**400], "finite"),
        ([Decimal("NaN")], "finite"),
        ([1e39], "32-bit float"),
    ],
)
def test_vector_pack_f32_refuses(vector: list[Any], match: str) -> None:
    """NaN, infinities and values beyond float32 raise ValueError."""
    with pytest.raises(ValueError, match=match):
        vector_pack_f32(vector)


@pytest.mark.parametrize("vector", [[True], ["1.5"], [None]])
def test_vector_pack_f32_refuses_types(vector: list[Any]) -> None:
    """Booleans, strings and None raise TypeError."""
    with pytest.raises(TypeError, match="numbers"):
        vector_pack_f32(vector)
