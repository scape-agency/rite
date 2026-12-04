# =============================================================================
# Docstring
# =============================================================================

"""
Bounded Zlib Inflate Module
===========================

Inflate zlib/deflate/gzip data with a limit on the output size, so a
decompression bomb cannot exhaust memory.

"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Standard Library
import zlib

# =============================================================================
# Functions
# =============================================================================


def zlib_inflate_bounded(
    data: bytes | bytearray | memoryview,
    max_size: int,
    *,
    wbits: int = zlib.MAX_WBITS,
    strict: bool = False,
) -> bytes:
    """
    Inflate ``data``, producing at most ``max_size`` bytes.

    At most ``max_size + 1`` bytes are ever inflated. By default the output
    is cut at ``max_size`` (what ``decompressobj().decompress(data,
    max_size)`` does); with ``strict=True`` a stream that would give more
    raises ``ValueError`` instead.

    Args:
        data: The compressed bytes.
        max_size: The largest output, in bytes (0 or more).
        wbits: The zlib window bits (``-15``: raw deflate, ``31``: gzip,
            ``47``: zlib or gzip).
        strict: Raise instead of cutting when the output is larger.

    Returns:
        The inflated bytes.

    Raises:
        ValueError: If ``max_size`` is negative, or (strict) the output
            would exceed it.
        zlib.error: If the data is not a valid stream.

    Example:
        >>> import zlib
        >>> zlib_inflate_bounded(zlib.compress(b"a" * 100), 10)
        b'aaaaaaaaaa'

    """
    if max_size < 0:
        raise ValueError("max_size must not be negative")
    inflater = zlib.decompressobj(wbits)
    out = inflater.decompress(data, max_size + 1)
    if len(out) > max_size:
        if strict:
            raise ValueError(f"inflated data exceeds {max_size} bytes")
        out = out[:max_size]
    return out


# =============================================================================
# Module Exports
# =============================================================================

__all__: list[str] = [
    "zlib_inflate_bounded",
]
