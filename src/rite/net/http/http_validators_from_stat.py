# =============================================================================
# Docstring
# =============================================================================

"""
HTTP Validators From Stat
=========================

The ``ETag`` and ``Last-Modified`` of a file from its ``stat``.

"""

# =============================================================================
# Imports
# =============================================================================


# Import | Future
from __future__ import annotations

# Import | Standard Library
from datetime import datetime, timedelta, timezone
import hashlib
import os

# =============================================================================
# Constants
# =============================================================================

_EPOCH = datetime(1970, 1, 1, tzinfo=timezone.utc)

# =============================================================================
# Functions
# =============================================================================


def http_validators_from_stat(stat: os.stat_result) -> tuple[str, datetime]:
    """
    Return the ``(etag, last_modified)`` of a ``stat`` or ``fstat`` result.

    The ETag is a quoted strong tag from a digest of the size, the
    modification time in nanoseconds and the inode, so it changes
    when the file does and says nothing about the server. The
    modification time is in whole seconds, UTC: HTTP dates have no
    fraction, so a ``Last-Modified`` with microseconds would never
    equal an ``If-Modified-Since`` and no request would get a 304.

    Args:
        stat: The result of ``os.stat``, ``os.fstat`` or
            ``Path.stat``.

    Returns:
        The ETag (with its quotes) and the aware modification time.

    Examples:
        >>> import os
        >>> etag, modified = http_validators_from_stat(os.stat("."))
        >>> etag.startswith('"') and modified.microsecond == 0
        True
    """
    raw = f"{stat.st_size}-{stat.st_mtime_ns}-{stat.st_ino}".encode()
    digest = hashlib.sha1(raw, usedforsecurity=False).hexdigest()
    seconds = stat.st_mtime_ns // 1_000_000_000
    return f'"{digest}"', _EPOCH + timedelta(seconds=seconds)


# =============================================================================
# Exports
# =============================================================================

__all__: list[str] = ["http_validators_from_stat"]
