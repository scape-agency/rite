# =============================================================================
# Docstring
# =============================================================================

"""
Process Limit Memory
====================

Cap the address space of the current process (Linux).

"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Standard Library
import os
import sys

# =============================================================================
# Functions
# =============================================================================


def process_limit_memory(memory_mb: int) -> bool:
    """
    Cap the address space at its current size plus ``memory_mb`` MiB.

    Sets the soft ``RLIMIT_AS`` of the current process (and the children
    it starts afterwards), never above the hard limit. Meant for a child
    process that runs untrusted or runaway work: allocations beyond the
    cap raise :class:`MemoryError` instead of exhausting the machine.
    Only Linux is supported: macOS does not enforce ``RLIMIT_AS``.

    Args:
        memory_mb: Extra MiB allowed on top of the current size (> 0).

    Returns:
        True when the limit was set; False on other platforms, for a
        ``memory_mb`` that is not a positive int, or when the current size
        or limit cannot be read or set.

    Example:
        >>> process_limit_memory(0)
        False
    """
    if isinstance(memory_mb, bool) or not isinstance(memory_mb, int):
        return False
    # A plain str, so type checkers do not treat Linux code as dead code.
    platform: str = sys.platform
    if memory_mb <= 0 or not platform.startswith("linux"):
        return False
    try:
        # Import | Standard Library
        import resource

        with open("/proc/self/statm", encoding="ascii") as handle:
            pages = int(handle.read().split()[0])
        limit = pages * os.sysconf("SC_PAGE_SIZE") + memory_mb * 1024 * 1024
        _soft, hard = resource.getrlimit(resource.RLIMIT_AS)
        if hard != resource.RLIM_INFINITY:
            limit = min(limit, hard)
        resource.setrlimit(resource.RLIMIT_AS, (limit, hard))
    except (ImportError, OSError, ValueError, IndexError):
        return False
    return True


# =============================================================================
# Module Exports
# =============================================================================

__all__: list[str] = ["process_limit_memory"]
