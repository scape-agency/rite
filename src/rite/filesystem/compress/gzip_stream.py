# =============================================================================
# Docstring
# =============================================================================

"""
GZIP Stream Module
==================

A readable stream that gzip-compresses another stream while it is read.

"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Standard Library
import io
from typing import Any, IO
import zlib

# =============================================================================
# Classes
# =============================================================================


class GzipStream(io.RawIOBase):
    """
    Compress the bytes of ``raw`` with gzip while they are read.

    Reading the stream gives the gzip encoding of ``raw``'s content, so a
    large file can be uploaded compressed without holding it in memory.
    Text chunks (from a stream opened in text mode) are encoded as UTF-8.

    Args:
        raw: The readable source stream.
        level: The zlib compression level (9: best).

    Example:
        >>> import gzip, io
        >>> gzip.decompress(GzipStream(io.BytesIO(b"data")).read())
        b'data'

    """

    def __init__(
        self,
        raw: IO[Any],
        level: int = zlib.Z_BEST_COMPRESSION,
    ) -> None:
        """Wrap ``raw``."""
        super().__init__()
        self.raw = raw
        self._compressor: Any = zlib.compressobj(level=level, wbits=31)
        self._leftover = bytearray()

    def readable(self) -> bool:
        """Return ``True``: the stream is readable."""
        return True

    def readinto(self, buffer: Any) -> int:
        """Fill ``buffer`` with compressed bytes; return how many (0: end)."""
        size = len(buffer)
        while len(self._leftover) < size and self._compressor is not None:
            chunk = self.raw.read(max(size, io.DEFAULT_BUFFER_SIZE))
            if isinstance(chunk, str):
                chunk = chunk.encode("utf-8")
            if not chunk:
                self._leftover += self._compressor.flush(zlib.Z_FINISH)
                self._compressor = None
                break
            self._leftover += self._compressor.compress(bytes(chunk))
        count = min(size, len(self._leftover))
        buffer[:count] = self._leftover[:count]
        del self._leftover[:count]
        return count


# =============================================================================
# Module Exports
# =============================================================================

__all__: list[str] = [
    "GzipStream",
]
