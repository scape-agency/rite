# =============================================================================
# Docstring
# =============================================================================

"""
Base64url Decode Module
=======================

Decode URL-safe base64 (padded or not), refusing any other character.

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

_BASE64URL = re.compile(r"[A-Za-z0-9_-]*={0,2}")

# =============================================================================
# Functions
# =============================================================================


def formats_base64url_decode(
    s: str | bytes,
    default: bytes | None = None,
    *,
    strict: bool = False,
) -> bytes | None:
    r"""
    Decode URL-safe base64 text, with or without ``=`` padding.

    Only the URL-safe alphabet is accepted: ``+``, ``/``, whitespace and
    any other character make the input invalid (a token is never decoded
    "around" junk).

    Args:
        s: The encoded text (``str`` or ASCII ``bytes``).
        default: Returned when decoding fails (not strict).
        strict: Raise ``ValueError`` instead of returning ``default``.

    Returns:
        The decoded bytes, or ``default``.

    Raises:
        ValueError: (strict) The input is not valid base64url.

    Examples:
        >>> formats_base64url_decode("aGVsbG8gd29ybGQh")
        b'hello world!'
        >>> formats_base64url_decode("-_8")
        b'\xfb\xff'
        >>> formats_base64url_decode("a+b/") is None
        True

    """
    try:
        if isinstance(s, (bytes, bytearray)):
            s = bytes(s).decode("ascii")
        if not isinstance(s, str) or not _BASE64URL.fullmatch(s):
            raise ValueError("characters outside the base64url alphabet")
        text = s.rstrip("=")
        if len(text) % 4 == 1 or (s != text and (len(s) % 4)):
            raise ValueError("invalid base64url length or padding")
        text += "=" * (-len(text) % 4)
        return base64.urlsafe_b64decode(text)
    except (binascii.Error, ValueError) as error:
        if strict:
            raise ValueError(f"invalid base64url: {error}") from error
        return default


# =============================================================================
# Module Exports
# =============================================================================

__all__: list[str] = [
    "formats_base64url_decode",
]
