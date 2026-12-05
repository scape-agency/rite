# =============================================================================
# Docstring
# =============================================================================

"""
PNG Chunk
=========

Build one PNG chunk: length, type, data and CRC.

"""

# =============================================================================
# Imports
# =============================================================================


# Import | Future
from __future__ import annotations

# Import | Standard Library
import struct
import zlib

# =============================================================================
# Constants
# =============================================================================

#: The longest chunk data PNG allows.
_MAX_LENGTH = 2**31 - 1

# =============================================================================
# Functions
# =============================================================================


def png_chunk(kind: bytes, body: bytes | bytearray | memoryview) -> bytes:
    """
    Return a PNG chunk of type ``kind`` holding ``body``.

    A chunk is the data length (4 bytes, big-endian), the 4-byte type,
    the data and a CRC-32 of type and data (PNG specification,
    section 5.3).

    Args:
        kind: The chunk type: four ASCII letters (``b"IHDR"``,
            ``b"tEXt"``, ``b"IEND"``).
        body: The chunk data.

    Returns:
        The chunk bytes.

    Raises:
        ValueError: When ``kind`` is not four ASCII letters or the
            data is longer than 2**31 - 1 bytes.

    Examples:
        >>> png_chunk(b"IEND", b"").hex()
        '0000000049454e44ae426082'
    """
    if (
        not isinstance(kind, bytes)
        or len(kind) != 4
        or not kind.isalpha()
        or not kind.isascii()
    ):
        raise ValueError(f"a PNG chunk type is four ASCII letters: {kind!r}")
    data = bytes(body)
    if len(data) > _MAX_LENGTH:
        raise ValueError("PNG chunk data is longer than 2**31 - 1 bytes")
    return (
        struct.pack(">I", len(data))
        + kind
        + data
        + struct.pack(">I", zlib.crc32(kind + data))
    )


# =============================================================================
# Exports
# =============================================================================

__all__: list[str] = ["png_chunk"]
