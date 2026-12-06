# =============================================================================
# Docstring
# =============================================================================

"""
RIFF Chunk
==========

Build one RIFF chunk (WebP, WAV, AVI): FourCC, size, data, padding.

"""

# =============================================================================
# Imports
# =============================================================================


# Import | Future
from __future__ import annotations

# Import | Standard Library
import struct

# =============================================================================
# Constants
# =============================================================================

#: The longest chunk data a 32-bit size field holds.
_MAX_LENGTH = 2**32 - 1

# =============================================================================
# Functions
# =============================================================================


def riff_chunk(fourcc: bytes, body: bytes | bytearray | memoryview) -> bytes:
    """
    Return a RIFF chunk of type ``fourcc`` holding ``body``.

    A chunk is the four-character code, the data size (4 bytes,
    little-endian, without the padding), the data and a NUL byte when
    the size is odd, so the next chunk starts at an even offset. The
    file itself is ``riff_chunk(b"RIFF", b"WEBP" + chunks)``.

    Args:
        fourcc: The chunk type: four printable ASCII characters
            (``b"VP8 "``, ``b"EXIF"``, ``b"XMP "``, ``b"fmt "``).
        body: The chunk data.

    Returns:
        The chunk bytes.

    Raises:
        ValueError: When ``fourcc`` is not four printable ASCII
            characters or the data is longer than 2**32 - 1 bytes.

    Examples:
        >>> riff_chunk(b"EXIF", b"abc").hex()
        '455849460300000061626300'
        >>> riff_chunk(b"XMP ", b"ab")
        b'XMP \\x02\\x00\\x00\\x00ab'
    """
    if (
        not isinstance(fourcc, bytes)
        or len(fourcc) != 4
        or not all(0x20 <= byte <= 0x7E for byte in fourcc)
    ):
        raise ValueError(
            f"a RIFF chunk type is four printable ASCII characters: {fourcc!r}"
        )
    data = bytes(body)
    if len(data) > _MAX_LENGTH:
        raise ValueError("RIFF chunk data is longer than 2**32 - 1 bytes")
    pad = b"\x00" if len(data) % 2 else b""
    return fourcc + struct.pack("<I", len(data)) + data + pad


# =============================================================================
# Exports
# =============================================================================

__all__: list[str] = ["riff_chunk"]
