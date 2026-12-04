# =============================================================================
# Docstring
# =============================================================================

"""
Mimetype Match Module
=====================

Match a MIME type against an exact or wildcard pattern.

"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# =============================================================================
# Functions
# =============================================================================


def mimetype_match(mime: str | None, pattern: str | None) -> bool:
    """
    Return whether a MIME type matches a pattern.

    Parameters (``; charset=…``) are ignored and the comparison is
    case-insensitive. Supported patterns: an exact type (``image/png``),
    a wildcard subtype (``image/*``) and ``*/*``.

    Args:
        mime: The MIME type.
        pattern: The pattern.

    Returns:
        ``True`` on a match; ``False`` for empty values.

    Example:
        >>> mimetype_match("Image/PNG; q=1", "image/*")
        True
        >>> mimetype_match("text/plain", "image/*")
        False

    """
    if not mime or not pattern:
        return False
    mime = str(mime).split(";", 1)[0].strip().lower()
    pattern = str(pattern).split(";", 1)[0].strip().lower()
    if not mime:
        return False
    if pattern in (mime, "*/*", "*"):
        return True
    if pattern.endswith("/*"):
        return mime.split("/", 1)[0] == pattern[:-2]
    return False


# =============================================================================
# Module Exports
# =============================================================================

__all__: list[str] = [
    "mimetype_match",
]
