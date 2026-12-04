# =============================================================================
# Docstring
# =============================================================================

"""
Hash Slug
=========

A stable short id from a text: a prefix and hex digits of its hash.

"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Standard Library
import hashlib
import unicodedata

# =============================================================================
# Functions
# =============================================================================


def hash_slug(
    text: str,
    prefix: str = "",
    *,
    length: int = 8,
    algorithm: str = "sha1",
    fold: bool = True,
) -> str:
    """
    Return ``prefix`` and ``length`` hex digits of a hash of ``text``.

    With ``fold`` (the default) the text is stripped, NFC-normalised and
    case-folded first, so ``"Café "`` and ``"CAFÉ"`` give the same id.
    Blank text gives ``""``. The hash is a fingerprint (an index key, an
    anchor id), not a security measure.

    Args:
        text: The text to fingerprint.
        prefix: Put before the digits.
        length: How many hex digits (at most the digest's length).
        algorithm: A ``hashlib`` algorithm name (``"sha1"``, ``"md5"``).
        fold: Strip, normalise and case-fold the text first.

    Returns:
        The id, or ``""`` for blank text.

    Raises:
        ValueError: When ``length`` is not positive or ``algorithm`` is
            unknown.

    Example:
        >>> hash_slug("Hello", "h-")
        'h-aaf4c61d'
        >>> hash_slug("   ")
        ''
        >>> hash_slug("hello", length=32, algorithm="md5", fold=False)
        '5d41402abc4b2a76b9719d911017c592'
    """
    if length <= 0:
        raise ValueError(f"length must be positive, not {length}")
    if not text.strip():
        return ""
    key = (
        unicodedata.normalize("NFC", text.strip()).casefold() if fold else text
    )
    digest = hashlib.new(
        algorithm,
        key.encode("utf-8", "surrogatepass"),
        usedforsecurity=False,
    )
    if not digest.digest_size:
        raise ValueError(f"{algorithm} has no fixed digest size")
    return prefix + digest.hexdigest()[:length]


# =============================================================================
# Module Exports
# =============================================================================

__all__: list[str] = ["hash_slug"]
