# =============================================================================
# Docstring
# =============================================================================

"""
Dict Rename Keys
================

Rename keys of a mapping.

"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Standard Library
from collections.abc import Mapping
from typing import Any

# =============================================================================
# Functions
# =============================================================================


def dict_rename_keys(
    d: Mapping[Any, Any],
    mapping: Mapping[Any, Any],
) -> dict[Any, Any]:
    """
    Return a new dict with keys renamed by ``mapping``.

    Keys not in ``mapping`` stay. When two keys end up with the same
    name, the later one in ``d`` wins.

    Args:
        d: Mapping to copy.
        mapping: Old key to new key.

    Returns:
        New dictionary.

    Example:
        >>> dict_rename_keys({"a": 1, "b": 2}, {"a": "x"})
        {'x': 1, 'b': 2}
    """
    return {mapping.get(k, k): v for k, v in d.items()}


# =============================================================================
# Exports
# =============================================================================

__all__: list[str] = ["dict_rename_keys"]
