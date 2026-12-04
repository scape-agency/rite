# =============================================================================
# Docstring
# =============================================================================

"""
Folder Helpers
==============

Folder creation, listing, sizing and cleaning helpers.

"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Local Modules
from .folder_content_delete import delete_contents
from .folder_create import create_directory
from .folder_ensure_exists import folder_ensure_exists
from .folder_list_files import folder_list_files
from .folder_list_folders import list_folders
from .folder_size_get import get_folder_size
from .folder_size_to_string import folder_size_to_string

# =============================================================================
# Module Exports
# =============================================================================

__all__: list[str] = [
    "create_directory",
    "delete_contents",
    "folder_ensure_exists",
    "folder_list_files",
    "folder_size_to_string",
    "get_folder_size",
    "list_folders",
]
