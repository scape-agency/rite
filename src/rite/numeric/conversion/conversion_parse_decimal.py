# =============================================================================
# Docstring
# =============================================================================

"""
Decimal Parser
==============

Read an amount as typed or exported in either notation (``1.234,56`` or
``1,234.56``) into a Decimal, or refuse it.

Examples
--------
>>> from rite.numeric.conversion import conversion_parse_decimal
>>> conversion_parse_decimal("1.234,56")
Decimal('1234.56')
>>> conversion_parse_decimal("€ -12,50")
Decimal('-12.50')
>>> conversion_parse_decimal("(5.00)")
Decimal('-5.00')

"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Standard Library
from collections.abc import Sequence
from decimal import Decimal, InvalidOperation
import functools
import re
from typing import Any

# =============================================================================
# Constants
# =============================================================================

#: Currency marks taken off the front (or the end) of an amount, any case.
DEFAULT_CURRENCIES: tuple[str, ...] = ("€", "EUR")

#: Characters used to group thousands besides white space.
_GROUPING = ("'", "\u2019")

_NUMBER = re.compile(r"[+-]?[\d.,]+")

# =============================================================================
# Functions
# =============================================================================


@functools.lru_cache(maxsize=32)
def _currency_pattern(currencies: tuple[str, ...]) -> re.Pattern[str] | None:
    """Return the pattern of a leading or trailing currency mark."""
    marks = "|".join(re.escape(c) for c in currencies if c)
    if not marks:
        return None
    return re.compile(rf"^([+-]?)(?:{marks})|(?:{marks})$", re.IGNORECASE)


def _strip_currency(text: str, currencies: tuple[str, ...]) -> str:
    """Return ``text`` without a currency mark (a leading sign is kept)."""
    pattern = _currency_pattern(currencies)
    if pattern is None:
        return text
    return pattern.sub(lambda m: m.group(1) or "", text)


def _normalise(text: str, decimal_separator: str | None) -> str:
    """Return ``text`` with only a ``.`` as decimal point."""
    if decimal_separator == ",":
        return text.replace(".", "").replace(",", ".")
    if decimal_separator == ".":
        return text.replace(",", "")
    if "," in text and "." in text:
        # The last separator is the decimal one.
        if text.rfind(",") > text.rfind("."):
            return text.replace(".", "").replace(",", ".")
        return text.replace(",", "")
    if "," in text:
        if text.count(",") > 1:
            return text.replace(",", "")
        return text.replace(",", ".")
    if text.count(".") > 1:
        return text.replace(".", "")
    return text


def conversion_parse_decimal(
    value: Any,
    *,
    decimal_separator: str | None = None,
    currencies: Sequence[str] = DEFAULT_CURRENCIES,
) -> Decimal:
    """
    Parse an amount in either notation into a Decimal.

    - ``Decimal`` and ``int`` are taken as they are, a ``float`` from its
      shortest ``repr`` (``0.1`` is ``Decimal('0.1')``); ``bool`` is
      refused.
    - Anything else is read as text: white space (spaces, no-break spaces)
      and apostrophes (``1'234.50``) are taken out, a currency mark from
      ``currencies`` may lead (after an optional sign) or trail, and an
      amount in parentheses is negative (``(12,50)`` is ``-12.50``).
    - With ``decimal_separator=None`` the notation is guessed: with both
      ``,`` and ``.`` the last one is the decimal separator; a single
      ``,`` is a decimal comma (``1,5`` is ``1.5``); a repeated ``,`` or
      ``.`` groups thousands (``1.234.567``). A single ``.`` is a decimal
      point, so ``1.234`` is ``1.234``. Pass ``","`` or ``"."`` when the
      notation is known: the other character is then always a thousands
      separator.

    NaN and infinities are refused, also as a ``Decimal`` or ``float``.

    Args:
        value: The amount.
        decimal_separator: ``","``, ``"."`` or ``None`` (guess).
        currencies: Currency marks to ignore (compared without case).

    Returns:
        The amount.

    Raises:
        ValueError: When ``value`` is no amount (empty text included), or
            ``decimal_separator`` is not ``","``, ``"."`` or ``None``.

    Examples:
        >>> conversion_parse_decimal("1,234.56")
        Decimal('1234.56')
        >>> conversion_parse_decimal("1 234,5")
        Decimal('1234.5')
        >>> conversion_parse_decimal("12.50", decimal_separator=",")
        Decimal('1250')
        >>> conversion_parse_decimal(0.1)
        Decimal('0.1')
        >>> conversion_parse_decimal("12abc")
        Traceback (most recent call last):
        ...
        ValueError: not a number: '12abc'
    """
    if decimal_separator not in (None, ",", "."):
        raise ValueError(
            f"decimal_separator must be ',', '.' or None, "
            f"not {decimal_separator!r}"
        )
    if isinstance(value, bool):
        raise ValueError(f"not a number: {value!r}")

    number: Decimal
    if isinstance(value, Decimal):
        number = value
    elif isinstance(value, int):
        number = Decimal(value)
    elif isinstance(value, float):
        number = Decimal(repr(value))
    else:
        parsed = _parse_text(str(value), decimal_separator, tuple(currencies))
        if parsed is None:
            raise ValueError(f"not a number: {value!r}")
        number = parsed

    if not number.is_finite():
        raise ValueError(f"not a finite number: {value!r}")
    return number


def _parse_text(
    value: str,
    decimal_separator: str | None,
    currencies: tuple[str, ...],
) -> Decimal | None:
    """Return the amount in ``value``, or ``None``."""
    text = "".join(value.split())
    for mark in _GROUPING:
        text = text.replace(mark, "")
    text = _strip_currency(text, currencies)
    negative = text.startswith("(") and text.endswith(")")
    if negative:
        text = _strip_currency(text[1:-1], currencies)
    if not _NUMBER.fullmatch(text):
        return None
    try:
        number = Decimal(_normalise(text, decimal_separator))
    except InvalidOperation:
        return None
    return -number if negative else number


# =============================================================================
# Exports
# =============================================================================

__all__: list[str] = ["DEFAULT_CURRENCIES", "conversion_parse_decimal"]
