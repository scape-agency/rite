# =============================================================================
# Docstring
# =============================================================================

"""
Base64url UInt
==============

Encode a non-negative integer as JWA ``Base64urlUInt``.

"""

# =============================================================================
# Imports
# =============================================================================


# Import | Future
from __future__ import annotations

# Import | Local Modules
from ..types.types_int_to_bytes import types_int_to_bytes
from .formats_base64url_encode import formats_base64url_encode

# =============================================================================
# Functions
# =============================================================================


def formats_base64url_uint(value: int) -> str:
    """
    Return ``value`` as a ``Base64urlUInt`` (RFC 7518 section 2).

    The shortest big-endian bytes of the integer (one zero byte for
    ``0``), base64url-encoded without padding: the form of ``n``,
    ``e`` and the other integers of a JSON Web Key.

    Args:
        value: A non-negative ``int``.

    Returns:
        The encoded value.

    Raises:
        ValueError: For a negative value or a non-int.

    Examples:
        >>> formats_base64url_uint(65537)
        'AQAB'
        >>> formats_base64url_uint(0)
        'AA'
    """
    return formats_base64url_encode(types_int_to_bytes(value))


# =============================================================================
# Exports
# =============================================================================

__all__: list[str] = ["formats_base64url_uint"]
