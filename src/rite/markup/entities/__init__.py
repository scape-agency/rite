# =============================================================================
# Docstring
# =============================================================================

"""
Entities Module
===============

HTML entity encoding (decode with ``rite.markup.html.html_unescape``).

Examples
--------
>>> from rite.markup.entities import entities_encode
>>> entities_encode("©")
'&#169;'

"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Local Modules
from .entities_encode import entities_encode

# =============================================================================
# Exports
# =============================================================================

__all__: list[str] = [
    "entities_encode",
]
