# =============================================================================
# Docstring
# =============================================================================

"""
SHA3-512 Hash
=============

Compute a SHA3-512 hash.

Examples
--------
>>> from rite.crypto.hash import hash_sha3_512
>>> hash_sha3_512("hello")[:16]
'75d527c368f2efe8'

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


def hash_sha3_512(
    data: str | bytes | bytearray | memoryview,
    encoding: str = "utf-8",
    errors: str = "strict",
) -> str:
    r"""
    Compute a SHA3-512 hash.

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
        >>> hash_sha3_512("hello")[:16]
        '75d527c368f2efe8'
        >>> hash_sha3_512(b"hello") == hash_sha3_512("hello")
        True
        >>> hash_sha3_512("\ud800", errors="surrogatepass") != ""
        True
    """
    if isinstance(data, str):
        data = data.encode(encoding, errors)

    return hashlib.sha3_512(data).hexdigest()


# =============================================================================
# Module Exports
# =============================================================================

__all__: list[str] = [
    "hash_sha3_512",
]
