# =============================================================================
# Docstring
# =============================================================================

"""
File Age Seconds
================

The seconds since a file was last modified.

"""

# =============================================================================
# Imports
# =============================================================================


# Import | Future
from __future__ import annotations

# Import | Standard Library
import os
import time

# =============================================================================
# Functions
# =============================================================================


def file_age_seconds(path: str | os.PathLike[str]) -> float | None:
    """
    Return the seconds since ``path`` was last modified.

    One ``stat`` call, so there is no window between an ``exists()``
    check and the ``stat`` in which the file can go. A modification
    time in the future (clock skew, a copied file) gives ``0.0``, so
    a cache stays fresh rather than looking older than it is.
    Symbolic links are followed.

    Args:
        path: The file (or folder).

    Returns:
        The age in seconds, or ``None`` when the path cannot be read
        (missing, no permission, a NUL character or a name too long).

    Examples:
        >>> file_age_seconds("/no/such/file") is None
        True
    """
    try:
        modified = os.stat(path).st_mtime
    except (OSError, ValueError):
        return None
    return max(0.0, time.time() - modified)


# =============================================================================
# Exports
# =============================================================================

__all__: list[str] = ["file_age_seconds"]
