# =============================================================================
# Docstring
# =============================================================================

"""
Decimal Formatting
==================

Write a number with a fixed number of decimals and locale separators,
without the host-dependent ``locale`` module.

Examples
--------
>>> from rite.numeric.formatting import format_decimal
>>> format_decimal(1234.5, 2)
'1,234.50'
>>> format_decimal(1234.5, 2, "nl")
'1.234,50'

"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Standard Library
from decimal import Decimal, InvalidOperation, localcontext, ROUND_HALF_UP
from typing import Any

# Import | Local Modules
from .format_number_locale import format_number_locale
from .number_locale import NumberLocale

# =============================================================================
# Constants
# =============================================================================

#: Most digits a formatted number may have; beyond it the value is refused.
_MAX_DIGITS = 10_000

# =============================================================================
# Functions
# =============================================================================


def _to_decimal(value: Any, lenient: bool) -> Decimal | None:
    """
    Read ``value`` as a Decimal (a float through its ``repr``).

    With ``lenient``, ``None`` when it is not a number at all; else a
    ``TypeError`` (wrong type) or ``ValueError`` (text that is no number).
    """
    if lenient and isinstance(value, str) and not value.strip():
        return None
    if isinstance(value, bool) or not isinstance(
        value, (int, float, Decimal, str)
    ):
        if lenient:
            return None
        raise TypeError(f"Cannot format as a number: {value!r}")
    if isinstance(value, float):
        return Decimal(repr(value))
    if isinstance(value, str):
        try:
            return Decimal(value.strip())
        except InvalidOperation:
            if lenient:
                return None
            raise ValueError(f"Not a number: {value!r}") from None
    return Decimal(value)


def format_decimal(
    value: Any,
    places: int,
    locale: str | NumberLocale = "en",
    *,
    shift: int = 0,
    unknown: str | None = None,
    trim: bool = False,
) -> str:
    """
    Write ``value`` times 10^``shift`` rounded to ``places`` decimals.

    Rounding is half away from zero on the number as written: a float is
    read from its shortest ``repr``, so ``0.125`` gives ``0.13``. The
    whole part is grouped by thousands once it has ``3 + min_group``
    digits. A value that rounds to zero carries no minus sign.

    Args:
        value: An int, float, Decimal or numeric text.
        places: Decimals to write (``0`` for none; must not be negative).
        locale: A locale tag (see :func:`format_number_locale`) or a
            :class:`NumberLocale`.
        shift: Power of ten to multiply by first (``2`` for percent).
        unknown: Text for a value that is not a finite number (``None``,
            ``""``, a bool, text that is no number, NaN, an infinity),
            e.g. ``"–"``, instead of raising.
        trim: Drop trailing zeros of the decimals (``places`` is then the
            most), and the separator with them.

    Returns:
        The formatted number.

    Raises:
        ValueError: For ``places < 0``, and, without ``unknown``, for a
            value that is not a finite number or needs more than 10,000
            digits.
        TypeError: Without ``unknown``, for a value of an unsupported
            type.

    Examples:
        >>> format_decimal(0.125, 2)
        '0.13'
        >>> format_decimal(-0.001, 2)
        '0.00'
        >>> format_decimal(1450, 0, "es")
        '1450'
        >>> format_decimal(2.50, 2, trim=True)
        '2.5'
        >>> format_decimal(None, 2, unknown="-")
        '-'
    """
    if places < 0:
        raise ValueError(f"places must not be negative, not {places}")
    loc = format_number_locale(locale)
    number = _to_decimal(value, unknown is not None)
    if number is None:
        return unknown  # type: ignore[return-value]
    if not number.is_finite():
        if unknown is not None:
            return unknown
        raise ValueError(f"Cannot format a non-finite number: {value!r}")

    precision = max(28, number.adjusted() + shift + places + 2)
    if precision > _MAX_DIGITS:
        if unknown is not None:
            return unknown
        raise ValueError(f"Number too large to format: {value!r}")
    with localcontext(prec=precision):
        rounded = number.scaleb(shift).quantize(
            Decimal(1).scaleb(-places), ROUND_HALF_UP
        )

    whole, _, fraction = f"{abs(rounded):f}".partition(".")
    if trim:
        fraction = fraction.rstrip("0")
    if len(whole) >= 3 + loc.min_group:
        groups: list[str] = []
        while len(whole) > 3:
            groups.insert(0, whole[-3:])
            whole = whole[:-3]
        whole = loc.group.join([whole, *groups])
    text = whole + (loc.decimal + fraction if fraction else "")
    return f"-{text}" if rounded < 0 else text


# =============================================================================
# Exports
# =============================================================================

__all__: list[str] = ["format_decimal"]
