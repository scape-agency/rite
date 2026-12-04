# =============================================================================
# Docstring
# =============================================================================

"""
Decimal Converter
=================

Convert value to Decimal type.

Examples
--------
>>> from rite.numeric.conversion import conversion_to_decimal
>>> conversion_to_decimal("3.14")
Decimal('3.14')

"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Standard Library
from decimal import Decimal, InvalidOperation, localcontext
from typing import Any

# =============================================================================
# Constants
# =============================================================================

#: Most digits a quantized result may need; beyond it the value is refused.
_MAX_DIGITS = 10_000

_EMPTY = frozenset({"", "none", "null"})

# =============================================================================
# Functions
# =============================================================================


def conversion_to_decimal(
    value: Any,
    default: Decimal | None = None,
    *,
    places: int | None = None,
    finite: bool = True,
) -> Decimal | None:
    """
    Convert value to Decimal type. The one Decimal converter of rite.

    - ``Decimal`` → returned as it is (quantized with ``places``).
    - ``int`` → exact.
    - ``float`` → read from its shortest ``repr``, so ``0.1`` is
      ``Decimal('0.1')`` and not the binary expansion.
    - ``str`` → trimmed and parsed; ``""``, ``"none"`` and ``"null"``
      (any case) count as missing.
    - ``None``, booleans, unparsable text and other types → ``default``.

    Args:
        value: Value to convert.
        default: Value returned when ``value`` cannot be converted.
        places: Quantize the result to this many decimal places (half to
            even); ``0`` or a negative number gives a whole number. A
            value needing more than 10,000 digits gives ``default``.
        finite: Return ``default`` for ``NaN`` and ``Infinity``; with
            ``False`` they come back as they are (never quantized).

    Returns:
        The Decimal, or ``default``.

    Examples:
        >>> conversion_to_decimal("3.14")
        Decimal('3.14')
        >>> conversion_to_decimal(0.1)
        Decimal('0.1')
        >>> conversion_to_decimal(" 2.5 ", places=3)
        Decimal('2.500')
        >>> conversion_to_decimal("NaN") is None
        True
        >>> conversion_to_decimal("invalid", Decimal("0"))
        Decimal('0')
    """
    if value is None or isinstance(value, bool):
        return default

    number: Decimal
    if isinstance(value, Decimal):
        number = value
    elif isinstance(value, int):
        number = Decimal(value)
    elif isinstance(value, float):
        number = Decimal(repr(value))
    elif isinstance(value, str):
        text = value.strip()
        if text.lower() in _EMPTY:
            return default
        try:
            number = Decimal(text)
        except InvalidOperation:
            return default
    else:
        return default

    if not number.is_finite():
        return default if finite else number

    if places is None:
        return number

    digits = max(28, number.adjusted() + max(places, 0) + 2)
    if digits > _MAX_DIGITS:
        return default
    with localcontext(prec=digits):
        return number.quantize(Decimal(1).scaleb(-max(places, 0)))


# =============================================================================
# Exports
# =============================================================================

__all__: list[str] = ["conversion_to_decimal"]
