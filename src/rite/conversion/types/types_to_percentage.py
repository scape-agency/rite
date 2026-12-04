# =============================================================================
# Docstring
# =============================================================================

"""
Percentage Conversion
=====================

Convert values to a percentage (0-100 range). The one percentage parser of
rite.

Examples
--------
>>> from rite.conversion.types import types_to_percentage
>>> types_to_percentage(0.35)
35.0
>>> types_to_percentage("35%")
35.0
>>> types_to_percentage("1%")
1.0

"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Standard Library
import math
import re
from typing import Any

# Import | Local Modules
from .types_to_float import types_to_float

# =============================================================================
# Pattern
# =============================================================================

_PERCENT_PATTERN = re.compile(
    r"^\s*(?P<num>[-+]?(?:[0-9]+(?:\.[0-9]*)?|\.[0-9]+)(?:[eE][-+]?[0-9]+)?)"
    r"(?:\s*(?P<pct>%))?\s*$",
)

# =============================================================================
# Functions
# =============================================================================


def types_to_percentage(
    x: Any,
    default: float | None = None,
    clamp: bool = True,
) -> float | None:
    """
    Convert a value to a percentage (0-100).

    - A number in the closed interval ``[0, 1]`` is a fraction and is
      scaled by 100 (``0.35`` → ``35.0``); other numbers are taken as
      they are (``35`` → ``35.0``).
    - A string follows the same rule, except that an explicit ``%`` means
      the number already is a percentage: ``"1%"`` → ``1.0`` but
      ``"1"`` → ``100.0``.
    - ``None``, booleans, NaN and unparsable values give ``default``.

    Args:
        x: Value to convert (number, string, or None).
        default: Value returned when ``x`` cannot be read.
        clamp: Clamp the result to ``[0, 100]``.

    Returns:
        The percentage, or ``default``.

    Examples:
        >>> types_to_percentage(0.35)
        35.0
        >>> types_to_percentage("0.5%")
        0.5
        >>> types_to_percentage(150)
        100.0
        >>> types_to_percentage(150, clamp=False)
        150.0
        >>> types_to_percentage("invalid", 0.0)
        0.0
        >>> types_to_percentage(True) is None
        True
    """
    if x is None or isinstance(x, bool):
        return default

    explicit = False
    value: float | None
    if isinstance(x, str):
        match = _PERCENT_PATTERN.match(x)
        if match is None:
            return default
        value = float(match.group("num"))
        explicit = match.group("pct") is not None
    else:
        value = types_to_float(x)

    if value is None or math.isnan(value):
        return default

    if not explicit and 0.0 <= value <= 1.0:
        value *= 100.0

    if clamp:
        return max(0.0, min(100.0, value))

    return value


# =============================================================================
# Exports
# =============================================================================

__all__: list[str] = ["types_to_percentage"]
