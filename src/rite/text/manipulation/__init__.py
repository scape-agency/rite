# =============================================================================
# Docstring
# =============================================================================

"""
Manipulation Module
===================

Text manipulation utilities.

This submodule provides utilities for manipulating text including
truncation (by characters, words or bytes), clipping, excerpts,
padding, and wrapping.

Examples
--------
>>> from rite.text.manipulation import text_truncate, text_pad_left
>>> text_truncate("Hello World", 8)
'Hello...'
>>> text_pad_left("5", 3, "0")
'005'

"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Local Modules
from .text_clip import text_clip
from .text_excerpt import text_excerpt
from .text_pad_left import text_pad_left
from .text_pad_right import text_pad_right
from .text_split_values import text_split_values
from .text_truncate import text_truncate
from .text_truncate_bytes import text_truncate_bytes
from .text_truncate_middle import text_truncate_middle
from .text_wrap import text_wrap

# =============================================================================
# Exports
# =============================================================================

__all__: list[str] = [
    "text_clip",
    "text_excerpt",
    "text_pad_left",
    "text_pad_right",
    "text_split_values",
    "text_truncate",
    "text_truncate_bytes",
    "text_wrap",
    "text_truncate_middle",
]
