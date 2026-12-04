# =============================================================================
# Docstring
# =============================================================================

"""
Environment Get
===============

Get environment variable value.

Examples
--------
>>> from rite.system.environment import env_get
>>> env_get("PATH")

"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Standard Library
import os
from typing import overload

# =============================================================================
# Functions
# =============================================================================


# A str default gives a str.
@overload
def env_get(key: str, default: str, *, strip: bool = True) -> str: ...


# No default may give None.
@overload
def env_get(
    key: str, default: None = None, *, strip: bool = True
) -> str | None: ...


def env_get(
    key: str, default: str | None = None, *, strip: bool = True
) -> str | None:
    """
    Get an environment variable as text.

    By default the value is stripped and a blank (empty or whitespace-only)
    value counts as unset, so deployments that pass ``NAME=${NAME}`` (set
    but empty) get ``default`` too. With ``strip=False`` the raw value is
    returned and only an unset variable gives ``default``.

    Args:
        key: Environment variable name.
        default: Value when the variable is unset (or blank, see above).
        strip: Strip whitespace and treat blank as unset (default True).

    Returns:
        The value, or ``default``.

    Example:
        >>> import os
        >>> os.environ["RITE_DOC_NAME"] = "  web  "
        >>> env_get("RITE_DOC_NAME")
        'web'
        >>> env_get("RITE_DOC_NAME", strip=False)
        '  web  '
        >>> os.environ["RITE_DOC_NAME"] = ""
        >>> env_get("RITE_DOC_NAME", "fallback")
        'fallback'
        >>> env_get("RITE_DOC_MISSING") is None
        True
    """
    value = os.environ.get(key)
    if value is None:
        return default
    if not strip:
        return value
    value = value.strip()
    return value or default


# =============================================================================
# Module Exports
# =============================================================================

__all__: list[str] = ["env_get"]
