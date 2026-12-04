# =============================================================================
# Docstring
# =============================================================================

"""
Folder Content Delete Module
============================

Delete everything inside a folder, keeping the folder itself.

"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Standard Library
import logging
from pathlib import Path
import shutil

# =============================================================================
# Constants
# =============================================================================

_LOG = logging.getLogger(__name__)

# =============================================================================
# Functions
# =============================================================================


def delete_contents(
    folder: str | Path,
    *,
    dry_run: bool = False,
    verbose: bool = False,
) -> list[Path]:
    """
    Delete all files and subfolders inside ``folder``.

    The folder itself is kept. Symlinks are removed, never followed. Each
    deletion is logged at INFO level when ``verbose`` is set (dry runs are
    always logged); nothing is printed.

    Args:
        folder: The folder to empty.
        dry_run: Only report what would be deleted.
        verbose: Log every deleted path.

    Returns:
        The paths deleted (or, in a dry run, that would be deleted).

    Raises:
        FileNotFoundError: If the folder does not exist.
        NotADirectoryError: If ``folder`` is not a folder.
        OSError: If an entry cannot be deleted (logged first).

    Example:
        >>> delete_contents("/tmp/cache", dry_run=True)  # doctest: +SKIP
        [PosixPath('/tmp/cache/a.txt')]

    """
    path = Path(folder)
    if not path.exists():
        raise FileNotFoundError(f"Folder does not exist: {path}")
    if not path.is_dir():
        raise NotADirectoryError(f"Not a directory: {path}")

    deleted: list[Path] = []
    for item in sorted(path.iterdir()):
        is_folder = item.is_dir() and not item.is_symlink()
        kind = "folder" if is_folder else "file"
        if dry_run:
            _LOG.info("Would delete %s: %s", kind, item)
            deleted.append(item)
            continue
        try:
            if is_folder:
                shutil.rmtree(item)
            else:
                item.unlink()
        except OSError as error:
            _LOG.error("Failed to delete %s: %s", item, error)
            raise
        if verbose:
            _LOG.info("Deleted %s: %s", kind, item)
        deleted.append(item)
    return deleted


# =============================================================================
# Module Exports
# =============================================================================

__all__: list[str] = [
    "delete_contents",
]
