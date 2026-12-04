# =============================================================================
# Docstring
# =============================================================================

"""
Hash Object Factory
===================

Create a ``hashlib`` hash object from a checked algorithm name.

Examples
--------
>>> from rite.crypto.hash import hash_new
>>> hash_new("sha256", b"hello").hexdigest()[:16]
'2cf24dba5fb0a30e'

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


def hash_new(
    algorithm: str,
    data: bytes = b"",
    *,
    usedforsecurity: bool = True,
) -> hashlib._Hash:
    """
    Return a new hash object for ``algorithm``, fed with ``data``.

    The name is checked against ``hashlib.algorithms_available`` (case
    ignored), so attributes such as ``new`` or ``file_digest`` are never
    reached. The variable-length SHAKE algorithms are refused because
    their ``hexdigest`` needs a length.

    Args:
        algorithm: A ``hashlib`` algorithm name, e.g. ``"sha256"``.
        data: Initial bytes to feed to the hash.
        usedforsecurity: ``False`` marks the hash as a non-security use
            (checksums, cache keys), which lets MD5 and SHA-1 work on
            FIPS-restricted builds.

    Returns:
        A fresh hash object.

    Raises:
        TypeError: ``algorithm`` is not a string.
        ValueError: ``algorithm`` is unknown or a SHAKE variant.

    Example:
        >>> hash_new("SHA256").name
        'sha256'
        >>> hash_new("md5", b"hello", usedforsecurity=False).hexdigest()
        '5d41402abc4b2a76b9719d911017c592'
    """
    if not isinstance(algorithm, str):
        raise TypeError(
            f"algorithm must be a string, got {type(algorithm).__name__}"
        )
    name = algorithm.lower()
    if name.startswith("shake_") or name not in hashlib.algorithms_available:
        raise ValueError(f"Unsupported hash algorithm: {algorithm!r}")
    return hashlib.new(name, data, usedforsecurity=usedforsecurity)


# =============================================================================
# Module Exports
# =============================================================================

__all__: list[str] = [
    "hash_new",
]
