# =============================================================================
# Docstring
# =============================================================================

"""
SHA-384 Hash
============

Compute a SHA-384 hash.

Examples
--------
>>> from rite.crypto.hash import hash_sha384
>>> hash_sha384("hello")[:16]
'59e1748777448c69'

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


def hash_sha384(
    data: str | bytes | bytearray | memoryview,
    encoding: str = "utf-8",
    errors: str = "strict",
) -> str:
    r"""
    Compute a SHA-384 hash.

    Args:
        data: Text or bytes-like data to hash.
        encoding: Text encoding used when ``data`` is a string.
        errors: Encoding error handler, e.g. ``"surrogatepass"`` to hash
            text that holds lone surrogates.

    Returns:
        Lower-case hexadecimal digest (96 characters).

    Raises:
        UnicodeEncodeError: ``data`` cannot be encoded with ``errors``.

    Example:
        >>> hash_sha384("hello")[:16]
        '59e1748777448c69'
        >>> hash_sha384(b"hello") == hash_sha384("hello")
        True
        >>> hash_sha384("\ud800", errors="surrogatepass") != ""
        True
    """
    if isinstance(data, str):
        data = data.encode(encoding, errors)

    return hashlib.sha384(data).hexdigest()


# =============================================================================
# Module Exports
# =============================================================================

__all__: list[str] = [
    "hash_sha384",
]
