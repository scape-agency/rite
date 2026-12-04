# =============================================================================
# Docstring
# =============================================================================

"""
SHA-512 Hash
============

Compute a SHA-512 hash.

Examples
--------
>>> from rite.crypto.hash import hash_sha512
>>> hash_sha512("hello")[:16]
'9b71d224bd62f378'

"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Standard Library
import hashlib

# =============================================================================
# Functions
# =============================================================================


def hash_sha512(
    data: str | bytes | bytearray | memoryview,
    encoding: str = "utf-8",
    errors: str = "strict",
) -> str:
    r"""
    Compute a SHA-512 hash.

    Args:
        data: Text or bytes-like data to hash.
        encoding: Text encoding used when ``data`` is a string.
        errors: Encoding error handler, e.g. ``"surrogatepass"`` to hash
            text that holds lone surrogates.

    Returns:
        Lower-case hexadecimal digest (128 characters).

    Raises:
        UnicodeEncodeError: ``data`` cannot be encoded with ``errors``.

    Example:
        >>> hash_sha512("hello")[:16]
        '9b71d224bd62f378'
        >>> hash_sha512(b"hello") == hash_sha512("hello")
        True
        >>> hash_sha512("\ud800", errors="surrogatepass") != ""
        True
    """
    if isinstance(data, str):
        data = data.encode(encoding, errors)

    return hashlib.sha512(data).hexdigest()


# =============================================================================
# Module Exports
# =============================================================================

__all__: list[str] = [
    "hash_sha512",
]
