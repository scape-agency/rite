# =============================================================================
# Docstring
# =============================================================================

"""
Number Pattern Filling
======================

Fill a CLDR-style number pattern with a formatted number.

Examples
--------
>>> from rite.numeric.formatting import format_number_pattern
>>> format_number_pattern("#%", "22")
'22%'

"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# =============================================================================
# Functions
# =============================================================================


def format_number_pattern(pattern: str, number: str, symbol: str = "") -> str:
    r"""
    Fill ``pattern`` with a formatted ``number`` and currency ``symbol``.

    ``#`` stands for the number and ``¤`` for the symbol. Spaces become
    no-break spaces. A pattern that starts with the symbol or the percent
    sign right before the number puts the minus sign in front
    (``-€1,450.00``, ``-%22``), as CLDR does. A letter symbol or bare
    code gets a gap there (``CHF 1,450.00``, not ``CHF1,450.00``).

    Args:
        pattern: The pattern, e.g. ``"¤#"`` or ``"# %"``.
        number: The formatted number, with a leading ``-`` if negative.
        symbol: The currency symbol or code.

    Returns:
        The filled pattern.

    Example:
        >>> format_number_pattern("¤#", "-1,450.00", "€")
        '-€1,450.00'
        >>> format_number_pattern("¤#", "1,450.00", "CHF")
        'CHF\xa01,450.00'
    """
    pattern = pattern.replace(" ", " ")
    if number.startswith("-") and pattern[:2] in ("¤#", "%#"):
        return "-" + format_number_pattern(pattern, number[1:], symbol)
    if pattern.startswith("¤#") and symbol[-1:].isalpha():
        pattern = "¤ #" + pattern[2:]
    return pattern.replace("#", number).replace("¤", symbol)


# =============================================================================
# Exports
# =============================================================================

__all__: list[str] = ["format_number_pattern"]
