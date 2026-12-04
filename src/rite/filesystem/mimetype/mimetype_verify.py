# =============================================================================
# Docstring
# =============================================================================

"""
Mimetype Verify Module
======================

Check a file name's MIME type (guessed from its extension) against a list.

"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Standard Library
from collections.abc import Iterable
import mimetypes

# Import | Local Modules
from .mimetype_match import mimetype_match

# =============================================================================
# Functions
# =============================================================================


def mimetype_verify(
    filename: str,
    allowed_types: Iterable[str],
) -> bool:
    """
    Return whether the MIME type guessed from ``filename`` is allowed.

    The type comes from the extension only (use
    :func:`rite.filesystem.mimetype.validate_mimetype` to check content).
    Patterns may be exact (``image/png``) or wildcards (``image/*``),
    compared case-insensitively.

    Args:
        filename: A file name or path.
        allowed_types: Allowed MIME types or patterns (list, tuple, set …).

    Returns:
        ``True`` if the guessed type matches a pattern; ``False`` otherwise,
        also when no type can be guessed.

    Raises:
        ValueError: If ``allowed_types`` is a string or holds a non-string.

    Example:
        >>> mimetype_verify("photo.JPG", ("image/*",))
        True
        >>> mimetype_verify("script.exe", ["image/png"])
        False

    """
    if isinstance(allowed_types, (str, bytes)):
        raise ValueError("'allowed_types' must be a collection of strings.")
    patterns = list(allowed_types)
    if not all(isinstance(item, str) for item in patterns):
        raise ValueError("'allowed_types' must be a collection of strings.")

    mime_type, _ = mimetypes.guess_type(filename)
    if mime_type is None:
        return False
    return any(mimetype_match(mime_type, pattern) for pattern in patterns)


# =============================================================================
# Module Exports
# =============================================================================

__all__: list[str] = [
    "mimetype_verify",
]
