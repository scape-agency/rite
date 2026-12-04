# =============================================================================
# Docstring
# =============================================================================

"""
Missing Sentinel
================

Private marker for "no default given" in the statistics functions, so
``default=None`` stays a real default.

"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Standard Library
import enum

# =============================================================================
# Classes
# =============================================================================


class Missing(enum.Enum):
    """The type of :data:`MISSING`."""

    MISSING = enum.auto()


#: No default: an empty input raises ``ValueError``.
MISSING = Missing.MISSING

# =============================================================================
# Exports
# =============================================================================

__all__: list[str] = ["MISSING", "Missing"]
