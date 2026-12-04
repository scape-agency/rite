# =============================================================================
# Docstring
# =============================================================================

"""
Path Confine Module
===================

Resolve a path and refuse it unless it lies inside one of the allowed roots.

"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Standard Library
from collections.abc import Iterable
import os
from pathlib import Path

# =============================================================================
# Functions
# =============================================================================


def path_confine(
    path: str | os.PathLike[str],
    roots: str | os.PathLike[str] | Iterable[str | os.PathLike[str]],
    *,
    allow_absolute: bool = True,
) -> Path:
    """
    Resolve ``path`` and require it to lie inside one of ``roots``.

    A relative path is taken relative to the first root; an absolute path
    must already lie inside a root (or is refused outright when
    ``allow_absolute`` is ``False``). ``..`` segments and symlinks are
    resolved before the check, so neither can lead out of a root. A root
    itself counts as inside.

    Args:
        path: The untrusted path.
        roots: One root or several.
        allow_absolute: Accept absolute paths that lie inside a root.

    Returns:
        The resolved path.

    Raises:
        ValueError: If no root is given, the path holds a NUL byte, is
            absolute while ``allow_absolute`` is ``False``, or lies outside
            every root.

    Example:
        >>> path_confine("reports/a.pdf", "/srv/media")
        PosixPath('/srv/media/reports/a.pdf')
        >>> path_confine("../etc/passwd", "/srv/media")
        Traceback (most recent call last):
        ValueError: '../etc/passwd' is outside the allowed roots

    """
    if isinstance(roots, (str, os.PathLike)):
        root_list = [roots]
    else:
        root_list = list(roots)
    if not root_list:
        raise ValueError("no root to confine the path to")

    text = os.fspath(path)
    if "\x00" in text:
        raise ValueError("the path contains a NUL byte")

    resolved_roots = [Path(root).resolve() for root in root_list]
    candidate = Path(text)
    if candidate.is_absolute():
        if not allow_absolute:
            raise ValueError(f"{text!r} is absolute")
        resolved = candidate.resolve()
    else:
        resolved = (resolved_roots[0] / candidate).resolve()

    for root in resolved_roots:
        if resolved == root or root in resolved.parents:
            return resolved
    raise ValueError(f"{text!r} is outside the allowed roots")


# =============================================================================
# Module Exports
# =============================================================================

__all__: list[str] = [
    "path_confine",
]
