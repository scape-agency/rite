# =============================================================================
# Docstring
# =============================================================================

"""
Dict Pick
=========

Keep only selected keys of a mapping.

"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Standard Library
from collections.abc import Iterable, Mapping
from typing import Any

# =============================================================================
# Functions
# =============================================================================


def dict_pick(d: Mapping[Any, Any], keys: Iterable[Any]) -> dict[Any, Any]:
    """
    Return a new dict with only ``keys`` (missing keys are skipped).

    The order of ``d`` is kept.

    Args:
        d: Mapping to pick from.
        keys: Keys to keep.

    Returns:
        New dictionary.

    Example:
        >>> dict_pick({"a": 1, "b": 2, "c": 3}, ["c", "a", "x"])
        {'a': 1, 'c': 3}
    """
    wanted = set(keys)
    return {k: v for k, v in d.items() if k in wanted}


# =============================================================================
# Exports
# =============================================================================

__all__: list[str] = ["dict_pick"]
