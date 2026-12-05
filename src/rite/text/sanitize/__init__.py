# =============================================================================
# Docstring
# =============================================================================

"""
Text Sanitization Module
========================

Clean text before it is stored or shown: one line, NULs out, identifiers,
secrets masked for logs.

"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Local Modules
from .sanitize_ensure_str import ensure_str
from .sanitize_has_nul import has_nul
from .sanitize_one_line import ELLIPSIS, one_line
from .sanitize_redact_secrets import MASK, redact_secrets, SECRET_WORDS
from .sanitize_strip_nul import NUL, strip_nul
from .sanitize_text import sanitize

# =============================================================================
# Exports
# =============================================================================

__all__: list[str] = [
    "ELLIPSIS",
    "MASK",
    "NUL",
    "SECRET_WORDS",
    "ensure_str",
    "has_nul",
    "one_line",
    "redact_secrets",
    "sanitize",
    "strip_nul",
]
