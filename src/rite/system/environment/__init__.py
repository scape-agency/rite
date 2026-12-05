# =============================================================================
# Docstring
# =============================================================================

"""
Environment Module
==================

Environment variable operations.

This submodule provides utilities for reading and modifying
environment variables.

Examples
--------
>>> from rite.system.environment import env_get, env_set
>>> env_set("MY_VAR", "value")
>>> env_get("MY_VAR")
'value'

"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Local Modules
from .env_bool import env_bool
from .env_delete import env_delete
from .env_get import env_get
from .env_int import env_int
from .env_json import env_json
from .env_list import env_list
from .env_read_dotenv import env_read_dotenv
from .env_set import env_set
from .env_split import env_split

# =============================================================================
# Exports
# =============================================================================

__all__: list[str] = [
    "env_bool",
    "env_delete",
    "env_get",
    "env_int",
    "env_json",
    "env_list",
    "env_read_dotenv",
    "env_set",
    "env_split",
]
