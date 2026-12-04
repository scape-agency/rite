# =============================================================================
# Docstring
# =============================================================================

"""
Markdown Module
===============

Escape Markdown, convert a safe subset to HTML, get plain text, and split
off a leading title.

"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Local Modules
from .markdown_escape import markdown_escape
from .markdown_split_title import markdown_split_title
from .markdown_to_html import markdown_to_html
from .markdown_to_text import markdown_to_text

# =============================================================================
# Exports
# =============================================================================

__all__: list[str] = [
    "markdown_escape",
    "markdown_split_title",
    "markdown_to_html",
    "markdown_to_text",
]
