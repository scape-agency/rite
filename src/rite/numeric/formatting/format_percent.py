# =============================================================================
# Docstring
# =============================================================================

"""
Percent Formatting
==================

Write a fraction as a percentage in a locale's pattern.

Examples
--------
>>> from rite.numeric.formatting import format_percent
>>> format_percent(0.215)
'22%'

"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Standard Library
from typing import Any

# Import | Local Modules
from .format_decimal import format_decimal
from .format_number_locale import format_number_locale
from .format_number_pattern import format_number_pattern
from .number_locale import NumberLocale

# =============================================================================
# Functions
# =============================================================================


def format_percent(
    fraction: Any,
    locale: str | NumberLocale = "en",
    *,
    places: int = 0,
    unknown: str | None = None,
) -> str:
    r"""
    Write a fraction times 100 as a percentage: ``0.215`` is ``22%``.

    Args:
        fraction: The fraction (``1`` is 100 %).
        locale: A locale tag or a :class:`NumberLocale`.
        places: Decimals of the percentage.
        unknown: Text for a value that is not a finite number, instead
            of raising (see :func:`format_decimal`).

    Returns:
        The percentage in the locale's pattern (no-break spaces).

    Raises:
        ValueError: As :func:`format_decimal`.

    Examples:
        >>> format_percent(0.5, "de")
        '50\xa0%'
        >>> format_percent(-0.215, "tr")
        '-%22'
        >>> format_percent(0.12345, places=1)
        '12.3%'
    """
    if places < 0:
        raise ValueError(f"places must not be negative, not {places}")
    loc = format_number_locale(locale)
    try:
        number = format_decimal(fraction, places, loc, shift=2)
    except (ValueError, TypeError):
        if unknown is None:
            raise
        return unknown
    return format_number_pattern(loc.percent, number)


# =============================================================================
# Exports
# =============================================================================

__all__: list[str] = ["format_percent"]
