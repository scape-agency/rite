# =============================================================================
# Docstring
# =============================================================================

"""
HTML Module
===========

Escape and unescape HTML, get the text a page shows, and remove elements.

"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Local Modules
from .html_code_spans import html_code_spans
from .html_escape import html_escape
from .html_remove_elements import html_remove_elements
from .html_to_text import html_to_text
from .html_unescape import html_unescape

# =============================================================================
# Exports
# =============================================================================

__all__: list[str] = [
    "html_code_spans",
    "html_escape",
    "html_remove_elements",
    "html_to_text",
    "html_unescape",
]
