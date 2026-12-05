# =============================================================================
# Docstring
# =============================================================================

"""
SVG Module
==========

Sanitize SVG from outside (standard library only).

"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Local Modules
from .svg_length_px import svg_length_px
from .svg_sanitize import SVG_NS, svg_sanitize, XLINK_NS

# =============================================================================
# Exports
# =============================================================================

__all__: list[str] = [
    "SVG_NS",
    "XLINK_NS",
    "svg_length_px",
    "svg_sanitize",
]
