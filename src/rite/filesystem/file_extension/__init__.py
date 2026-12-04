# =============================================================================
# Docstring
# =============================================================================

"""
File Extension Helpers
======================

Extract, normalise and validate file extensions.

"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Local Modules
from .extension_construct import extension_construct
from .extension_normalize import extension_normalize
from .extension_regex import EXTENSION_REGEX
from .extension_validate import extension_validate

# =============================================================================
# Module Exports
# =============================================================================

__all__: list[str] = [
    "EXTENSION_REGEX",
    "extension_construct",
    "extension_normalize",
    "extension_validate",
]
