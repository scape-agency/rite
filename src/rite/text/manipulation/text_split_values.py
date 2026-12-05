# =============================================================================
# Docstring
# =============================================================================

"""
Text Split Values Module
========================

Split a cell that holds several values (tags, names) into a clean list.

"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Standard Library
import re
from typing import Any

# =============================================================================
# Constants
# =============================================================================

_WITH_COMMAS = re.compile(r"[,;|\n]+")
_WITHOUT_COMMAS = re.compile(r"[;|\n]+")

# =============================================================================
# Functions
# =============================================================================


def text_split_values(value: Any, *, commas: bool = True) -> list[str]:
    r"""
    Return the trimmed, non-empty, distinct parts of ``value``, in order.

    Text is split at ``;``, ``|`` and line breaks, and with ``commas`` at
    commas too (turn it off for names that may hold a comma). A list,
    tuple or set is taken as the parts (``None`` items skipped, the rest
    ``str()``). White space inside a part is collapsed to one space;
    empty parts and repeats go.

    Args:
        value: The cell value (``None`` gives ``[]``; anything else
            ``str()``).
        commas: Split at commas too.

    Returns:
        The parts.

    Examples:
        >>> text_split_values("red, green;red |  dark  blue")
        ['red', 'green', 'dark blue']
        >>> text_split_values("Smith, J.; Doe, A.", commas=False)
        ['Smith, J.', 'Doe, A.']
        >>> text_split_values(["a", None, " a ", "b"])
        ['a', 'b']
    """
    if value is None:
        return []
    if isinstance(value, (list, tuple, set)):
        parts = [str(part) for part in value if part is not None]
    else:
        pattern = _WITH_COMMAS if commas else _WITHOUT_COMMAS
        parts = pattern.split(str(value))
    out: dict[str, None] = {}
    for part in parts:
        text = " ".join(part.split())
        if text:
            out.setdefault(text)
    return list(out)


# =============================================================================
# Module Exports
# =============================================================================

__all__: list[str] = ["text_split_values"]
