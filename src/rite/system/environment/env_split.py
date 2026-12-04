# =============================================================================
# Docstring
# =============================================================================

"""
Environment Split
=================

Read a separated list of items from one environment variable.

"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Standard Library
from collections.abc import Iterable
import os

# =============================================================================
# Functions
# =============================================================================


def env_split(
    name: str,
    separator: str = ",",
    *,
    default: Iterable[str] | None = None,
) -> list[str]:
    """
    Return the items of the environment variable ``name``.

    The value is split on ``separator``; items are stripped and blank
    items dropped, so an unset or empty variable gives ``[]`` (or a copy
    of ``default`` when one is given). Not to be confused with
    :func:`env_list`, which returns the whole environment.

    Args:
        name: Environment variable name, e.g. ``"ALLOWED_HOSTS"``.
        separator: Item separator (not empty).
        default: Items when the variable gives none.

    Returns:
        The items in the order given.

    Raises:
        ValueError: If ``separator`` is empty.

    Example:
        >>> import os
        >>> os.environ["RITE_DOC_HOSTS"] = " a.example, ,b.example,"
        >>> env_split("RITE_DOC_HOSTS")
        ['a.example', 'b.example']
        >>> env_split("RITE_DOC_UNSET", default=["localhost"])
        ['localhost']
    """
    if not separator:
        raise ValueError("separator must not be empty")
    raw = os.environ.get(name, "")
    items = [item.strip() for item in raw.split(separator) if item.strip()]
    if not items and default is not None:
        return list(default)
    return items


# =============================================================================
# Module Exports
# =============================================================================

__all__: list[str] = ["env_split"]
