# =============================================================================
# Docstring
# =============================================================================

"""
HTTP Header Is Safe
===================

Tell whether a header name or value is free of line breaks and NULs.

"""

# =============================================================================
# Imports
# =============================================================================


# Import | Future
from __future__ import annotations

# Import | Standard Library
from typing import Any

# =============================================================================
# Constants
# =============================================================================

_UNSAFE = ("\r", "\n", "\x00")
_UNSAFE_BYTES = (b"\r", b"\n", b"\x00")

# =============================================================================
# Functions
# =============================================================================


def http_header_is_safe(value: Any) -> bool:
    r"""
    Return whether ``value`` can go into an HTTP or mail header as is.

    A CR or LF would end the header line and start a new one (header
    injection, response splitting) and a NUL ends it in C code; any
    of them makes the value unsafe. Other control characters are not
    checked. Text and bytes are checked as they are, anything else as
    its ``str()``; ``None`` counts as safe (nothing is written).

    Args:
        value: A header name or value.

    Returns:
        Whether it holds no CR, LF or NUL.

    Examples:
        >>> http_header_is_safe("text/plain; charset=utf-8")
        True
        >>> http_header_is_safe("x\r\nSet-Cookie: a=b")
        False
    """
    if value is None:
        return True
    if isinstance(value, (bytes, bytearray)):
        return not any(byte in value for byte in _UNSAFE_BYTES)
    text = str(value)
    return not any(char in text for char in _UNSAFE)


# =============================================================================
# Exports
# =============================================================================

__all__: list[str] = ["http_header_is_safe"]
