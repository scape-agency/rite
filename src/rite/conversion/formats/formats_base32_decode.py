# =============================================================================
# Docstring
# =============================================================================

"""
Base32 Decode Module
====================

Decode base32 text (padded or not, any case) to bytes.

"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Standard Library
import base64
import binascii

# =============================================================================
# Functions
# =============================================================================


def formats_base32_decode(
    s: str | bytes,
    default: bytes | None = None,
    *,
    strict: bool = False,
) -> bytes | None:
    """
    Decode base32 text; padding is optional and case is ignored.

    Args:
        s: The encoded text (``str`` or ASCII ``bytes``).
        default: Returned when decoding fails (not strict).
        strict: Raise ``ValueError`` instead of returning ``default``.

    Returns:
        The decoded bytes, or ``default``.

    Raises:
        ValueError: (strict) The input is not valid base32.

    Examples:
        >>> formats_base32_decode("NBSWY3DP")
        b'hello'
        >>> formats_base32_decode("nbswy3dp")
        b'hello'
        >>> formats_base32_decode("NBSW1") is None
        True

    """
    try:
        if isinstance(s, (bytes, bytearray)):
            s = bytes(s).decode("ascii")
        if not isinstance(s, str):
            raise ValueError(f"base32 input must be text, got {type(s)!r}")
        text = s.rstrip("=")
        if "=" in text:
            raise ValueError("padding inside the text")
        text += "=" * (-len(text) % 8)
        return base64.b32decode(text, casefold=True)
    except (binascii.Error, ValueError) as error:
        if strict:
            raise ValueError(f"invalid base32: {error}") from error
        return default


# =============================================================================
# Module Exports
# =============================================================================

__all__: list[str] = [
    "formats_base32_decode",
]
