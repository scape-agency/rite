# =============================================================================
# Docstring
# =============================================================================

"""
Power Function
==============

Raise a number to a power.

Examples
--------
>>> from rite.numeric.math import math_pow
>>> math_pow(2, 3)
8.0

"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Standard Library
import math

# =============================================================================
# Functions
# =============================================================================


def math_pow(base: float, exponent: float) -> float:
    """
    Raise a number to a power.

    Args:
        base: Base number.
        exponent: Exponent.

    Returns:
        ``base`` to the power ``exponent``, always a float.

    Raises:
        ValueError: For a negative base with a fractional exponent (no
            real result; ``**`` would return a complex number) and for
            ``0`` to a negative power.
        OverflowError: When the result is too large for a float.

    Examples:
        >>> math_pow(2, 3)
        8.0
        >>> math_pow(5, 2)
        25.0
        >>> math_pow(2, -1)
        0.5

    Notes:
        Uses ``math.pow``, so the result is a real float.
    """
    return math.pow(base, exponent)


# =============================================================================
# Exports
# =============================================================================

__all__: list[str] = ["math_pow"]
