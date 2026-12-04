# =============================================================================
# Docstring
# =============================================================================

"""
Environment Integer
===================

Read a whole number from the environment.

"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Standard Library
import os
import re

# =============================================================================
# Constants
# =============================================================================

# ASCII digits only: int() would also take "1_000" and other scripts' digits.
_WHOLE = re.compile(r"[+-]?[0-9]+")

# =============================================================================
# Functions
# =============================================================================


def env_int(
    name: str,
    default: int,
    *,
    minimum: int | None = None,
    strict: bool = False,
) -> int:
    """
    Read a whole number from the environment variable ``name``.

    Unset, blank or not a whole number gives ``default``. With ``strict``
    a set value that is not a whole number raises instead, so a typo fails
    the boot. With ``minimum`` a smaller value (parsed or default) is
    raised to ``minimum``. Only ASCII digits with an optional sign are
    accepted (no ``1_000``, no ``1.0``).

    Args:
        name: Environment variable name.
        default: Value when the variable is unset, blank or invalid.
        minimum: Lowest value returned.
        strict: Raise on a set value that is not a whole number.

    Returns:
        The number.

    Raises:
        ValueError: With ``strict``, when the value is not a whole number.

    Example:
        >>> import os
        >>> os.environ["RITE_DOC_WORKERS"] = " 4 "
        >>> env_int("RITE_DOC_WORKERS", 1)
        4
        >>> os.environ["RITE_DOC_WORKERS"] = "four"
        >>> env_int("RITE_DOC_WORKERS", 1)
        1
        >>> env_int("RITE_DOC_UNSET", -3, minimum=0)
        0
    """
    raw = os.environ.get(name, "").strip()
    value = default
    if raw:
        if _WHOLE.fullmatch(raw) and len(raw) <= 4000:
            value = int(raw)
        elif strict:
            raise ValueError(f"{name}={raw!r} is not a whole number")
    if minimum is not None and value < minimum:
        return minimum
    return value


# =============================================================================
# Module Exports
# =============================================================================

__all__: list[str] = ["env_int"]
