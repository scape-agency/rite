# =============================================================================
# Docstring
# =============================================================================

"""
GZIP Uncompress Module
======================

Decompress a gzip file object into a spooled temporary file, with an
optional limit on the decompressed size.

"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Standard Library
import gzip
import os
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


def uncompress_file(
    input_file: BinaryIO,
    filename: str,
    *,
    max_output_size: int | None = None,
    max_size: int = DEFAULT_MAX_SIZE,
    tmp_dir: str | os.PathLike[str] | None = None,
    chunk_size: int = DEFAULT_CHUNK_SIZE,
) -> tuple[tempfile.SpooledTemporaryFile[bytes], str]:
    """
    Decompress a gzip file and return the decompressed output.

    The input is read from its start. Only a trailing ``.gz`` is removed
    from the basename of ``filename`` (``a.gzip.tar.gz`` gives
    ``a.gzip.tar``). With ``max_output_size`` decompression stops with
    ``ValueError`` as soon as more bytes than that come out, so a gzip
    bomb cannot fill the disk.

    Args:
        input_file: Gzip-compressed binary file object.
        filename: Original filename.
        max_output_size: Largest decompressed size accepted, in bytes
            (``None``: no limit).
        max_size: Bytes of output kept in memory before spooling to disk.
        tmp_dir: Folder for the spooled file (system default if None).
        chunk_size: Bytes decompressed per read.

    Returns:
        The decompressed file (at its start) and the new basename.

    Raises:
        ValueError: If the output exceeds ``max_output_size``.
        gzip.BadGzipFile: If the input is not gzip data.

    Example:
        >>> import gzip, io
        >>> out, name = uncompress_file(io.BytesIO(gzip.compress(b"x")), "a.txt.gz")
        >>> name, out.read()
        ('a.txt', b'x')

    """
    output_file = create_spooled_temporary_file(
        max_size=max_size,
        tmp_dir=tmp_dir,
    )
    input_file.seek(0)
    total = 0
    try:
        with gzip.GzipFile(fileobj=input_file, mode="rb") as gzip_file:
            while chunk := gzip_file.read(chunk_size):
                total += len(chunk)
                if max_output_size is not None and total > max_output_size:
                    raise ValueError(
                        f"decompressed data exceeds {max_output_size} bytes",
                    )
                output_file.write(chunk)
    except BaseException:
        output_file.close()
        raise
    output_file.seek(0)
    new_basename = os.path.basename(filename).removesuffix(".gz")
    return output_file, new_basename


# =============================================================================
# Module Exports
# =============================================================================

__all__: list[str] = [
    "uncompress_file",
]
