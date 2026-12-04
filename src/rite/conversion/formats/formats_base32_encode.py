# =============================================================================
# Docstring
# =============================================================================

"""
Base32 Encode Module
====================

Encode bytes as base32 (RFC 4648), unpadded by default, as TOTP secrets
use it.

"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Standard Library
import base64

# =============================================================================
# Functions
# =============================================================================


def formats_base32_encode(
    data: bytes | str,
    encoding: str = "utf-8",
    *,
    padding: bool = False,
) -> str:
    """
    Encode data as upper-case base32.

    Args:
        data: Bytes, or text encoded with ``encoding``.
        encoding: Text encoding for ``str`` input.
        padding: Keep the trailing ``=`` padding.

    Returns:
        The encoded text.

    Examples:
        >>> formats_base32_encode(b"hello")
        'NBSWY3DP'
        >>> formats_base32_encode(b"hi", padding=True)
        'NBUQ===='

    """
    if isinstance(data, str):
        data = data.encode(encoding)
    text = base64.b32encode(bytes(data)).decode("ascii")
    return text if padding else text.rstrip("=")


# =============================================================================
# Module Exports
# =============================================================================

__all__: list[str] = [
    "formats_base32_encode",
]
