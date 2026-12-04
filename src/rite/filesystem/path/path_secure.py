# =============================================================================
# Docstring
# =============================================================================

"""
Path Security Module
====================

Map an untrusted path to a path inside a base directory.

"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Standard Library
import os
from pathlib import Path
import re

# =============================================================================
# Constants
# =============================================================================

_DRIVE = re.compile(r"[A-Za-z]:")

# =============================================================================
# Functions
# =============================================================================


def path_secure(
    base_path: str | os.PathLike[str],
    user_path: str | os.PathLike[str],
) -> str:
    """
    Map an untrusted path into the base directory, keeping subfolders.

    The user path is cleaned instead of refused: backslashes count as
    separators, a leading ``/`` or drive letter is dropped, and ``..``
    never climbs above the base (``../../etc/passwd`` becomes
    ``<base>/etc/passwd``). The result is resolved; a symlink inside the
    base that points outside it raises ``ValueError``. Use
    :func:`rite.filesystem.path.path_confine` to refuse such paths instead.

    Args:
        base_path: The trusted base directory.
        user_path: The untrusted path.

    Returns:
        The resolved absolute path inside the base.

    Raises:
        ValueError: If the user path holds a NUL byte, or a symlink leads
            out of the base.

    Example:
        >>> path_secure("/var/data", "../../etc/passwd")
        '/var/data/etc/passwd'
        >>> path_secure("/var/data", "a/../b.txt")
        '/var/data/b.txt'

    """
    text = os.fspath(user_path)
    if "\x00" in text:
        raise ValueError("the user path contains a NUL byte")

    base = Path(base_path).resolve()
    stack: list[str] = []
    for segment in text.replace("\\", "/").split("/"):
        if segment in ("", "."):
            continue
        if segment == "..":
            if stack:
                stack.pop()
            continue
        stack.append(segment)
    if stack and _DRIVE.fullmatch(stack[0]):
        stack.pop(0)

    resolved = base.joinpath(*stack).resolve()
    if resolved != base and base not in resolved.parents:
        raise ValueError(f"{text!r} leads outside of the base path")
    return str(resolved)


# =============================================================================
# Module Exports
# =============================================================================

__all__: list[str] = [
    "path_secure",
]
