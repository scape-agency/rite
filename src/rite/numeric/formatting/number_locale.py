# =============================================================================
# Docstring
# =============================================================================

"""
Number Locale
=============

How a locale writes numbers: separators, grouping and patterns.

Examples
--------
>>> from rite.numeric.formatting import NumberLocale
>>> NumberLocale(",", ".").decimal
','

"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Standard Library
from dataclasses import dataclass

# =============================================================================
# Classes
# =============================================================================


@dataclass(frozen=True, slots=True)
class NumberLocale:
    """
    How a locale writes numbers: separators, grouping and patterns.

    Patterns use ``#`` for the formatted number and ``¤`` for a currency
    symbol, e.g. ``¤#`` (``€1,450.00``), ``¤ #`` (``€ 1.450,00``) or
    ``# ¤`` (``1.450,00 €``). A space in a pattern is written as a
    no-break space so the symbol never wraps away from the number.

    Attributes:
        decimal: The decimal separator.
        group: The thousands separator.
        currency: The currency pattern.
        percent: The percent pattern.
        min_group: Digits above the thousands a whole part needs before
            it is grouped: 2 leaves four-digit numbers ungrouped
            (``1450`` in es, pl and pt-PT).

    Example:
        >>> NumberLocale(",", ".", "# ¤", "# %").percent
        '# %'
    """

    decimal: str = "."
    group: str = ","
    currency: str = "¤#"
    percent: str = "#%"
    min_group: int = 1


# =============================================================================
# Exports
# =============================================================================

__all__: list[str] = ["NumberLocale"]
