# =============================================================================
# Docstring
# =============================================================================

"""
BLAKE2b Hash
============

Compute a BLAKE2b hash.

Examples
--------
>>> from rite.crypto.hash import hash_blake2b
>>> hash_blake2b("hello")[:16]
'e4cfa39a3d37be31'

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


def hash_blake2b(
    data: str | bytes | bytearray | memoryview,
    digest_size: int = 64,
    encoding: str = "utf-8",
    errors: str = "strict",
) -> str:
    r"""
    Compute a BLAKE2b hash.

    Args:
        data: Text or bytes-like data to hash.
        digest_size: Digest size in bytes (1-64).
        encoding: Text encoding used when ``data`` is a string.
        errors: Encoding error handler, e.g. ``"surrogatepass"`` to hash
            text that holds lone surrogates.

    Returns:
        Lower-case hexadecimal digest (128 characters by default; twice ``digest_size``).

    Raises:
        UnicodeEncodeError: ``data`` cannot be encoded with ``errors``.

    Example:
        >>> hash_blake2b("hello")[:16]
        'e4cfa39a3d37be31'
        >>> hash_blake2b(b"hello") == hash_blake2b("hello")
        True
        >>> hash_blake2b("\ud800", errors="surrogatepass") != ""
        True
    """
    if isinstance(data, str):
        data = data.encode(encoding, errors)

    return hashlib.blake2b(data, digest_size=digest_size).hexdigest()


# =============================================================================
# Module Exports
# =============================================================================

__all__: list[str] = [
    "hash_blake2b",
]
