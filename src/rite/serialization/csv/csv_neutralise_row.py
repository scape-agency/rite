# =============================================================================
# Docstring
# =============================================================================

"""
CSV Neutralise Row Module
=========================

Neutralise every cell of a CSV row (a list or a ``DictWriter`` dict).

"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Standard Library
from collections.abc import Iterable, Mapping
from typing import Any, overload

# Import | Local Modules
from .csv_neutralise import csv_neutralise

# =============================================================================
# Functions
# =============================================================================


# Neutralise each value of a mapping row.
@overload
def csv_neutralise_row(  # type: ignore[overload-overlap]
    row: Mapping[Any, Any],
    *,
    keep_number_strings: bool = False,
) -> dict[Any, Any]: ...


# Neutralise each cell of a sequence row.
@overload
def csv_neutralise_row(
    row: Iterable[Any],
    *,
    keep_number_strings: bool = False,
) -> list[Any]: ...


def csv_neutralise_row(
    row: Iterable[Any] | Mapping[Any, Any],
    *,
    keep_number_strings: bool = False,
) -> list[Any] | dict[Any, Any]:
    """
    Apply :func:`csv_neutralise` to every cell of ``row``.

    Args:
        row: A sequence of cells, or a mapping (its values are neutralised,
            keys kept).
        keep_number_strings: See :func:`csv_neutralise`.

    Returns:
        A new list, or a new dict for a mapping.

    Examples:
        >>> csv_neutralise_row(["=1+1", 2, None])
        ["'=1+1", 2, '']
        >>> csv_neutralise_row({"a": "@x"})
        {'a': "'@x"}

    """
    if isinstance(row, Mapping):
        return {
            key: csv_neutralise(value, keep_number_strings=keep_number_strings)
            for key, value in row.items()
        }
    return [
        csv_neutralise(value, keep_number_strings=keep_number_strings)
        for value in row
    ]


# =============================================================================
# Module Exports
# =============================================================================

__all__: list[str] = [
    "csv_neutralise_row",
]
