# =============================================================================
# Docstring
# =============================================================================

"""
SHA3-256 Hash
=============

Compute a SHA3-256 hash.

Examples
--------
>>> from rite.crypto.hash import hash_sha3_256
>>> hash_sha3_256("hello")[:16]
'3338be694f50c5f3'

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


def hash_sha3_256(
    data: str | bytes | bytearray | memoryview,
    encoding: str = "utf-8",
    errors: str = "strict",
) -> str:
    r"""
    Compute a SHA3-256 hash.

    Args:
        data: Text or bytes-like data to hash.
        encoding: Text encoding used when ``data`` is a string.
        errors: Encoding error handler, e.g. ``"surrogatepass"`` to hash
            text that holds lone surrogates.

    Returns:
        Lower-case hexadecimal digest (64 characters).

    Raises:
        UnicodeEncodeError: ``data`` cannot be encoded with ``errors``.

    Example:
        >>> hash_sha3_256("hello")[:16]
        '3338be694f50c5f3'
        >>> hash_sha3_256(b"hello") == hash_sha3_256("hello")
        True
        >>> hash_sha3_256("\ud800", errors="surrogatepass") != ""
        True
    """
    if isinstance(data, str):
        data = data.encode(encoding, errors)

    return hashlib.sha3_256(data).hexdigest()


# =============================================================================
# Module Exports
# =============================================================================

__all__: list[str] = [
    "hash_sha3_256",
]
