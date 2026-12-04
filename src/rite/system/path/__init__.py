# =============================================================================
# Docstring
# =============================================================================

"""
Path Module
===========

Path operation utilities.

This submodule provides utilities for path operations and queries
using pathlib.

Examples
--------
>>> from rite.system.path import path_absolute, path_join
>>> path_join("/tmp", "file.txt")
'/tmp/file.txt'

"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Local Modules
from .path_absolute import path_absolute
from .path_join import path_join

# =============================================================================
# Exports
# =============================================================================

__all__: list[str] = [
    "path_absolute",
    "path_join",
]
