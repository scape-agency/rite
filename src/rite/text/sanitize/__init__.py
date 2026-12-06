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
from .sanitize_is_secret_name import is_secret_name
from .sanitize_one_line import ELLIPSIS, one_line
from .sanitize_redact_secrets import MASK, redact_secrets, SECRET_WORDS
from .sanitize_sql_like_escape import sql_like_escape
from .sanitize_sql_quote_identifier import sql_quote_identifier
from .sanitize_sql_quote_literal import sql_quote_literal
from .sanitize_strip_nul import NUL, strip_nul
from .sanitize_strip_unprintable import strip_unprintable
from .sanitize_text import sanitize
from .sanitize_text_mask import text_mask
from .sanitize_text_redact_emails import EMAIL_REDACTED, text_redact_emails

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
    "is_secret_name",
    "one_line",
    "redact_secrets",
    "sanitize",
    "sql_like_escape",
    "strip_nul",
    "strip_unprintable",
    "text_mask",
    "sql_quote_identifier",
    "sql_quote_literal",
    "EMAIL_REDACTED",
    "text_redact_emails",
]
