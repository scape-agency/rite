# =============================================================================
# Docstring
# =============================================================================

"""
Process Cgroup Bytes
====================

Read a byte count from the cgroup filesystem (container memory).

"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Standard Library
from pathlib import Path

# =============================================================================
# Constants
# =============================================================================

_CGROUP_ROOT = Path("/sys/fs/cgroup")

# =============================================================================
# Functions
# =============================================================================


def process_cgroup_bytes(
    *names: str, root: str | Path | None = None
) -> int | None:
    """
    Return the number in the first readable cgroup file of ``names``.

    Typical names: ``"memory.current"`` / ``"memory.max"`` (cgroup v2),
    ``"memory/memory.usage_in_bytes"`` / ``"memory/memory.limit_in_bytes"``
    (cgroup v1). A file holding ``max`` (no limit), a missing file or a
    sandbox that hides the cgroup moves on to the next name. Names are
    relative to ``root``; absolute names and ``..`` parts are refused, so
    a name read from configuration cannot leave the cgroup tree.

    Args:
        *names: Files to try, in order, relative to ``root``.
        root: The cgroup mount; defaults to ``/sys/fs/cgroup``.

    Returns:
        The first whole number found, or ``None``. A cgroup v1 "no limit"
        is a huge number (about 2**63); callers compare it themselves.

    Raises:
        ValueError: If a name is absolute or contains ``..``.

    Example:
        >>> process_cgroup_bytes("memory.max", root="/nonexistent") is None
        True
    """
    base = _CGROUP_ROOT if root is None else Path(root)
    for name in names:
        part = Path(name)
        # root/drive too: on Windows "/etc" has a root but no drive, so
        # is_absolute() is False for it
        if part.is_absolute() or part.root or part.drive or ".." in part.parts:
            raise ValueError(f"cgroup file name must be relative: {name!r}")
    for name in names:
        try:
            text = (base / name).read_text(encoding="ascii").strip()
        except (OSError, UnicodeDecodeError):
            continue
        if text.isascii() and text.isdigit():
            return int(text)
    return None


# =============================================================================
# Module Exports
# =============================================================================

__all__: list[str] = ["process_cgroup_bytes"]
