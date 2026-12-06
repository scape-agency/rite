# =============================================================================
# Docstring
# =============================================================================

"""
File Helpers
============

File-level helpers for the filesystem package.

"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Local Modules
from .file_age_seconds import file_age_seconds
from .file_copy import copy_file
from .file_copy_multiple import copy_files
from .file_delete import delete_file
from .file_handle_size import file_handle_size
from .file_move import move_file
from .file_read_bytes import file_read_bytes
from .file_read_text import file_read_text
from .file_rename import rename_file
from .file_size_to_string import file_size_to_string
from .file_spooled import create_spooled_temporary_file
from .file_write_bytes import file_write_bytes
from .file_write_text import file_write_text

# =============================================================================
# Module Exports
# =============================================================================

__all__: list[str] = [
    "copy_file",
    "copy_files",
    "create_spooled_temporary_file",
    "delete_file",
    "file_handle_size",
    "file_read_bytes",
    "file_read_text",
    "file_size_to_string",
    "file_write_bytes",
    "file_write_text",
    "move_file",
    "rename_file",
    "file_age_seconds",
]
