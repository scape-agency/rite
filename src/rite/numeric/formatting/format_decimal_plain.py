# =============================================================================
# Docstring
# =============================================================================

"""
Format Decimal Plain
====================

Write a number in plain decimal notation: no exponent, no trailing zeros.

"""

# =============================================================================
# Imports
# =============================================================================


# Import | Future
from __future__ import annotations

# Import | Standard Library
from decimal import Decimal, InvalidOperation
from typing import Any

# =============================================================================
# Constants
# =============================================================================

#: The largest exponent written out (as many digits as Python's
#: int-to-text limit), so a value like ``1e999999999`` cannot make a
#: billion-character string.
_MAX_EXPONENT = 4300

# =============================================================================
# Functions
# =============================================================================


def format_decimal_plain(value: Any, *, unknown: str | None = None) -> str:
    """
    Write ``value`` as a plain decimal number.

    No exponent (``1E+3`` is ``1000``, ``1E-7`` is ``0.0000001``), no
    grouping, a dot as separator, no trailing zeros after it and no
    bare dot (``2.50`` is ``2.5``, ``3.0`` is ``3``); ``-0`` is
    ``0``. Exact for ``int`` and ``Decimal`` of any size; a ``float``
    is read through its shortest ``repr`` (``0.1`` is ``0.1``). For
    machine-read payloads (billing APIs, query strings, CSV).

    Args:
        value: An ``int``, ``float``, ``Decimal`` or numeric text.
        unknown: The text for something that is not a finite number
            (``None``, junk, ``bool``, NaN, infinities, and numbers
            whose exponent is beyond 4300, which would take that many
            digits); ``None`` raises ``ValueError`` instead.

    Returns:
        The number as text.

    Raises:
        ValueError: For a value that is not a finite number, when
            ``unknown`` is ``None``.

    Examples:
        >>> from decimal import Decimal
        >>> format_decimal_plain(2.50)
        '2.5'
        >>> format_decimal_plain(Decimal("1E+3"))
        '1000'
        >>> format_decimal_plain("1e-7")
        '0.0000001'
        >>> format_decimal_plain("inf", unknown="")
        ''
    """
    number = _decimal(value)
    if (
        number is None
        or not number.is_finite()
        or abs(number.adjusted()) > _MAX_EXPONENT
    ):
        if unknown is None:
            raise ValueError(f"not a finite number: {value!r}")
        return unknown
    text = format(number, "f")
    if "." in text:
        text = text.rstrip("0").rstrip(".")
    if text == "-0":
        text = "0"
    return text


def _decimal(value: Any) -> Decimal | None:
    """Return ``value`` as a ``Decimal``, or ``None``."""
    if isinstance(value, bool):
        return None
    if isinstance(value, float):
        value = repr(value)
    try:
        return Decimal(value.strip() if isinstance(value, str) else value)
    except (InvalidOperation, TypeError, ValueError):
        return None


# =============================================================================
# Exports
# =============================================================================

__all__: list[str] = ["format_decimal_plain"]
