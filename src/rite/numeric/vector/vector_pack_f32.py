# =============================================================================
# Docstring
# =============================================================================

"""
Vector Pack F32
===============

Pack a vector as little-endian 32-bit floats.

"""

# =============================================================================
# Imports
# =============================================================================


# Import | Future
from __future__ import annotations

# Import | Standard Library
from collections.abc import Iterable
from decimal import Decimal
import math
from numbers import Real
import struct
from typing import Any

# =============================================================================
# Functions
# =============================================================================


def vector_pack_f32(vector: Iterable[Any]) -> bytes:
    """
    Return ``vector`` as little-endian 32-bit floats, four bytes each.

    The storage format of embeddings in a binary column (SQLite,
    a cache) and of ``Float32Array`` in a browser. Values are rounded
    to the nearest float32.

    Args:
        vector: The numbers (``int``, ``float``, ``Decimal``,
            ``Fraction``; not ``bool`` or strings).

    Returns:
        The packed bytes, ``4 * len(vector)`` of them.

    Raises:
        TypeError: When a value is not a number.
        ValueError: When a value is NaN, infinite or too large for a
            float32 (about 3.4e38).

    Examples:
        >>> vector_pack_f32([1.0, -2.5]).hex()
        '0000803f000020c0'
    """
    values: list[float] = []
    for value in vector:
        if isinstance(value, bool) or not isinstance(value, (Real, Decimal)):
            raise TypeError(f"a vector holds numbers, not {value!r}")
        try:
            number = float(value)
        except OverflowError:
            number = math.inf
        if not math.isfinite(number):
            raise ValueError(f"a vector holds finite numbers, not {value!r}")
        values.append(number)
    try:
        return struct.pack(f"<{len(values)}f", *values)
    except OverflowError:
        raise ValueError("a value does not fit a 32-bit float") from None


# =============================================================================
# Exports
# =============================================================================

__all__: list[str] = ["vector_pack_f32"]
