# =============================================================================
# Docstring
# =============================================================================

"""
Text Is ISBN
============

Check an ISBN-10 or ISBN-13, check digit included.

"""

# =============================================================================
# Imports
# =============================================================================


# Import | Future
from __future__ import annotations

# Import | Standard Library
import re
from typing import Any

# =============================================================================
# Constants
# =============================================================================

#: Hyphens and spaces between the groups.
_GROUPING = re.compile(r"[ -]")

#: Nine digits and a check digit or ``X``.
_ISBN10 = re.compile(r"[0-9]{9}[0-9X]")

#: An EAN-13 in the Bookland ranges 978 and 979.
_ISBN13 = re.compile(r"97[89][0-9]{10}")

#: The longest text read (a grouped ISBN-13 is 17 characters).
_MAX_LENGTH = 64

# =============================================================================
# Functions
# =============================================================================


def text_is_isbn(value: Any) -> bool:
    r"""
    Return whether ``value`` is a valid ISBN-10 or ISBN-13.

    Hyphens and spaces between the groups and white space around
    the number are ignored; the ISBN-10 check digit may be ``X`` or
    ``x``. Only ASCII digits count (``re.ASCII``-style ``[0-9]``,
    not ``\d``, which takes Arabic-Indic and other digits), the
    whole text must match (no trailing newline), an ISBN-13 starts
    with 978 or 979, and the check digit must be right.

    Args:
        value: The text (anything that is not a string gives
            ``False``).

    Returns:
        Whether it is an ISBN.

    Examples:
        >>> text_is_isbn("978-0-306-40615-7")
        True
        >>> text_is_isbn("0-306-40615-2")
        True
        >>> text_is_isbn("0-306-40615-3")
        False
    """
    if not isinstance(value, str) or len(value) > _MAX_LENGTH:
        return False
    text = _GROUPING.sub("", value.strip()).upper()
    if _ISBN10.fullmatch(text):
        digits = [10 if char == "X" else int(char) for char in text]
        total = sum(weight * d for weight, d in zip(range(10, 0, -1), digits))
        return total % 11 == 0
    if _ISBN13.fullmatch(text):
        total = sum(
            int(char) * (3 if index % 2 else 1)
            for index, char in enumerate(text)
        )
        return total % 10 == 0
    return False


# =============================================================================
# Exports
# =============================================================================

__all__: list[str] = ["text_is_isbn"]
