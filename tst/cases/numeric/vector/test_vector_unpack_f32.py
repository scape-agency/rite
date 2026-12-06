# =============================================================================
# Test: vector_unpack_f32
# =============================================================================

"""
Tests for rite.numeric.vector.vector_unpack_f32.
"""

# =============================================================================
# Imports
# =============================================================================


# Import | Future
from __future__ import annotations

# Import | Standard Library
import struct

# Import | Libraries
import pytest

# Import | Local Modules
from rite.numeric.vector.vector_unpack_f32 import vector_unpack_f32

# =============================================================================
# Test Functions
# =============================================================================


@pytest.mark.parametrize(
    ("blob", "match"),
    [
        (b"\x00\x00\x00", "four bytes"),
        (struct.pack("<f", float("nan")), "NaN"),
        (struct.pack("<2f", 1.0, float("-inf")), "infinity"),
    ],
)
def test_vector_unpack_f32_refuses(blob: bytes, match: str) -> None:
    """A ragged length or a non-finite value raises ValueError."""
    with pytest.raises(ValueError, match=match):
        vector_unpack_f32(blob)


@pytest.mark.parametrize("blob", [None, "abcd", [0, 0, 0, 0]])
def test_vector_unpack_f32_refuses_types(blob: object) -> None:
    """None and other non-bytes raise TypeError."""
    with pytest.raises(TypeError, match="bytes"):
        vector_unpack_f32(blob)  # type: ignore[arg-type]
