# =============================================================================
# Docstring
# =============================================================================

"""
SHA-1 Hash
==========

Compute a SHA-1 hash (checksums only, not security).

Examples
--------
>>> from rite.crypto.hash import hash_sha1
>>> hash_sha1("hello")
'aaf4c61ddcc5e8a2dabede0f3b482cd9aea9434d'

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


def hash_sha1(
    data: str | bytes | bytearray | memoryview,
    encoding: str = "utf-8",
    errors: str = "strict",
) -> str:
    r"""
    Compute a SHA-1 hash (checksums only, not security).

    Args:
        data: Text or bytes-like data to hash.
        encoding: Text encoding used when ``data`` is a string.
        errors: Encoding error handler, e.g. ``"surrogatepass"`` to hash
            text that holds lone surrogates.

    Returns:
        Lower-case hexadecimal digest (40 characters).

    Raises:
        UnicodeEncodeError: ``data`` cannot be encoded with ``errors``.

    Warning:
        SHA-1 is broken for security use. The hash is created with
        ``usedforsecurity=False`` so it also works on FIPS builds;
        use it only for checksums, slugs and cache keys.

    Example:
        >>> hash_sha1("hello")
        'aaf4c61ddcc5e8a2dabede0f3b482cd9aea9434d'
        >>> hash_sha1(b"hello") == hash_sha1("hello")
        True
        >>> hash_sha1("\ud800", errors="surrogatepass") != ""
        True
    """
    if isinstance(data, str):
        data = data.encode(encoding, errors)

    return hashlib.sha1(data, usedforsecurity=False).hexdigest()


# =============================================================================
# Module Exports
# =============================================================================

__all__: list[str] = [
    "hash_sha1",
]
