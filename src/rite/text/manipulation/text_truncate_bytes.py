# =============================================================================
# Docstring
# =============================================================================

"""
Text Truncate Bytes
===================

Cut a text to a number of UTF-8 bytes without splitting a character.

"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# =============================================================================
# Functions
# =============================================================================


def text_truncate_bytes(text: str, max_bytes: int) -> str:
    """
    Return ``text`` cut to at most ``max_bytes`` UTF-8 bytes.

    A multi-byte character that does not fit whole is dropped instead of
    split, so the result is always valid UTF-8 and may be a little shorter
    than the limit (PostgreSQL identifiers: 63 bytes; cache keys).

    Args:
        text: The text.
        max_bytes: The most UTF-8 bytes; ``<= 0`` gives ``""``.

    Returns:
        The cut text.

    Raises:
        UnicodeEncodeError: When ``text`` holds a lone surrogate.

    Example:
        >>> text_truncate_bytes("héllo", 2)
        'h'
        >>> text_truncate_bytes("héllo", 3)
        'hé'
    """
    if max_bytes <= 0:
        return ""
    data = text.encode("utf-8")
    if len(data) <= max_bytes:
        return text
    return data[:max_bytes].decode("utf-8", errors="ignore")


# =============================================================================
# Module Exports
# =============================================================================

__all__: list[str] = ["text_truncate_bytes"]
