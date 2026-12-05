# =============================================================================
# Docstring
# =============================================================================

"""
JavaScript Helpers
==================

Write text into generated JavaScript safely: string literals and
single-line comments that are valid in ES3 hosts (ExtendScript) and as
UTF-8.

"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Local Modules
from .js_comment import js_comment
from .js_json import js_json
from .js_string import js_string

# =============================================================================
# Module Exports
# =============================================================================

__all__: list[str] = [
    "js_comment",
    "js_json",
    "js_string",
]
