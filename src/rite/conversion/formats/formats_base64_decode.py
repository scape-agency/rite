# =============================================================================
# Docstring
# =============================================================================

"""
Base64 Decode Module
====================

Decode standard base64 text to bytes, validating the alphabet.

"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Standard Library
import base64
import binascii
import re

# =============================================================================
# Constants
# =============================================================================

_WHITESPACE = re.compile(r"[ \t\r\n\f\v]+")
_JUNK = re.compile(r"[^A-Za-z0-9+/=]+")

# =============================================================================
# Functions
# =============================================================================


def formats_base64_decode(
    s: str | bytes,
    default: bytes | None = None,
    *,
    strict: bool = False,
    validate: bool = True,
) -> bytes | None:
    """
    Decode base64 text to bytes.

    ASCII whitespace (line breaks of MIME base64) is ignored and missing
    ``=`` padding is added. With ``validate`` (default) any character
    outside the base64 alphabet makes the input invalid, so ``"@@@"`` is
    an error instead of ``b""``.

    Args:
        s: Base64 text (``str`` or ASCII ``bytes``).
        default: Returned when decoding fails (not strict).
        strict: Raise ``ValueError`` instead of returning ``default``.
        validate: Refuse characters outside the alphabet (``False``:
            discard them, like :func:`base64.b64decode`).

    Returns:
        The decoded bytes, or ``default``.

    Raises:
        ValueError: (strict) The input is not valid base64.

    Examples:
        >>> formats_base64_decode("aGVsbG8=")
        b'hello'
        >>> formats_base64_decode("aGVsbG8")
        b'hello'
        >>> formats_base64_decode("@@@") is None
        True

    """
    try:
        if isinstance(s, (bytes, bytearray)):
            s = bytes(s).decode("ascii")
        if not isinstance(s, str):
            raise ValueError(f"base64 input must be text, got {type(s)!r}")
        text = _WHITESPACE.sub("", s)
        if not validate:
            text = _JUNK.sub("", text)
        if len(text) % 4 == 1:
            raise ValueError("invalid base64 length")
        text += "=" * (-len(text) % 4)
        return base64.b64decode(text, validate=validate)
    except (binascii.Error, ValueError) as error:
        if strict:
            raise ValueError(f"invalid base64: {error}") from error
        return default


# =============================================================================
# Module Exports
# =============================================================================

__all__: list[str] = [
    "formats_base64_decode",
]
