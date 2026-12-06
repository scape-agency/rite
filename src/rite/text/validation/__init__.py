# =============================================================================
# Docstring
# =============================================================================

"""
Validation Module
=================

Text validation utilities.

This submodule checks what characters a text holds (alphabetic,
alphanumeric, numeric). Email addresses: ``rite.net.validation``.

Examples
--------
>>> from rite.text.validation import text_is_numeric
>>> text_is_numeric("123")
True

"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Local Modules
from .text_is_alpha import text_is_alpha
from .text_is_alphanumeric import text_is_alphanumeric
from .text_is_isbn import text_is_isbn
from .text_is_numeric import text_is_numeric
from .text_require_identifier import text_require_identifier

# =============================================================================
# Exports
# =============================================================================

__all__: list[str] = [
    "text_is_numeric",
    "text_is_alpha",
    "text_is_alphanumeric",
    "text_require_identifier",
    "text_is_isbn",
]
