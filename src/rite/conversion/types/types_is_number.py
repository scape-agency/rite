# =============================================================================
# Docstring
# =============================================================================

"""
Types Is Number Module
======================

Tell a real ``int`` or ``float`` from a ``bool`` and everything else.

"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Standard Library
from typing import Any, TypeGuard

# =============================================================================
# Functions
# =============================================================================


def types_is_number(value: Any) -> TypeGuard[int | float]:
    """
    Return whether ``value`` is an ``int`` or a ``float`` but not a ``bool``.

    ``bool`` is a subclass of ``int``, so ``isinstance(True, int)`` holds;
    this check rejects it. NaN and infinities are floats and pass (see
    :func:`types_to_finite_float`); strings, ``Decimal`` and ``None`` do
    not. As a ``TypeGuard`` it narrows the type for a type checker.

    Args:
        value: Anything.

    Returns:
        ``True`` for an ``int`` or ``float`` (or a subclass) that is not
        a ``bool``.

    Examples:
        >>> types_is_number(3)
        True
        >>> types_is_number(2.5)
        True
        >>> types_is_number(True)
        False
        >>> types_is_number("3")
        False
    """
    return isinstance(value, (int, float)) and not isinstance(value, bool)


# =============================================================================
# Module Exports
# =============================================================================

__all__: list[str] = ["types_is_number"]
