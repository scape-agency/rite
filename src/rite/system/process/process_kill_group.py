# =============================================================================
# Docstring
# =============================================================================

"""
Process Kill Group
==================

Kill a child process and everything it started, and reap it.

"""

# =============================================================================
# Imports
# =============================================================================


# Import | Future
from __future__ import annotations

# Import | Standard Library
import os
import signal
import subprocess
from typing import Any

# =============================================================================
# Functions
# =============================================================================


def process_kill_group(
    proc: subprocess.Popen[Any],
    *,
    wait: bool = True,
) -> None:
    """
    Kill ``proc``'s process group with ``SIGKILL``, then reap it.

    For a child started with ``start_new_session=True`` (or
    ``process_group=0``), whose process group id is its pid: the
    whole group goes, so the grandchildren a tool spawned (a shell, a
    renderer's helpers) do not linger after a timeout. When the group
    cannot be signalled (no such group) only ``proc`` is killed; on
    Windows, which has no process groups, ``proc.kill()``
    (``TerminateProcess``) is used, so its children are not killed. A
    child that was already reaped is not signalled at all, as its pid
    may have been reused. ``wait`` reaps the child, so it does not stay
    a zombie.

    Args:
        proc: The child process.
        wait: Wait for the child to exit after the signal.

    Examples:
        >>> import subprocess, sys
        >>> child = subprocess.Popen(
        ...     [sys.executable, "-c", "import time; time.sleep(60)"],
        ...     start_new_session=True,
        ... )
        >>> process_kill_group(child)
        >>> child.returncode is not None
        True
    """
    if proc.returncode is None:
        # Windows has no process groups (no os.killpg, no SIGKILL).
        killpg = getattr(os, "killpg", None)
        if killpg is None:
            proc.kill()
        else:
            try:
                killpg(proc.pid, signal.SIGKILL)
            except OSError:
                proc.kill()
    if wait:
        proc.wait()


# =============================================================================
# Exports
# =============================================================================

__all__: list[str] = ["process_kill_group"]
