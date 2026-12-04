# =============================================================================
# Docstring
# =============================================================================

"""
Hash Verify
===========

Check data against a stored hexadecimal digest in constant time.

Examples
--------
>>> from rite.crypto.hash import hash_sha256, hash_verify
>>> hash_verify("token", hash_sha256("token"))
True

"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Standard Library
import hmac

# Import | Local Modules
from .hash_new import hash_new

# =============================================================================
# Functions
# =============================================================================


def hash_verify(
    data: object,
    expected: object,
    algorithm: str = "sha256",
    *,
    encoding: str = "utf-8",
    errors: str = "strict",
) -> bool:
    r"""
    Return whether the ``algorithm`` digest of ``data`` is ``expected``.

    The stored digest may be upper or lower case and carry surrounding
    whitespace (a trailing newline from a file); ASCII bytes are
    accepted. Fails closed: ``None`` or any other type for ``data`` or
    ``expected``, an empty ``expected``, and text that cannot be encoded
    all return ``False``. The comparison runs in constant time.

    Args:
        data: The plaintext (text or bytes-like) to check.
        expected: The stored hexadecimal digest.
        algorithm: The ``hashlib`` algorithm used for the stored digest.
        encoding: Text encoding for ``data``.
        errors: Encoding error handler for ``data``.

    Returns:
        ``True`` if the digests match, ``False`` otherwise.

    Raises:
        ValueError: ``algorithm`` is not supported.
        TypeError: ``algorithm`` is not a string.

    Example:
        >>> digest = (
        ...     "2cf24dba5fb0a30e26e83b2ac5b9e29e"
        ...     "1b161e5c1fa7425e73043362938b9824"
        ... )
        >>> hash_verify("hello", digest)
        True
        >>> hash_verify("hello", digest.upper() + "\n")
        True
        >>> hash_verify("hello", None)
        False
    """
    hasher = hash_new(algorithm)
    if isinstance(expected, (bytes, bytearray)):
        try:
            expected = bytes(expected).decode("ascii")
        except UnicodeDecodeError:
            return False
    if not isinstance(expected, str) or not expected.strip():
        return False
    if isinstance(data, str):
        try:
            data = data.encode(encoding, errors)
        except UnicodeEncodeError:
            return False
    if not isinstance(data, (bytes, bytearray, memoryview)):
        return False
    hasher.update(data)
    try:
        wanted = expected.strip().lower().encode("ascii")
    except UnicodeEncodeError:
        return False
    return hmac.compare_digest(hasher.hexdigest().encode("ascii"), wanted)


# =============================================================================
# Module Exports
# =============================================================================

__all__: list[str] = [
    "hash_verify",
]
