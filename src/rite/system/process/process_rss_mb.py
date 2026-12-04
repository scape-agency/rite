# =============================================================================
# Docstring
# =============================================================================

"""
Process RSS
===========

Resident memory of a process, in MiB.

"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Standard Library
from pathlib import Path
import sys

# =============================================================================
# Constants
# =============================================================================

_PROC_SELF_STATUS = Path("/proc/self/status")
_MIB = 1024 * 1024

# =============================================================================
# Functions
# =============================================================================


def process_rss_mb(status_path: str | Path | None = None) -> int | None:
    """
    Return the resident memory (RSS) of a process in whole MiB.

    Reads ``VmRSS`` from a Linux ``/proc/<pid>/status`` file. Without
    ``status_path`` this is the current process: ``/proc/self/status``,
    else (macOS, BSD) the *peak* RSS from :func:`resource.getrusage`,
    whose ``ru_maxrss`` is in bytes on macOS and in KiB elsewhere. With an
    explicit ``status_path`` (another process) there is no fallback.

    Args:
        status_path: A ``/proc/<pid>/status`` file; ``None`` for this
            process.

    Returns:
        RSS in MiB (rounded down), or ``None`` when it cannot be read: a
        missing or malformed status file, a kernel thread without
        ``VmRSS``, or a platform without :mod:`resource` (Windows).

    Example:
        >>> process_rss_mb() is None or process_rss_mb() >= 0
        True
    """
    path = _PROC_SELF_STATUS if status_path is None else Path(status_path)
    kib = _read_vmrss_kib(path)
    if kib is not None:
        return kib // 1024
    if status_path is not None:
        return None
    try:
        # Import | Standard Library
        import resource
    except ImportError:  # Windows
        return None
    peak = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    # A plain str, so type checkers do not treat the branch as dead code.
    platform: str = sys.platform
    if platform == "darwin":
        return int(peak // _MIB)
    return int(peak // 1024)


def _read_vmrss_kib(path: Path) -> int | None:
    """``VmRSS`` of a status file in KiB, or ``None``."""
    try:
        text = path.read_text(encoding="ascii", errors="replace")
    except OSError:
        return None
    for line in text.splitlines():
        if line.startswith("VmRSS:"):
            fields = line.split()
            if (
                len(fields) >= 2
                and fields[1].isascii()
                and fields[1].isdigit()
            ):
                return int(fields[1])
            return None
    return None


# =============================================================================
# Module Exports
# =============================================================================

__all__: list[str] = ["process_rss_mb"]
