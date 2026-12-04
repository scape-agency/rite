# =============================================================================
# Docstring
# =============================================================================

"""
Set Operations Module
=====================

Utilities for set operations and transformations.

Functions
---------
- set_union: Union of multiple sets.
- set_intersection: Intersection of multiple sets.
- set_difference: Difference of sets.
- set_symmetric_difference: Symmetric difference of two sets.

Examples
--------
>>> from rite.collections.set import set_union
>>> set_union({1, 2}, {2, 3}, {3, 4})
{1, 2, 3, 4}
"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Local Modules
from .set_difference import set_difference
from .set_intersection import set_intersection
from .set_symmetric_difference import set_symmetric_difference
from .set_union import set_union

# =============================================================================
# Exports
# =============================================================================

__all__: list[str] = [
    "set_difference",
    "set_intersection",
    "set_symmetric_difference",
    "set_union",
]
