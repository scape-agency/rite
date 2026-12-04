# =============================================================================
# Docstring
# =============================================================================

"""
BLAKE2s Hash
============

Compute a BLAKE2s hash.

Examples
--------
>>> from rite.crypto.hash import hash_blake2s
>>> hash_blake2s("hello")[:16]
'19213bacc58dee6d'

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


def hash_blake2s(
    data: str | bytes | bytearray | memoryview,
    digest_size: int = 32,
    encoding: str = "utf-8",
    errors: str = "strict",
) -> str:
    r"""
    Compute a BLAKE2s hash.

    Args:
        data: Text or bytes-like data to hash.
        digest_size: Digest size in bytes (1-32).
        encoding: Text encoding used when ``data`` is a string.
        errors: Encoding error handler, e.g. ``"surrogatepass"`` to hash
            text that holds lone surrogates.

    Returns:
        Lower-case hexadecimal digest (64 characters by default; twice ``digest_size``).

    Raises:
        UnicodeEncodeError: ``data`` cannot be encoded with ``errors``.

    Example:
        >>> hash_blake2s("hello")[:16]
        '19213bacc58dee6d'
        >>> hash_blake2s(b"hello") == hash_blake2s("hello")
        True
        >>> hash_blake2s("\ud800", errors="surrogatepass") != ""
        True
    """
    if isinstance(data, str):
        data = data.encode(encoding, errors)

    return hashlib.blake2s(data, digest_size=digest_size).hexdigest()


# =============================================================================
# Module Exports
# =============================================================================

__all__: list[str] = [
    "hash_blake2s",
]
