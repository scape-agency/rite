# =============================================================================
# Docstring
# =============================================================================

"""
Random String
=============

Cryptographically secure random string from an alphabet.

Examples
--------
>>> from rite.crypto.random import random_string
>>> len(random_string(8))
8

"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Standard Library
import secrets
import string

# =============================================================================
# Constants
# =============================================================================

_DEFAULT_ALPHABET: str = string.ascii_letters + string.digits

# =============================================================================
# Functions
# =============================================================================


def random_string(
    length: int = 32,
    alphabet: str = _DEFAULT_ALPHABET,
    *,
    group_size: int = 0,
    separator: str = "-",
) -> str:
    """
    Return ``length`` random characters drawn from ``alphabet``.

    Every character is drawn with ``secrets.choice``, so the result is
    fit for tokens, join codes and short IDs. With ``group_size`` the
    characters are split into groups joined by ``separator`` (e.g.
    ``"ABCD-EFGH"``); the separators do not count towards ``length``.
    Uniqueness checks against a store stay with the caller.

    Args:
        length: Number of random characters; must be at least 1 (an
            empty code would match an empty submission).
        alphabet: Characters to draw from (default ASCII letters and
            digits). Must be non-empty without repeated characters,
            since a repeat would make that character more likely.
        group_size: Characters per group; ``0`` means no grouping.
        separator: Text placed between groups.

    Returns:
        The random string.

    Raises:
        ValueError: ``length`` < 1, ``group_size`` < 0, or ``alphabet``
            is empty or repeats a character.

    Example:
        >>> code = random_string(5, "ABCDEFGHJKLMNPQRSTUVWXYZ23456789")
        >>> len(code)
        5
        >>> grouped = random_string(8, "0123456789", group_size=4)
        >>> len(grouped), grouped[4]
        (9, '-')
    """
    if length < 1:
        raise ValueError(f"length must be at least 1, got {length}")
    if group_size < 0:
        raise ValueError(f"group_size must not be negative, got {group_size}")
    if not alphabet:
        raise ValueError("alphabet must not be empty")
    if len(set(alphabet)) != len(alphabet):
        raise ValueError("alphabet must not repeat characters")
    chars = "".join(secrets.choice(alphabet) for _ in range(length))
    if not group_size:
        return chars
    return separator.join(
        chars[start : start + group_size]
        for start in range(0, length, group_size)
    )


# =============================================================================
# Module Exports
# =============================================================================

__all__: list[str] = [
    "random_string",
]
