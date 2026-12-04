# =============================================================================
# Docstring
# =============================================================================

"""
Looks Like Number
=================

Tell a plain amount (``+12,50``, ``-€ 3``, ``(1.234)``) from other text,
for instance a spreadsheet formula such as ``+A1``.

Examples
--------
>>> from rite.numeric.conversion import conversion_looks_like_number
>>> conversion_looks_like_number("-1.234,50")
True
>>> conversion_looks_like_number("+A1")
False

"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Standard Library
from collections.abc import Sequence
import functools
import re

# Import | Local Modules
from .conversion_parse_decimal import DEFAULT_CURRENCIES

# =============================================================================
# Functions
# =============================================================================


@functools.lru_cache(maxsize=32)
def _number_pattern(currencies: tuple[str, ...]) -> re.Pattern[str]:
    """Return the pattern of a plain amount with these currency marks."""
    marks = "|".join(re.escape(c) for c in currencies if c)
    currency = rf"(?:(?:{marks})\s*+)?" if marks else ""
    # Possessive white space keeps matching linear; a digit is required
    # after it anyway, so nothing that would match is lost.
    return re.compile(
        rf"^[+-]?\(?\s*+{currency}[\d.,' ]+\)?$", re.IGNORECASE
    )


def conversion_looks_like_number(
    text: str,
    *,
    currencies: Sequence[str] = DEFAULT_CURRENCIES,
) -> bool:
    """
    Return whether ``text`` is a plain amount.

    A plain amount is an optional sign, an optional ``(``, an optional
    currency mark, then digits with ``.``, ``,``, ``'`` or spaces, and an
    optional ``)``; it holds at least one digit. This is a shape check
    only: use :func:`conversion_parse_decimal` to read the value.

    Args:
        text: The text (trimmed first).
        currencies: Currency marks allowed before the digits (compared
            without case).

    Returns:
        Whether ``text`` looks like a number.

    Examples:
        >>> conversion_looks_like_number("(€ 5,00)")
        True
        >>> conversion_looks_like_number("+SUM(A1)")
        False
        >>> conversion_looks_like_number("+")
        False
    """
    if not any(char.isdigit() for char in text):
        return False
    return bool(_number_pattern(tuple(currencies)).match(text.strip()))


# =============================================================================
# Exports
# =============================================================================

__all__: list[str] = ["conversion_looks_like_number"]
