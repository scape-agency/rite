# =============================================================================
# Docstring
# =============================================================================

"""
File Handle Size Module
=======================

Find the size of an open file without moving its position.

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
# Functions
# =============================================================================


def file_handle_size(handle: Any, *, remaining: bool = False) -> int | None:
    """
    Return the size of an open file in bytes, or ``None`` when unknown.

    Tried in order: an integer ``size`` attribute (Django's ``File`` and
    uploads), seeking to the end (the position is restored), then
    ``fstat`` of a regular file's descriptor.

    Args:
        handle: A file object.
        remaining: Return the bytes from the current position to the end
            instead of the whole size (needs a seekable handle).

    Returns:
        The size in bytes, or ``None``.

    Example:
        >>> import io
        >>> file_handle_size(io.BytesIO(b"hello"))
        5

    """
    size = getattr(handle, "size", None)
    if isinstance(size, int) and not isinstance(size, bool) and not remaining:
        return size

    try:
        position = handle.tell()
    except (AttributeError, OSError, ValueError, io.UnsupportedOperation):
        position = None
    if isinstance(position, int):
        try:
            end = handle.seek(0, io.SEEK_END)
            if not isinstance(end, int):
                end = handle.tell()
        except (AttributeError, OSError, ValueError, io.UnsupportedOperation):
            end = None
        finally:
            try:
                handle.seek(position)
            except (AttributeError, OSError, ValueError):
                pass
        if isinstance(end, int):
            return end - position if remaining else end

    if remaining:
        return None
    try:
        info = os.fstat(handle.fileno())
    except (AttributeError, OSError, ValueError, io.UnsupportedOperation):
        return None
    return info.st_size if stat.S_ISREG(info.st_mode) else None


# =============================================================================
# Module Exports
# =============================================================================

__all__: list[str] = [
    "file_handle_size",
]
