# =============================================================================
# Docstring
# =============================================================================

"""
HMAC
====

Compute a keyed HMAC digest with any ``hashlib`` algorithm.

Examples
--------
>>> from rite.crypto.hash import hash_hmac
>>> hash_hmac("key", "message")[:16]
'6e9ef29b75fffc5b'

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


def hash_hmac(
    key: str | bytes | bytearray,
    msg: str | bytes | bytearray | memoryview,
    algorithm: str = "sha256",
    *,
    encoding: str = "utf-8",
    errors: str = "strict",
) -> str:
    """
    Return the hexadecimal HMAC of ``msg`` under ``key``.

    An empty key is refused: a key read from an unset setting would
    otherwise let anyone forge a valid signature.

    Args:
        key: The secret key (text is encoded with ``encoding``).
        msg: The message to authenticate.
        algorithm: A ``hashlib`` algorithm name (default ``"sha256"``);
            SHAKE variants and unknown names are refused.
        encoding: Text encoding for ``key`` and ``msg`` strings.
        errors: Encoding error handler for text input.

    Returns:
        Lower-case hexadecimal HMAC digest.

    Raises:
        ValueError: ``key`` is empty or ``algorithm`` is not supported.
        TypeError: ``algorithm`` is not a string.

    Example:
        >>> hash_hmac("key", "message")
        '6e9ef29b75fffc5b7abae527d58fdadb2fe42e7219011976917343065f58ed4a'
        >>> len(hash_hmac(b"key", b"message", "sha512"))
        128
    """
    if not key:
        raise ValueError("HMAC key must not be empty")
    # Validate the name the same way as every other rite hash helper.
    name = hash_new(algorithm).name
    if isinstance(key, str):
        key = key.encode(encoding, errors)
    if isinstance(msg, str):
        msg = msg.encode(encoding, errors)
    return hmac.new(bytes(key), msg, name).hexdigest()


# =============================================================================
# Module Exports
# =============================================================================

__all__: list[str] = [
    "hash_hmac",
]
