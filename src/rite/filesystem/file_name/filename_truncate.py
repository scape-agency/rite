# =============================================================================
# Docstring
# =============================================================================

"""
Filename Truncate Module
========================

Shorten a file name or path to a maximum length, keeping its extension.

"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Standard Library
import posixpath

# =============================================================================
# Functions
# =============================================================================


def filename_truncate(
    name: str,
    max_length: int,
    *,
    preserve_extension: bool = True,
) -> str:
    """
    Truncate a name to at most ``max_length`` characters.

    With ``preserve_extension`` the stem is shortened and the extension
    (the last suffix) and folder part are kept; when they alone do not fit,
    the whole name is cut.

    Args:
        name: File name or ``/``-separated path.
        max_length: The largest length allowed (0 or more).
        preserve_extension: Keep the extension.

    Returns:
        The truncated name.

    Raises:
        ValueError: If ``max_length`` is negative.

    Examples:
        >>> filename_truncate("very_long_filename.txt", 15)
        'very_long_f.txt'
        >>> filename_truncate("very_long_filename.txt", 15, preserve_extension=False)
        'very_long_filen'

    """
    if max_length < 0:
        raise ValueError("max_length must not be negative")
    if len(name) <= max_length:
        return name
    if not preserve_extension:
        return name[:max_length]
    dirname, filename = posixpath.split(name)
    root, ext = posixpath.splitext(filename)
    available = max_length - len(ext)
    if dirname:
        available -= len(dirname) + 1
    if available < 1:
        return name[:max_length]
    trimmed = f"{root[:available]}{ext}"
    return posixpath.join(dirname, trimmed) if dirname else trimmed


# =============================================================================
# Module Exports
# =============================================================================

__all__: list[str] = [
    "filename_truncate",
]
