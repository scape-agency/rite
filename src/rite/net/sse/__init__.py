# =============================================================================
# Docstring
# =============================================================================

"""
Server-Sent Events
==================

Write ``text/event-stream`` events: one frame, and data split on the
format's own line breaks.

"""

# =============================================================================
# Imports
# =============================================================================


# Import | Future
from __future__ import annotations

# Import | Local Modules
from .sse_frame import sse_frame
from .sse_lines import sse_lines

# =============================================================================
# Exports
# =============================================================================

__all__: list[str] = [
    "sse_frame",
    "sse_lines",
]
