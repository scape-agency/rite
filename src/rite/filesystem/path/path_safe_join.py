# =============================================================================
# Docstring
# =============================================================================

"""
Safe Path Join Module
=====================

Join untrusted path components under a base directory, refusing any
component that would climb out of it.

"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Standard Library
import os
from pathlib import PurePath
import posixpath
from typing import Any

# =============================================================================
# Constants
# =============================================================================

_OUTSIDE = "the joined path is located outside of the base path"

# =============================================================================
# Helper Functions
# =============================================================================


def _as_text(value: Any) -> str:
    """Return ``value`` as a path string, path objects in POSIX form.

    On Windows ``os.fspath(Path("/x"))`` gives a backslash path;
    ``as_posix`` keeps the forward slashes this function works with.
    """
    if isinstance(value, PurePath):
        return value.as_posix()
    if isinstance(value, os.PathLike):
        text: str = os.fspath(value)
        return text
    return str(value)


# =============================================================================
# Functions
# =============================================================================


def path_safe_join(
    base_directory_path: str | os.PathLike[str],
    *path_components: Any,
    resolve_symlinks: bool = False,
) -> str:
    """
    Join path components under a base directory, refusing traversal.

    The components are untrusted: a component that is absolute, holds a
    backslash or a NUL byte, or whose ``..`` segments climb above the base
    at any point raises ``ValueError``, whatever the base is (also ``""``
    and ``"/"``). The base keeps its form: an absolute base gives an
    absolute result, a relative base a relative one. The result ends with
    ``/`` when it is the base itself or the last component ends with ``/``.

    Args:
        base_directory_path: The trusted base directory.
        *path_components: Untrusted components (converted with ``str``).
        resolve_symlinks: Also resolve symlinks on disk and refuse a result
            whose real path leaves the real base; the real (absolute) path
            is returned then.

    Returns:
        The joined path.

    Raises:
        ValueError: If a component is unsafe or the result leaves the base.

    Example:
        >>> path_safe_join("/var/data", "uploads", "file.txt")
        '/var/data/uploads/file.txt'
        >>> path_safe_join("media", "a/b.txt")
        'media/a/b.txt'
        >>> path_safe_join("", "../etc/passwd")
        Traceback (most recent call last):
        ValueError: the joined path is located outside of the base path

    """
    base = _as_text(base_directory_path)
    if "\x00" in base:
        raise ValueError("the base path contains a NUL byte")

    parts: list[str] = []
    depth = 0
    for component in path_components:
        text = _as_text(component)
        if "\x00" in text or "\\" in text:
            raise ValueError(f"unsafe path component: {text!r}")
        if text.startswith("/"):
            raise ValueError(_OUTSIDE)
        for segment in text.split("/"):
            if segment in ("", "."):
                continue
            depth += -1 if segment == ".." else 1
            if depth < 0:
                raise ValueError(_OUTSIDE)
        parts.append(text)

    base_norm = posixpath.normpath(base) if base else ""
    if base_norm == ".":
        base_norm = ""

    if depth == 0:
        result = base_norm
        if result and not result.endswith("/"):
            result += "/"
    else:
        joined = posixpath.normpath("/".join(parts))
        result = posixpath.join(base_norm, joined) if base_norm else joined
        if parts[-1].endswith("/"):
            result += "/"

    if resolve_symlinks:
        real_base = os.path.realpath(base_norm or ".")
        real = os.path.realpath(result or ".")
        if real != real_base and not real.startswith(
            real_base.rstrip(os.sep) + os.sep
        ):
            raise ValueError(_OUTSIDE)
        return real

    return result


# =============================================================================
# Module Exports
# =============================================================================

__all__: list[str] = [
    "path_safe_join",
]
