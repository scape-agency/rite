# =============================================================================
# Docstring
# =============================================================================

"""
Process Module
==============

Process and subprocess management.

This submodule provides utilities for executing system commands
and managing subprocess operations.

Examples
--------
>>> from rite.system.process import process_run
>>> code, out, err = process_run(["ls"], Path.cwd())

"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Local Modules
from .process_call import process_call
from .process_cgroup_bytes import process_cgroup_bytes
from .process_check_output import process_check_output
from .process_kill_group import process_kill_group
from .process_limit_memory import process_limit_memory
from .process_malloc_trim import process_malloc_trim
from .process_prlimit_command import process_prlimit_command
from .process_rss_mb import process_rss_mb
from .process_run import process_run

# =============================================================================
# Exports
# =============================================================================

__all__: list[str] = [
    "process_call",
    "process_cgroup_bytes",
    "process_check_output",
    "process_kill_group",
    "process_limit_memory",
    "process_malloc_trim",
    "process_prlimit_command",
    "process_rss_mb",
    "process_run",
]
