# =============================================================================
# Docstring
# =============================================================================

"""
Path Exists Helper
==================

Provide a thin wrapper around ``Path.exists``.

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


def path_exists(path: str | Path) -> bool:
    r"""
    Return ``True`` if ``path`` exists.

    ``False`` for a path that cannot be checked as well (a NUL
    character, a name too long for the file system, a folder without
    permission), as ``os.path.exists`` does. ``Path.exists()`` raises
    ``OSError`` for the last two on Python 3.13 and older, so a
    string that is a document rather than a path broke the check.

    Args:
        path: The path.

    Returns:
        Whether the path exists.

    Examples:
        >>> path_exists("a\x00b")
        False
    """
    try:
        return Path(path).exists()
    except (OSError, ValueError):
        return False


# =============================================================================
# Module Exports
# =============================================================================

__all__: list[str] = [
    "path_exists",
]
