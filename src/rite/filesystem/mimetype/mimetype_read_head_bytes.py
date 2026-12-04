# =============================================================================
# Docstring
# =============================================================================

"""
Read Head Bytes Module
======================

Read the first bytes of bytes, a path or a file object without consuming
the file.

"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Standard Library
import io
import os
import stat
from typing import Any

# =============================================================================
# Constants
# =============================================================================

_ERRORS: tuple[type[BaseException], ...] = (
    AttributeError,
    OSError,
    ValueError,
    TypeError,
    io.UnsupportedOperation,
)

# =============================================================================
# Helper Functions
# =============================================================================


def _read_full(read: Any, n: int) -> bytes | None:
    """Call ``read`` until ``n`` bytes or the end; None for text data."""
    chunks: list[bytes] = []
    total = 0
    while total < n:
        data = read(n - total)
        if not data:
            break
        if not isinstance(data, (bytes, bytearray, memoryview)):
            return None
        chunks.append(bytes(data))
        total += len(chunks[-1])
    return b"".join(chunks)[:n]


def _is_stream(obj: Any) -> bool:
    """Return whether ``obj`` is backed by a pipe or socket descriptor.

    Windows reports a raw pipe as seekable (``tell`` gives 0), so the
    descriptor type is checked first.
    """
    fileno = getattr(obj, "fileno", None)
    if not callable(fileno):
        return False
    try:
        mode = os.fstat(fileno()).st_mode
    except _ERRORS:
        return False
    return stat.S_ISFIFO(mode) or stat.S_ISSOCK(mode)


def _seekable(obj: Any) -> bool:
    """Return whether ``obj`` can save and restore its position."""
    if _is_stream(obj):
        return False
    seekable = getattr(obj, "seekable", None)
    if callable(seekable):
        try:
            return bool(seekable())
        except _ERRORS:
            return False
    return callable(getattr(obj, "seek", None)) and callable(
        getattr(obj, "tell", None),
    )


def _read_restoring(
    obj: Any,
    read: Any,
    n: int,
    position: int,
    from_start: bool,
) -> bytes | None:
    """Read up to ``n`` bytes, then seek back to ``position``."""
    seek = getattr(obj, "seek")
    try:
        if from_start:
            seek(0)
        return _read_full(read, n)
    except _ERRORS:
        return None
    finally:
        try:
            seek(position)
        except _ERRORS:
            pass


def _peek(obj: Any, n: int) -> bytes | None:
    """Return what ``obj.peek`` offers (None: no peek, or no bytes)."""
    peek = getattr(obj, "peek", None)
    if not callable(peek):
        return None
    try:
        data = peek(n)
    except _ERRORS:
        return None
    if isinstance(data, (bytes, bytearray, memoryview)):
        return bytes(data[:n])
    return None


# =============================================================================
# Functions
# =============================================================================


def read_head_bytes(
    obj: object,
    n: int = 8192,
    *,
    from_start: bool = True,
) -> bytes | None:
    """
    Return up to the first ``n`` bytes of ``obj`` without consuming it.

    Supported:

    - bytes, bytearray, memoryview;
    - ``os.PathLike`` objects (``pathlib.Path``): the file is opened and
      closed. A plain ``str`` is never opened as a path (it is a name or a
      URL as often as a path), it gives ``None``;
    - seekable binary file objects: read (short reads are repeated until
      ``n`` bytes or the end) and the position restored;
    - non-seekable file objects with ``peek`` (buffered pipes): whatever
      ``peek`` offers from the current position without consuming, which
      may be fewer than ``n``.

    Args:
        obj: The source.
        n: The number of bytes wanted.
        from_start: Read from the start of a seekable file (``False``: from
            its current position).

    Returns:
        The bytes, or ``None`` when they cannot be read without side
        effects (text-mode files, non-seekable streams without ``peek``,
        unreadable paths, other types).

    Example:
        >>> import io
        >>> stream = io.BytesIO(b"hello world")
        >>> stream.seek(6)
        6
        >>> read_head_bytes(stream, 5), stream.tell()
        (b'hello', 6)

    """
    if n <= 0:
        return b""
    if isinstance(obj, (bytes, bytearray, memoryview)):
        return bytes(obj[:n])
    if isinstance(obj, str):
        return None
    if isinstance(obj, os.PathLike):
        try:
            with open(obj, "rb") as handle:
                return _read_full(handle.read, n)
        except _ERRORS:
            return None

    read = getattr(obj, "read", None)
    if not callable(read):
        return None
    if _seekable(obj):
        try:
            position = getattr(obj, "tell")()
        except _ERRORS:
            position = None
        if isinstance(position, int):
            return _read_restoring(obj, read, n, position, from_start)
    return _peek(obj, n)


# =============================================================================
# Module Exports
# =============================================================================

__all__: list[str] = [
    "read_head_bytes",
]
