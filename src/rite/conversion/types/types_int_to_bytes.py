# =============================================================================
# Docstring
# =============================================================================

"""
Int To Bytes
============

Write a non-negative integer as big-endian bytes.

"""

# =============================================================================
# Imports
# =============================================================================


# Import | Future
from __future__ import annotations

# =============================================================================
# Functions
# =============================================================================


def types_int_to_bytes(value: int, length: int | None = None) -> bytes:
    r"""
    Return ``value`` as unsigned big-endian bytes.

    Without ``length`` the shortest form is used, at least one byte
    (``0`` is ``b"\x00"``), as JWK and JWA want for RSA moduli and
    exponents; with ``length`` the bytes are left-padded with zeros
    to it (a fixed-size EC coordinate).

    Args:
        value: A non-negative ``int`` (``bool`` is refused).
        length: The exact number of bytes, or ``None``.

    Returns:
        The bytes.

    Raises:
        ValueError: For a negative value, a non-int, or a ``length``
            that is too short for the value.

    Examples:
        >>> types_int_to_bytes(65537)
        b'\x01\x00\x01'
        >>> types_int_to_bytes(1, 4)
        b'\x00\x00\x00\x01'
    """
    if isinstance(value, bool) or not isinstance(value, int) or value < 0:
        raise ValueError(f"not a non-negative int: {value!r}")
    size = max(1, (value.bit_length() + 7) // 8) if length is None else length
    try:
        return value.to_bytes(size, "big")
    except (OverflowError, ValueError) as error:
        raise ValueError(f"{value} does not fit in {length} bytes") from error


# =============================================================================
# Exports
# =============================================================================

__all__: list[str] = ["types_int_to_bytes"]
