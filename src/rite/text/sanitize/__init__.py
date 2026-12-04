# =============================================================================
# Docstring
# =============================================================================

"""
Text Sanitization Module
========================

Clean text before it is stored or shown: one line, NULs out, identifiers.

"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Local Modules
from .sanitize_ensure_str import ensure_str
from .sanitize_one_line import ELLIPSIS, one_line
from .sanitize_strip_nul import NUL, strip_nul
from .sanitize_text import sanitize

# =============================================================================
# Exports
# =============================================================================

__all__: list[str] = [
    "ELLIPSIS",
    "NUL",
    "ensure_str",
    "one_line",
    "sanitize",
    "strip_nul",
]
