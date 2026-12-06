# =============================================================================
# Docstring
# =============================================================================

"""
Filesystem Module
=================

Provides core filesystem operations for paths, files, folders, file names,
extensions, MIME types and compression.

Canonical functions are organized by domain:

- **Path:** path_clean, path_confine, path_exists, path_is_dir,
  path_is_file, path_leaf, path_relative_clean, path_safe_join, path_secure
- **File:** file_read_bytes, file_read_text, file_write_bytes,
  file_write_text, copy_file, copy_files, delete_file, move_file,
  rename_file, file_handle_size, file_size_to_string,
  create_spooled_temporary_file
- **File name:** filename_sanitize, filename_truncate, filename_unique,
  filename_date_regex, filename_to_datestring, filename_to_date
- **Folder:** create_directory, delete_contents, folder_ensure_exists,
  folder_list_files, folder_size_to_string, get_folder_size, list_folders
- **Extension:** extension_construct, extension_normalize,
  extension_validate, EXTENSION_REGEX
- **MIME type:** mimetype_guess, mimetype_match, mimetype_sniff,
  mimetype_verify, read_head_bytes, validate_mimetype
- **Compress:** compress_file, uncompress_file, GzipStream,
  zlib_inflate_bounded, zip_read_member, zip_read_all, ZipReadError

Example:
    >>> from rite.filesystem import path_leaf
    >>> path_leaf("/path/to/file.txt")
    'file.txt'

"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Local Modules
from .compress import (
    compress_file,
    GzipStream,
    uncompress_file,
    zip_read_all,
    zip_read_member,
    ZipReadError,
    zlib_inflate_bounded,
)
from .file import (
    copy_file,
    copy_files,
    create_spooled_temporary_file,
    delete_file,
    file_age_seconds,
    file_handle_size,
    file_read_bytes,
    file_read_text,
    file_size_to_string,
    file_write_bytes,
    file_write_text,
    move_file,
    rename_file,
)
from .file_extension import (
    extension_construct,
    extension_normalize,
    EXTENSION_REGEX,
    extension_validate,
)
from .file_name import (
    DATE_DIRECTIVES,
    filename_date_regex,
    filename_random,
    filename_sanitize,
    filename_to_date,
    filename_to_datestring,
    filename_truncate,
    filename_unique,
)
from .folder import (
    create_directory,
    delete_contents,
    folder_ensure_exists,
    folder_list_files,
    folder_size_to_string,
    get_folder_size,
    list_folders,
)
from .mimetype import (
    HEIF_BRANDS,
    mimetype_guess,
    mimetype_match,
    mimetype_sniff,
    mimetype_verify,
    MimeValidationError,
    read_head_bytes,
    validate_mimetype,
)
from .path import (
    path_clean,
    path_confine,
    path_exists,
    path_is_dir,
    path_is_file,
    path_leaf,
    path_relative_clean,
    path_safe_join,
    path_secure,
)

# =============================================================================
# Module Exports
# =============================================================================

__all__: list[str] = [
    "DATE_DIRECTIVES",
    "EXTENSION_REGEX",
    "GzipStream",
    "HEIF_BRANDS",
    "MimeValidationError",
    "ZipReadError",
    "compress_file",
    "copy_file",
    "copy_files",
    "create_directory",
    "create_spooled_temporary_file",
    "delete_contents",
    "delete_file",
    "extension_construct",
    "extension_normalize",
    "extension_validate",
    "file_handle_size",
    "file_read_bytes",
    "file_read_text",
    "file_size_to_string",
    "file_write_bytes",
    "file_write_text",
    "filename_date_regex",
    "filename_random",
    "filename_sanitize",
    "filename_to_date",
    "filename_to_datestring",
    "filename_truncate",
    "filename_unique",
    "folder_ensure_exists",
    "folder_list_files",
    "folder_size_to_string",
    "get_folder_size",
    "list_folders",
    "mimetype_guess",
    "mimetype_match",
    "mimetype_sniff",
    "mimetype_verify",
    "move_file",
    "path_clean",
    "path_confine",
    "path_exists",
    "path_is_dir",
    "path_is_file",
    "path_leaf",
    "path_relative_clean",
    "path_safe_join",
    "path_secure",
    "read_head_bytes",
    "rename_file",
    "uncompress_file",
    "validate_mimetype",
    "zip_read_all",
    "zip_read_member",
    "zlib_inflate_bounded",
    "file_age_seconds",
]
