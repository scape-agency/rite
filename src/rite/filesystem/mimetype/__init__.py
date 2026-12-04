# =============================================================================
# Docstring
# =============================================================================

"""
Mimetype Helpers
================

Detect, match and validate MIME types of files and uploads.

Path-only guessing lives in :mod:`rite.net.mime` (``mime_guess_type``).

"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Local Modules
from .mimetype_guess import mimetype_guess
from .mimetype_match import mimetype_match
from .mimetype_read_head_bytes import read_head_bytes
from .mimetype_sniff import HEIF_BRANDS, mimetype_sniff
from .mimetype_validate import validate_mimetype
from .mimetype_validation_error import MimeValidationError
from .mimetype_verify import mimetype_verify

# =============================================================================
# Module Exports
# =============================================================================

__all__: list[str] = [
    "HEIF_BRANDS",
    "MimeValidationError",
    "mimetype_guess",
    "mimetype_match",
    "mimetype_sniff",
    "mimetype_verify",
    "read_head_bytes",
    "validate_mimetype",
]
