# =============================================================================
# Docstring
# =============================================================================

"""
SSE Lines
=========

Split text on the line breaks of the server-sent events format.

"""

# =============================================================================
# Imports
# =============================================================================


# Import | Future
from __future__ import annotations

# Import | Standard Library
import re

# =============================================================================
# Constants
# =============================================================================

#: The only line terminators of the event stream format.
_LINE_BREAK = re.compile(r"\r\n|\r|\n")

# =============================================================================
# Functions
# =============================================================================


def sse_lines(data: str) -> list[str]:
    """
    Split ``data`` on CRLF, CR and LF only.

    Each part becomes one ``data:`` line of an event. Not
    ``str.splitlines()``: that also splits on U+2028, U+2029, U+0085,
    VT, FF and FS to RS, which ``json.dumps(ensure_ascii=False)``
    leaves as they are; a client joins ``data:`` lines with LF, so
    such a split puts a raw newline inside a JSON string.

    Args:
        data: The event data.

    Returns:
        The lines (one empty line for ``""``).

    Raises:
        TypeError: When ``data`` is not a string.

    Examples:
        >>> sse_lines("a\\r\\nb\\rc\\nd")
        ['a', 'b', 'c', 'd']
        >>> sse_lines("x\\u2028y")
        ['x\\u2028y']
    """
    if not isinstance(data, str):
        raise TypeError(f"SSE data is a string, not {type(data).__name__}")
    return _LINE_BREAK.split(data)


# =============================================================================
# Exports
# =============================================================================

__all__: list[str] = ["sse_lines"]
