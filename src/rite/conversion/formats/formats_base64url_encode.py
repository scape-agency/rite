# =============================================================================
# Docstring
# =============================================================================

"""
Base64url Encode Module
=======================

Encode bytes as URL-safe base64 (RFC 4648 §5), unpadded by default, as
JWTs, PKCE challenges and cursors use it.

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


def formats_base64url_encode(
    data: bytes | str,
    encoding: str = "utf-8",
    *,
    padding: bool = False,
) -> str:
    r"""
    Encode data as URL-safe base64 (``-`` and ``_`` instead of ``+``/``/``).

    Args:
        data: Bytes, or text encoded with ``encoding``.
        encoding: Text encoding for ``str`` input.
        padding: Keep the trailing ``=`` padding.

    Returns:
        The encoded text.

    Examples:
        >>> formats_base64url_encode(b"hello world!")
        'aGVsbG8gd29ybGQh'
        >>> formats_base64url_encode(b"\xfb\xff")
        '-_8'
        >>> formats_base64url_encode(b"\xfb\xff", padding=True)
        '-_8='

    """
    if isinstance(data, str):
        data = data.encode(encoding)
    text = base64.urlsafe_b64encode(bytes(data)).decode("ascii")
    return text if padding else text.rstrip("=")


# =============================================================================
# Module Exports
# =============================================================================

__all__: list[str] = [
    "formats_base64url_encode",
]
