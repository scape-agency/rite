# =============================================================================
# Docstring
# =============================================================================

"""
Environment Boolean
===================

Read a boolean flag from the environment.

"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Standard Library
import os

# =============================================================================
# Constants
# =============================================================================

_TRUE_WORDS: frozenset[str] = frozenset({"1", "true", "yes", "on"})
_FALSE_WORDS: frozenset[str] = frozenset({"0", "false", "no", "off"})

# =============================================================================
# Functions
# =============================================================================


def env_bool(
    name: str,
    default: bool = False,
    *,
    blank_is_unset: bool = False,
    strict: bool = False,
) -> bool:
    """
    Read a boolean from the environment variable ``name``.

    "1", "true", "yes" and "on" (any case, surrounding whitespace ignored)
    are true; any other set value, including "False" and "", is false.
    Unset falls back to ``default``. With ``blank_is_unset`` an empty or
    whitespace value falls back to ``default`` too. With ``strict`` only
    "0", "false", "no" and "off" read as false and any other word raises,
    so a typo (``DEBUG=treu``) fails the boot instead of reading as false.

    Args:
        name: Environment variable name.
        default: Value when the variable is unset.
        blank_is_unset: Treat an empty value as unset.
        strict: Raise on a value that is neither a true nor a false word.

    Returns:
        The flag.

    Raises:
        ValueError: With ``strict``, when the value is not a boolean word.

    Example:
        >>> import os
        >>> os.environ["RITE_DOC_FLAG"] = " Yes "
        >>> env_bool("RITE_DOC_FLAG")
        True
        >>> os.environ["RITE_DOC_FLAG"] = ""
        >>> env_bool("RITE_DOC_FLAG", True)
        False
        >>> env_bool("RITE_DOC_FLAG", True, blank_is_unset=True)
        True
        >>> env_bool("RITE_DOC_UNSET")
        False
    """
    value = os.environ.get(name)
    if value is None or (blank_is_unset and not value.strip()):
        return default
    word = value.strip().lower()
    if word in _TRUE_WORDS:
        return True
    if strict and word not in _FALSE_WORDS:
        raise ValueError(
            f"{name}={value!r} is not a boolean "
            "(use 1/0, true/false, yes/no, on/off)"
        )
    return False


# =============================================================================
# Module Exports
# =============================================================================

__all__: list[str] = ["env_bool"]
