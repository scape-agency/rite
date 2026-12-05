# =============================================================================
# Docstring
# =============================================================================

"""
Process Prlimit Command
=======================

Put a command behind ``prlimit`` (util-linux) to cap its resources.

"""

# =============================================================================
# Imports
# =============================================================================


# Import | Future
from __future__ import annotations

# Import | Standard Library
from collections.abc import Sequence
import math
import shutil
import sys

# =============================================================================
# Functions
# =============================================================================


def _limit(name: str, value: float | None) -> list[str]:
    """Return the ``--name=value`` option, or ``[]`` for ``None``."""
    if value is None:
        return []
    if (
        isinstance(value, bool)
        or not isinstance(value, (int, float))
        or not math.isfinite(value)
        or value <= 0
    ):
        raise ValueError(f"{name} must be a positive number, not {value!r}")
    return [f"--{name}={math.ceil(value)}"]


def process_prlimit_command(
    cmd: Sequence[str],
    *,
    cpu_seconds: float | None = None,
    file_bytes: int | None = None,
    memory_bytes: int | None = None,
) -> list[str]:
    """
    Return ``cmd`` behind ``prlimit`` with the given limits.

    On Linux with ``prlimit`` on the ``PATH`` the command becomes
    ``prlimit --cpu=… --fsize=… --as=… -- cmd…``, so the program
    (and what it starts) is killed after ``cpu_seconds`` of CPU time,
    cannot write a file larger than ``file_bytes`` and cannot map
    more than ``memory_bytes`` of address space. Elsewhere, without
    ``prlimit`` or without any limit, ``cmd`` comes back as a new
    list, unchanged: the limits are a safety net, not a guarantee.
    Fractions are rounded up.

    Args:
        cmd: The command and its arguments.
        cpu_seconds: CPU time limit (``RLIMIT_CPU``).
        file_bytes: Largest file the process may write
            (``RLIMIT_FSIZE``).
        memory_bytes: Address space limit (``RLIMIT_AS``).

    Returns:
        The command to run.

    Raises:
        ValueError: When a limit is not a positive finite number.

    Examples:
        >>> process_prlimit_command(["true"])
        ['true']
    """
    limits = [
        *_limit("cpu", cpu_seconds),
        *_limit("fsize", file_bytes),
        *_limit("as", memory_bytes),
    ]
    # A plain str, so type checkers do not treat Linux code as dead code.
    platform: str = sys.platform
    if not limits or not platform.startswith("linux"):
        return list(cmd)
    prlimit = shutil.which("prlimit")
    if prlimit is None:
        return list(cmd)
    return [prlimit, *limits, "--", *cmd]


# =============================================================================
# Exports
# =============================================================================

__all__: list[str] = ["process_prlimit_command"]
