# =============================================================================
# Docstring
# =============================================================================

"""
JSON Depth Exceeds
==================

Check how deep a parsed JSON value nests, without recursion.

"""

# =============================================================================
# Imports
# =============================================================================


# Import | Future
from __future__ import annotations

# Import | Standard Library
from typing import Any

# =============================================================================
# Constants
# =============================================================================

#: What counts as a level of nesting.
_CONTAINERS = (dict, list, tuple)

# =============================================================================
# Functions
# =============================================================================


def json_depth_exceeds(value: Any, limit: int) -> bool:
    """
    Return whether ``value`` nests more than ``limit`` containers deep.

    Objects (``dict``), arrays (``list``) and tuples count; scalars
    do not, so ``{}`` and ``[1]`` are one deep and ``5`` none. The
    walk uses its own stack, not recursion, and stops at the first
    container past the limit, so a hostile document (or one that
    contains itself) cannot raise ``RecursionError`` here. Check a
    body before a recursive serializer, validator or ``deepcopy``
    sees it.

    Args:
        value: A parsed JSON value.
        limit: The deepest nesting allowed (``0``: scalars only).

    Returns:
        Whether a container lies deeper than ``limit``.

    Raises:
        TypeError: When ``limit`` is not an ``int``.
        ValueError: When ``limit`` is negative.

    Examples:
        >>> json_depth_exceeds({"a": [1, 2]}, 2)
        False
        >>> json_depth_exceeds({"a": [[1]]}, 2)
        True
    """
    if isinstance(limit, bool) or not isinstance(limit, int):
        raise TypeError(f"limit is an int, not {limit!r}")
    if limit < 0:
        raise ValueError(f"limit cannot be negative: {limit}")
    if not isinstance(value, _CONTAINERS):
        return False
    stack: list[tuple[Any, int]] = [(value, 1)]
    while stack:
        current, depth = stack.pop()
        if depth > limit:
            return True
        children = current.values() if isinstance(current, dict) else current
        # Only containers go on the stack: a long flat array costs no
        # memory beyond its own.
        stack.extend(
            (child, depth + 1)
            for child in children
            if isinstance(child, _CONTAINERS)
        )
    return False


# =============================================================================
# Exports
# =============================================================================

__all__: list[str] = ["json_depth_exceeds"]
