# =============================================================================
# Docstring
# =============================================================================

"""
Hash Unit Interval
==================

Stable pseudo-random number in ``[0, 1)`` from a seed and keys.

Examples
--------
>>> from rite.crypto.hash import hash_unit_interval
>>> hash_unit_interval(7, "a")
0.5554517900382977

"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Standard Library
import hashlib
import math

# =============================================================================
# Constants
# =============================================================================

# Largest float below 1.0: the top of the half-open interval.
_BELOW_ONE: float = math.nextafter(1.0, 0.0)

# =============================================================================
# Functions
# =============================================================================


def hash_unit_interval(*parts: object) -> float:
    """
    Return a number in ``[0, 1)`` derived from SHA-256 of ``parts``.

    The ``str()`` of every part is joined with ``"|"`` and hashed; the
    first 8 bytes of the digest, read big-endian, are divided by
    ``2**64``. The same parts give the same number on every platform and
    Python version, so it suits seeded procedural layouts and stable
    sampling. Not for security.

    Note:
        Parts are joined with ``"|"``, so ``("a|b",)`` and ``("a", "b")``
        give the same number; keep ``"|"`` out of the parts when that
        matters. The rare digest that would round to ``1.0`` returns the
        largest float below ``1.0`` instead.

    Args:
        *parts: A seed and any keys that tell draws apart (index,
            label, ...).

    Returns:
        A float ``x`` with ``0.0 <= x < 1.0``.

    Example:
        >>> hash_unit_interval(7, "a") == hash_unit_interval(7, "a")
        True
        >>> 0.0 <= hash_unit_interval("seed", 3) < 1.0
        True
    """
    text = "|".join(str(part) for part in parts)
    digest = hashlib.sha256(text.encode("utf-8", "surrogatepass")).digest()
    value = int.from_bytes(digest[:8], "big") / 2**64
    return min(value, _BELOW_ONE)


# =============================================================================
# Module Exports
# =============================================================================

__all__: list[str] = [
    "hash_unit_interval",
]
