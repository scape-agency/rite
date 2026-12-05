# =============================================================================
# Docstring
# =============================================================================

"""
Compression Helpers
===================

Gzip, zlib and zip helpers with size limits.

"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Local Modules
from .gzip_compress import compress_file
from .gzip_stream import GzipStream
from .gzip_uncompress import uncompress_file
from .zip_read_all import zip_read_all
from .zip_read_error import ZipReadError, ZipReadReason
from .zip_read_member import zip_read_member
from .zlib_inflate_bounded import zlib_inflate_bounded

# =============================================================================
# Module Exports
# =============================================================================

__all__: list[str] = [
    "GzipStream",
    "ZipReadError",
    "ZipReadReason",
    "compress_file",
    "uncompress_file",
    "zip_read_all",
    "zip_read_member",
    "zlib_inflate_bounded",
]
