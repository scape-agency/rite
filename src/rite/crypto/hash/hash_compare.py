# =============================================================================
# Docstring
# =============================================================================

"""
Constant-Time Compare
=====================

Compare two secrets (tokens, signatures, digests) in constant time.

Examples
--------
>>> from rite.crypto.hash import hash_compare
>>> hash_compare("secret", "secret")
True

"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Standard Library
import hmac

# =============================================================================
# Functions
# =============================================================================


def hash_compare(left: object, right: object) -> bool:
    """
    Return whether ``left`` equals ``right``, compared in constant time.

    Text is compared as UTF-8 bytes, so non-ASCII strings work (plain
    ``hmac.compare_digest`` raises on them). Fails closed: ``None``, any
    type other than ``str`` or bytes-like, and text that cannot be
    encoded (a lone surrogate) compare unequal instead of raising. Only
    the length of the values can leak through timing.

    Args:
        left: The value offered (e.g. from a request).
        right: The expected value.

    Returns:
        ``True`` only if both are text or bytes with equal bytes.

    Example:
        >>> hash_compare("secret", "secret")
        True
        >>> hash_compare("secret", b"secret")
        True
        >>> hash_compare("secret", "Secret")
        False
        >>> hash_compare(None, None)
        False
    """
    left_bytes = _as_bytes(left)
    right_bytes = _as_bytes(right)
    if left_bytes is None or right_bytes is None:
        return False
    return hmac.compare_digest(left_bytes, right_bytes)


def _as_bytes(value: object) -> bytes | None:
    """
    Return ``value`` as bytes, or ``None`` when it is not comparable.

    Args:
        value: The value to convert.

    Returns:
        The UTF-8 bytes of text, the bytes of a bytes-like value, or
        ``None`` for anything else (including unencodable text).
    """
    if isinstance(value, str):
        try:
            return value.encode("utf-8")
        except UnicodeEncodeError:
            return None
    if isinstance(value, (bytes, bytearray, memoryview)):
        return bytes(value)
    return None


# =============================================================================
# Module Exports
# =============================================================================

__all__: list[str] = [
    "hash_compare",
]
