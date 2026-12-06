# =============================================================================
# Docstring
# =============================================================================

"""
Vector Unpack F32
=================

Read a vector stored as little-endian 32-bit floats.

"""

# =============================================================================
# Imports
# =============================================================================


# Import | Future
from __future__ import annotations

# Import | Standard Library
import math
import struct

# =============================================================================
# Functions
# =============================================================================


def vector_unpack_f32(blob: bytes | bytearray | memoryview) -> list[float]:
    """
    Return the vector :func:`vector_pack_f32` packed into ``blob``.

    Args:
        blob: The bytes (a ``memoryview``, as some database drivers
            return for a binary column, is accepted).

    Returns:
        The vector as a list of floats.

    Raises:
        TypeError: When ``blob`` is not bytes-like (``None`` too: a
            missing vector is not an empty one).
        ValueError: When the length is not a multiple of four, or a
            value is NaN or infinite.

    Examples:
        >>> vector_unpack_f32(bytes.fromhex("0000803f000020c0"))
        [1.0, -2.5]
    """
    if not isinstance(blob, (bytes, bytearray, memoryview)):
        raise TypeError(f"a packed vector is bytes, not {blob!r}")
    data = bytes(blob)
    if len(data) % 4:
        raise ValueError("a packed vector has four bytes per value")
    values = list(struct.unpack(f"<{len(data) // 4}f", data))
    if not all(math.isfinite(value) for value in values):
        raise ValueError("a packed vector holds a NaN or an infinity")
    return values


# =============================================================================
# Exports
# =============================================================================

__all__: list[str] = ["vector_unpack_f32"]
