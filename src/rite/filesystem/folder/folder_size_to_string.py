# =============================================================================
# Docstring
# =============================================================================

"""
Folder Size To String Module
============================

Format the total size of the files in a folder as a human-readable string.

"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Standard Library
from pathlib import Path

# Import | Local Modules
from rite.conversion.units.units_bytes import units_bytes_to_string

# Import | Local Modules
from .folder_list_files import folder_list_files

# =============================================================================
# Functions
# =============================================================================


def folder_size_to_string(
    path: str | Path,
    recursive: bool = True,
    *,
    precision: int = 2,
) -> str:
    """
    Return the total size of a folder's files as a human-readable string.

    Files that cannot be inspected (permissions, a race with a delete) are
    skipped.

    Args:
        path: Folder path.
        recursive: Include files in subfolders.
        precision: Decimal places for units above bytes.

    Returns:
        The size, such as ``"12.30 MB"`` or ``"0 B"``.

    Example:
        >>> folder_size_to_string("/nonexistent-but-empty")  # doctest: +SKIP
        '0 B'

    """
    total_bytes = 0
    for file_path in folder_list_files(path=path, recursive=recursive):
        try:
            total_bytes += file_path.stat().st_size
        except OSError:
            continue
    return units_bytes_to_string(
        total_bytes,
        precision=precision,
        bytes_precision=0,
    )


# =============================================================================
# Module Exports
# =============================================================================

__all__: list[str] = [
    "folder_size_to_string",
]
