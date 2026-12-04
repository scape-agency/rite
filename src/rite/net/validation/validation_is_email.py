# =============================================================================
# Docstring
# =============================================================================

"""
Email Validator
===============

Validate email address format.

Examples
--------
>>> from rite.net.validation import validation_is_email
>>> validation_is_email("user@example.com")
True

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

#: The address pattern (whole-string match).
EMAIL_PATTERN: re.Pattern[str] = re.compile(
    r"[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}"
)

# =============================================================================
# Functions
# =============================================================================


def validation_is_email(email: Any) -> bool:
    r"""
    Validate email address format.

    Args:
        email: Email address to validate (non-text gives ``False``).

    Returns:
        True if valid email format.

    Examples:
        >>> validation_is_email("user@example.com")
        True
        >>> validation_is_email("invalid.email")
        False
        >>> validation_is_email("test+tag@domain.co.uk")
        True
        >>> validation_is_email("user@example.com\n")
        False

    Notes:
        ASCII-only pattern, matched against the whole string (a trailing
        newline is refused). Does not verify that the address exists.
    """
    if not isinstance(email, str):
        return False
    return EMAIL_PATTERN.fullmatch(email) is not None


# =============================================================================
# Exports
# =============================================================================

__all__: list[str] = ["validation_is_email"]
