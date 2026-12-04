# =============================================================================
# Docstring
# =============================================================================

"""
MD5 Hash
========

Compute an MD5 hash (checksums only, not security).

Examples
--------
>>> from rite.crypto.hash import hash_md5
>>> hash_md5("hello")
'5d41402abc4b2a76b9719d911017c592'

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


def hash_md5(
    data: str | bytes | bytearray | memoryview,
    encoding: str = "utf-8",
    errors: str = "strict",
) -> str:
    r"""
    Compute an MD5 hash (checksums only, not security).

    Args:
        data: Text or bytes-like data to hash.
        encoding: Text encoding used when ``data`` is a string.
        errors: Encoding error handler, e.g. ``"surrogatepass"`` to hash
            text that holds lone surrogates.

    Returns:
        Lower-case hexadecimal digest (32 characters).

    Raises:
        UnicodeEncodeError: ``data`` cannot be encoded with ``errors``.

    Warning:
        MD5 is broken for security use. The hash is created with
        ``usedforsecurity=False`` so it also works on FIPS builds;
        use it only for checksums and cache keys.

    Example:
        >>> hash_md5("hello")
        '5d41402abc4b2a76b9719d911017c592'
        >>> hash_md5(b"hello") == hash_md5("hello")
        True
        >>> hash_md5("\ud800", errors="surrogatepass") != ""
        True
    """
    if isinstance(data, str):
        data = data.encode(encoding, errors)

    return hashlib.md5(data, usedforsecurity=False).hexdigest()


# =============================================================================
# Module Exports
# =============================================================================

__all__: list[str] = [
    "hash_md5",
]
