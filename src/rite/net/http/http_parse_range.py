# =============================================================================
# Docstring
# =============================================================================

"""
HTTP Parse Range
================

Read the byte range an HTTP ``Range`` header asks for (RFC 9110, one
range).

"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Standard Library
import re
from typing import Literal

# =============================================================================
# Constants
# =============================================================================

_RANGE = re.compile(r"^\s*bytes\s*=\s*(\d*)\s*-\s*(\d*)\s*$", re.IGNORECASE)

# =============================================================================
# Functions
# =============================================================================


def http_parse_range(
    header: str | None,
    size: int,
) -> tuple[int, int] | Literal[False] | None:
    """
    Return ``(first, last)`` (inclusive) of a ``size``-byte body to send.

    ``bytes=500-999`` is bytes 500 to 999, ``bytes=500-`` from 500 to the
    end, ``bytes=-500`` the last 500 bytes (all of them when the body is
    shorter); a last byte past the end is cut to the end.

    ``None`` means: ignore the header and send the whole body with
    ``200``, as RFC 9110 allows, for no header, another unit, several
    ranges, a first byte after the last, or anything malformed.
    ``False`` means the range cannot be satisfied (``416``): a first byte
    at or past the end, a zero-length suffix, or any suffix of an empty
    body.

    Args:
        header: The ``Range`` header value, or ``None``.
        size: The body's length in bytes.

    Returns:
        The inclusive byte range, ``None`` or ``False``.

    Examples:
        >>> http_parse_range("bytes=0-99", 1000)
        (0, 99)
        >>> http_parse_range("bytes=-100", 1000)
        (900, 999)
        >>> http_parse_range("bytes=900-2000", 1000)
        (900, 999)
        >>> http_parse_range("bytes=1000-", 1000)
        False
        >>> http_parse_range("bytes=0-1,5-9", 1000) is None
        True
    """
    if not header:
        return None
    match = _RANGE.match(header)
    if match is None:
        return None
    first_text, last_text = match.groups()
    if not first_text and not last_text:
        return None
    if not first_text:
        length = int(last_text)
        if length == 0 or size == 0:
            return False
        return max(0, size - length), size - 1
    first = int(first_text)
    last = int(last_text) if last_text else None
    if last is not None and last < first:
        return None
    if first >= size:
        return False
    last = size - 1 if last is None else last
    return first, min(last, size - 1)


# =============================================================================
# Module Exports
# =============================================================================

__all__: list[str] = ["http_parse_range"]
