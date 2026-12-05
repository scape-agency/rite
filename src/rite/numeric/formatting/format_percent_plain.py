# =============================================================================
# Docstring
# =============================================================================

"""
Format Percent Plain Module
===========================

Write a fraction as a percentage the same way in every locale:
``12.5%``.

"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Standard Library
import math
from typing import Any

# =============================================================================
# Functions
# =============================================================================


def format_percent_plain(
    fraction: Any,
    places: int = 3,
    *,
    clamp: bool = True,
    unknown: str = "0%",
) -> str:
    """
    Write ``fraction`` times 100 as a percentage in the C locale.

    A dot is the decimal separator whatever the locale, there is no
    grouping and no space before ``%``, and trailing zeros (and a bare
    dot) are dropped: ``0.125`` is ``12.5%``, ``1`` is ``100%``. For
    CSS widths, attributes and machine-read text; see
    :func:`format_percent` for text people read.

    Args:
        fraction: The fraction (``1`` is 100 %); anything ``float()``
            reads.
        places: The most decimals of the percentage.
        clamp: Keep the fraction between 0 and 1 first. NaN clamps to
            1, so it is ``100%``, as ``max(0, min(1, x))`` gives it.
        unknown: Text for a value that is not a number (``None``, junk;
            NaN and infinities too when not clamped).

    Returns:
        The percentage.

    Raises:
        ValueError: When ``places`` is negative.

    Examples:
        >>> format_percent_plain(0.125)
        '12.5%'
        >>> format_percent_plain(1 / 3)
        '33.333%'
        >>> format_percent_plain(1.5)
        '100%'
        >>> format_percent_plain("junk")
        '0%'
        >>> format_percent_plain("nan")
        '100%'
    """
    if places < 0:
        raise ValueError(f"places must not be negative, not {places}")
    try:
        number = float(fraction)
    except (TypeError, ValueError, OverflowError):
        return unknown
    if clamp:
        # min() before max(), so NaN becomes 1.0 (min keeps its first
        # argument when the comparison with NaN is false).
        number = max(0.0, min(1.0, number))
    if not math.isfinite(number):
        return unknown
    text = f"{number * 100:.{places}f}"
    if "." in text:
        text = text.rstrip("0").rstrip(".")
    if text == "-0":
        text = "0"
    return f"{text}%"


# =============================================================================
# Module Exports
# =============================================================================

__all__: list[str] = ["format_percent_plain"]
