# =============================================================================
# Docstring
# =============================================================================

"""
System Module
=============

System-level operations and utilities.

This module provides comprehensive utilities for system operations
including process management, environment variables, platform detection,
path operations, and shell command handling.

Submodules
----------
- process: Process and subprocess management
- environment: Environment variable operations
- platform: Platform and OS detection
- path: Path operations and queries
- shell: Shell command utilities

Examples
--------
>>> from rite.system import process_run, env_get, platform_name
>>> code, out, err = process_run(["ls"], Path.cwd())
>>> home = env_get("HOME")
>>> os_name = platform_name()

"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Local Modules
from .environment import (
    env_bool,
    env_delete,
    env_get,
    env_int,
    env_json,
    env_list,
    env_read_dotenv,
    env_set,
    env_split,
)
from .path import path_absolute, path_join
from .platform import (
    platform_architecture,
    platform_is_linux,
    platform_is_macos,
    platform_is_windows,
    platform_name,
    platform_python_version,
)
from .process import (
    process_call,
    process_cgroup_bytes,
    process_check_output,
    process_kill_group,
    process_limit_memory,
    process_malloc_trim,
    process_prlimit_command,
    process_rss_mb,
    process_run,
)
from .shell import shell_escape, shell_join, shell_split

# =============================================================================
# Exports
# =============================================================================

__all__: list[str] = [
    # Environment
    "env_bool",
    "env_delete",
    "env_get",
    "env_int",
    "env_json",
    "env_list",
    "env_read_dotenv",
    "env_set",
    "env_split",
    # Path
    "path_absolute",
    "path_join",
    # Platform
    "platform_architecture",
    "platform_is_linux",
    "platform_is_macos",
    "platform_is_windows",
    "platform_name",
    "platform_python_version",
    # Process
    "process_call",
    "process_cgroup_bytes",
    "process_check_output",
    "process_limit_memory",
    "process_rss_mb",
    "process_run",
    "process_kill_group",
    "process_malloc_trim",
    "process_prlimit_command",
    # Shell
    "shell_escape",
    "shell_join",
    "shell_split",
]
