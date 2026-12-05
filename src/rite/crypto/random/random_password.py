# =============================================================================
# Docstring
# =============================================================================

"""
Random Password
===============

Generate a random password with at least one character of each
required class.

"""

# =============================================================================
# Imports
# =============================================================================


# Import | Future
from __future__ import annotations

# Import | Standard Library
from collections.abc import Sequence
import secrets
import string

# =============================================================================
# Constants
# =============================================================================

_DEFAULT_ALPHABET: str = string.ascii_letters + string.digits

#: The ``secrets`` generator, for the shuffle.
_RANDOM = secrets.SystemRandom()

# =============================================================================
# Functions
# =============================================================================


def random_password(
    length: int = 16,
    alphabet: str = _DEFAULT_ALPHABET,
    *,
    required: Sequence[str] = (),
) -> str:
    """
    Return a random password of exactly ``length`` characters.

    One character is drawn from each string in ``required`` (for
    "at least one digit, one upper-case letter, ..." rules), the rest
    from ``alphabet``, and the whole is shuffled; every draw uses the
    ``secrets`` module.

    Args:
        length: The password length.
        alphabet: The characters to fill with.
        required: Character classes that must each appear.

    Returns:
        The password.

    Raises:
        ValueError: When ``length`` is smaller than one or than the
            number of required classes, when a class is empty, or
            when ``alphabet`` is empty while characters are left to
            fill.

    Examples:
        >>> len(random_password(20))
        20
        >>> import string
        >>> password = random_password(8, required=(string.digits,))
        >>> any(char.isdigit() for char in password)
        True
    """
    if length < 1:
        raise ValueError(f"length must be at least 1, not {length}")
    if length < len(required):
        raise ValueError(
            f"length {length} is shorter than the {len(required)} "
            "required classes"
        )
    if any(not chars for chars in required):
        raise ValueError("a required character class is empty")
    if not alphabet and length > len(required):
        raise ValueError("alphabet is empty")
    chars = [secrets.choice(group) for group in required]
    chars += [secrets.choice(alphabet) for _ in range(length - len(chars))]
    _RANDOM.shuffle(chars)
    return "".join(chars)


# =============================================================================
# Exports
# =============================================================================

__all__: list[str] = ["random_password"]
