# =============================================================================
# Docstring
# =============================================================================

"""
Path Is Directory Helper
========================

Provide a thin wrapper around ``Path.is_dir``.

"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Standard Library
from pathlib import Path

# =============================================================================
# Functions
# =============================================================================


def path_is_dir(path: str | Path) -> bool:
    r"""
    Return ``True`` if ``path`` is a directory.

    ``False`` for a path that cannot be checked as well (a NUL
    character, a name too long for the file system, a folder without
    permission), as ``os.path.isdir`` does. ``Path.is_dir()`` raises
    ``OSError`` for the last two on Python 3.13 and older, so a
    string that is a document rather than a path broke the check.

    Args:
        path: The path.

    Returns:
        Whether the path is a directory.

    Examples:
        >>> path_is_dir("a\x00b")
        False
    """
    try:
        return Path(path).is_dir()
    except (OSError, ValueError):
        return False


# =============================================================================
# Module Exports
# =============================================================================

__all__: list[str] = [
    "path_is_dir",
]
