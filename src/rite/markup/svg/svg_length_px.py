# =============================================================================
# Docstring
# =============================================================================

"""
SVG Length in Pixels
====================

Read an absolute SVG/CSS length (``width``, ``height``) in CSS pixels.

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

# =============================================================================
# Constants
# =============================================================================

_LENGTH = re.compile(
    r"((?:[0-9]+\.?[0-9]*|\.[0-9]+)(?:[eE][+-]?[0-9]+)?)"
    r"\s*(px|pt|pc|mm|cm|in|q|)",
    re.IGNORECASE,
)

#: CSS pixels per unit (96 px to the inch).
_UNITS: dict[str, float] = {
    "": 1.0,
    "px": 1.0,
    "pt": 96 / 72,
    "pc": 16.0,
    "mm": 96 / 25.4,
    "cm": 96 / 2.54,
    "in": 96.0,
    "q": 96 / 101.6,
}

# =============================================================================
# Functions
# =============================================================================


def svg_length_px(value: Any) -> float | None:
    """
    Return an absolute SVG length in CSS pixels.

    A number with an optional absolute unit: ``px`` (the default),
    ``pt``, ``pc``, ``mm``, ``cm``, ``in`` or ``q`` (any case,
    surrounding white space allowed), converted at 96 px per inch.
    A percentage, a relative unit (``em``, ``ex``), a sign, a value
    that is not positive or not finite (``1e999``) and anything that
    is not a string give ``None``.

    Args:
        value: The attribute value.

    Returns:
        The length in pixels, or ``None``.

    Examples:
        >>> svg_length_px("120")
        120.0
        >>> svg_length_px("1in")
        96.0
        >>> svg_length_px("50%") is None
        True
    """
    if not isinstance(value, str):
        return None
    match = _LENGTH.fullmatch(value.strip())
    if match is None:
        return None
    number = float(match.group(1)) * _UNITS[match.group(2).lower()]
    if not math.isfinite(number) or number <= 0:
        return None
    return number


# =============================================================================
# Exports
# =============================================================================

__all__: list[str] = ["svg_length_px"]
