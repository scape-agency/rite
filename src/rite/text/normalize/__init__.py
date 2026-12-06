# =============================================================================
# Docstring
# =============================================================================

"""
Text Normalization Module
=========================

Fold text for comparison and take accents off letters.

"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Local Modules
from .text_fold import text_fold
from .text_language_code import text_language_code
from .text_normalise_header import text_normalise_header
from .text_strip_accents import text_strip_accents

# =============================================================================
# Exports
# =============================================================================

__all__: list[str] = [
    "text_fold",
    "text_normalise_header",
    "text_strip_accents",
    "text_language_code",
]
