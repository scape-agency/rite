# =============================================================================
# Docstring
# =============================================================================

"""
Hash File
=========

Digest of a file's contents, read in chunks.

Examples
--------
>>> from rite.crypto.hash import hash_file
>>> import io
>>> hash_file(io.BytesIO(b"hello"))[:16]
'2cf24dba5fb0a30e'

"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Standard Library
import os
from typing import BinaryIO

# Import | Local Modules
from .hash_new import hash_new

# =============================================================================
# Functions
# =============================================================================


def hash_file(
    source: str | os.PathLike[str] | BinaryIO,
    algorithm: str = "sha256",
    *,
    chunk_size: int = 1024 * 1024,
) -> str:
    """
    Return the hexadecimal digest of a file, streamed in chunks.

    The file is never loaded whole, so large files are fine. A path is
    opened and closed here; an open binary file object is read from its
    current position to the end and left open.

    Args:
        source: A path, or a file object opened in binary mode.
        algorithm: A ``hashlib`` algorithm name (default ``"sha256"``).
            The hash is a checksum (``usedforsecurity=False``), so
            ``"md5"`` and ``"sha1"`` also work on FIPS builds.
        chunk_size: Bytes read per step; must be positive.

    Returns:
        Lower-case hexadecimal digest.

    Raises:
        ValueError: ``chunk_size`` is not positive or ``algorithm`` is
            not supported.
        TypeError: ``algorithm`` is not a string, or ``source`` is a
            text-mode file.
        OSError: The path cannot be opened or read.

    Example:
        >>> import io
        >>> hash_file(io.BytesIO(b"hello"), "md5")
        '5d41402abc4b2a76b9719d911017c592'
    """
    # ``read(0)`` returns b"" at once, which would end the loop and give
    # the digest of an empty file.
    if chunk_size < 1:
        raise ValueError(f"chunk_size must be positive, got {chunk_size}")
    hasher = hash_new(algorithm, usedforsecurity=False)
    if isinstance(source, (str, os.PathLike)):
        with open(source, "rb") as handle:
            for chunk in iter(lambda: handle.read(chunk_size), b""):
                hasher.update(chunk)
    else:
        for chunk in iter(lambda: source.read(chunk_size), b""):
            if not isinstance(chunk, (bytes, bytearray)):
                raise TypeError("source must be opened in binary mode")
            hasher.update(chunk)
    return hasher.hexdigest()


# =============================================================================
# Module Exports
# =============================================================================

__all__: list[str] = [
    "hash_file",
]
