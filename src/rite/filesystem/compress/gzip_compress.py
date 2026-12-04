# =============================================================================
# Docstring
# =============================================================================

"""
GZIP Compress Module
====================

Compress a file object with gzip into a spooled temporary file.

"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Standard Library
import gzip
import os
from shutil import copyfileobj
import tempfile
from typing import BinaryIO

# Import | Local Modules
from ..file.file_spooled import (
    create_spooled_temporary_file,
    DEFAULT_CHUNK_SIZE,
    DEFAULT_MAX_SIZE,
)

# =============================================================================
# Functions
# =============================================================================


def compress_file(
    input_file: BinaryIO,
    filename: str,
    *,
    max_size: int = DEFAULT_MAX_SIZE,
    tmp_dir: str | os.PathLike[str] | None = None,
    chunk_size: int = DEFAULT_CHUNK_SIZE,
) -> tuple[tempfile.SpooledTemporaryFile[bytes], str]:
    """
    Compress a file with gzip and return the compressed output.

    The input is read from its start. The output is a spooled temporary
    file positioned at its start.

    Args:
        input_file: Binary file object to compress.
        filename: Original filename (stored in the gzip header).
        max_size: Bytes of output kept in memory before spooling to disk.
        tmp_dir: Folder for the spooled file (system default if None).
        chunk_size: Bytes copied per read.

    Returns:
        The compressed file and the filename with ``.gz`` appended.

    Example:
        >>> import io
        >>> out, name = compress_file(io.BytesIO(b"data"), "a.txt")
        >>> name
        'a.txt.gz'

    """
    output_file = create_spooled_temporary_file(
        max_size=max_size,
        tmp_dir=tmp_dir,
    )
    input_file.seek(0)
    with gzip.GzipFile(
        filename=filename,
        fileobj=output_file,
        mode="wb",
    ) as gzip_file:
        copyfileobj(input_file, gzip_file, chunk_size)
    output_file.seek(0)
    return output_file, f"{filename}.gz"


# =============================================================================
# Module Exports
# =============================================================================

__all__: list[str] = [
    "compress_file",
]
