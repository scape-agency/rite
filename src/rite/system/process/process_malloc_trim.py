# =============================================================================
# Docstring
# =============================================================================

"""
Process Malloc Trim
===================

Give free heap pages back to the system (glibc ``malloc_trim``).

"""

# =============================================================================
# Imports
# =============================================================================


# Import | Future
from __future__ import annotations

# Import | Standard Library
import ctypes
import ctypes.util
import sys
from typing import Any

# =============================================================================
# Constants
# =============================================================================

#: The looked-up ``malloc_trim`` (``None``: there is none), once known.
_TRIM: dict[str, Any] = {}

# =============================================================================
# Functions
# =============================================================================


def _lookup() -> Any:
    """Return glibc's ``malloc_trim``, or ``None`` where there is none."""
    # A plain str, so type checkers do not treat Linux code as dead code.
    platform: str = sys.platform
    if not platform.startswith("linux"):
        return None
    try:
        libc = ctypes.CDLL(ctypes.util.find_library("c") or "libc.so.6")
        trim = libc.malloc_trim
    except (OSError, AttributeError):
        return None
    trim.argtypes = [ctypes.c_size_t]
    trim.restype = ctypes.c_int
    return trim


def process_malloc_trim() -> bool:
    """
    Return the allocator's free memory to the system, where possible.

    glibc keeps freed heap blocks in per-thread arenas for reuse, so
    a long-running worker's resident size stays at its peak after a
    big job. ``malloc_trim(0)`` hands the free pages back. The libc
    function is looked up once; on other platforms and C libraries
    (macOS, musl) this does nothing. Never raises. Run
    ``gc.collect()`` first to free unreachable Python objects.

    Returns:
        ``True`` when ``malloc_trim`` was there and ran, ``False``
        otherwise.

    Examples:
        >>> isinstance(process_malloc_trim(), bool)
        True
    """
    if "function" not in _TRIM:
        _TRIM["function"] = _lookup()
    trim = _TRIM["function"]
    if trim is None:
        return False
    try:
        trim(0)
    except Exception:  # pylint: disable=broad-exception-caught
        return False
    return True


# =============================================================================
# Exports
# =============================================================================

__all__: list[str] = ["process_malloc_trim"]
