# =============================================================================
# Docstring
# =============================================================================

"""
Spooled Temporary File Module
=============================

Create a spooled temporary file, optionally seeded from a path or a file.

"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Standard Library
import os
from shutil import copyfileobj
import tempfile
from typing import IO

# =============================================================================
# Constants
# =============================================================================

#: Bytes kept in memory before the file rolls over to disk (5 MiB).
DEFAULT_MAX_SIZE: int = 5 * 1024 * 1024

#: Bytes copied per read (1 MiB).
DEFAULT_CHUNK_SIZE: int = 1024 * 1024

# =============================================================================
# Functions
# =============================================================================


def create_spooled_temporary_file(
    filepath: str | os.PathLike[str] | None = None,
    fileobj: IO[bytes] | None = None,
    *,
    max_size: int = DEFAULT_MAX_SIZE,
    tmp_dir: str | os.PathLike[str] | None = None,
    chunk_size: int = DEFAULT_CHUNK_SIZE,
) -> tempfile.SpooledTemporaryFile[bytes]:
    """
    Create a spooled temporary file optionally seeded from a path or file.

    If ``filepath`` or ``fileobj`` is given, its content is copied into the
    new file (a file object is read from its start). The returned file is
    positioned at its start; the caller closes it.

    Args:
        filepath: Optional path of a file to copy in (opened read-only).
        fileobj: Optional binary file object to copy in.
        max_size: Bytes kept in memory before rolling over to disk.
        tmp_dir: Folder for the rolled-over file (system default if None).
        chunk_size: Bytes copied per read.

    Returns:
        The spooled temporary file.

    Example:
        >>> f = create_spooled_temporary_file(max_size=1024)
        >>> f.write(b"data")
        4
        >>> f.close()

    """
    spooled_file: tempfile.SpooledTemporaryFile[bytes] = (
        tempfile.SpooledTemporaryFile(
            max_size=max_size,
            dir=None if tmp_dir is None else os.fspath(tmp_dir),
            mode="w+b",
        )
    )
    try:
        if filepath:
            with open(filepath, mode="rb") as input_file:
                copyfileobj(input_file, spooled_file, chunk_size)
        elif fileobj is not None:
            fileobj.seek(0)
            copyfileobj(fileobj, spooled_file, chunk_size)
        spooled_file.seek(0)
    except BaseException:
        spooled_file.close()
        raise
    return spooled_file


# =============================================================================
# Module Exports
# =============================================================================

__all__: list[str] = [
    "create_spooled_temporary_file",
]
