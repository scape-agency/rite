# =============================================================================
# Docstring
# =============================================================================

"""
Hash Parts
==========

Digest of several values with their boundaries kept.

Examples
--------
>>> from rite.crypto.hash import hash_parts
>>> hash_parts("ab", "c") == hash_parts("a", "bc")
False

"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Local Modules
from .hash_new import hash_new

# =============================================================================
# Functions
# =============================================================================


def hash_parts(
    *parts: str | bytes | bytearray | memoryview | None,
    algorithm: str = "sha256",
) -> str:
    """
    Hash ``parts`` in order, each prefixed with its byte length.

    Every part is fed to the hash as ``b"<byte length>:"`` followed by
    its bytes (text as UTF-8, ``None`` as empty), so the boundaries
    count: ``("ab", "c")``, ``("a", "bc")`` and ``("abc",)`` all differ,
    unlike plain concatenation. ``None`` and ``""`` hash the same. The
    digest is stable, so it can be stored as a fingerprint of a record's
    fields and compared later.

    Args:
        *parts: Text, bytes-like values or ``None``.
        algorithm: A ``hashlib`` algorithm name (default ``"sha256"``).

    Returns:
        Lower-case hexadecimal digest.

    Raises:
        TypeError: A part is not text, bytes-like or ``None``, or
            ``algorithm`` is not a string.
        ValueError: ``algorithm`` is not supported.

    Example:
        >>> hash_parts("ab", "c")[:16]
        '430fb1b4ac43316e'
        >>> hash_parts("x", None)[:16]
        '178af0ec716dee7f'
    """
    hasher = hash_new(algorithm, usedforsecurity=False)
    for part in parts:
        if part is None:
            data = b""
        elif isinstance(part, str):
            # surrogatepass: lone surrogates are hashed, not refused.
            data = part.encode("utf-8", "surrogatepass")
        elif isinstance(part, (bytes, bytearray, memoryview)):
            data = bytes(part)
        else:
            raise TypeError(
                f"parts must be str, bytes or None, got {type(part).__name__}"
            )
        hasher.update(f"{len(data)}:".encode("ascii"))
        hasher.update(data)
    return hasher.hexdigest()


# =============================================================================
# Module Exports
# =============================================================================

__all__: list[str] = [
    "hash_parts",
]
