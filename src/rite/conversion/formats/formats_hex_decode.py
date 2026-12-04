# =============================================================================
# Docstring
# =============================================================================

"""
Hex Decode Module
=================

Decode hexadecimal text to bytes.

"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# =============================================================================
# Functions
# =============================================================================


def formats_hex_decode(
    s: str,
    default: bytes | None = None,
    *,
    strict: bool = False,
) -> bytes | None:
    """
    Decode hexadecimal text to bytes.

    Whitespace between the digits is ignored; upper and lower case work.

    Args:
        s: Hexadecimal text.
        default: Returned when decoding fails (not strict).
        strict: Raise ``ValueError`` instead of returning ``default``.

    Returns:
        The decoded bytes, or ``default``.

    Raises:
        ValueError: (strict) The input is not valid hexadecimal.

    Examples:
        >>> formats_hex_decode("68656c6c6f")
        b'hello'
        >>> formats_hex_decode("68 65 6C 6C 6F")
        b'hello'
        >>> formats_hex_decode("invalid") is None
        True

    """
    try:
        if not isinstance(s, str):
            raise ValueError(f"hex input must be text, got {type(s)!r}")
        return bytes.fromhex("".join(s.split()))
    except ValueError as error:
        if strict:
            raise ValueError(f"invalid hex: {error}") from error
        return default


# =============================================================================
# Module Exports
# =============================================================================

__all__: list[str] = [
    "formats_hex_decode",
]
