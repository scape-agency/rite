# =============================================================================
# Docstring
# =============================================================================

"""
Email Split
===========

Split an email address into its local part and domain.

Examples
--------
>>> from rite.net.email import email_split
>>> email_split("Ann@Example.org")
('Ann', 'example.org')

"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Standard Library
from typing import Any

# =============================================================================
# Functions
# =============================================================================


def email_split(email: Any) -> tuple[str, str] | None:
    """
    Split ``email`` on its last ``@`` into ``(local, domain)``.

    The domain follows the *last* ``@`` (a quoted local part may hold
    one). The local part keeps its case (it may be case-sensitive); the
    domain is lower-cased and loses a trailing dot. The address is not
    validated (see :func:`rite.net.validation.validation_is_email`).

    Args:
        email: The address (``None`` and non-text give ``None``).

    Returns:
        ``(local, domain)``, or ``None`` when either part is empty.

    Example:
        >>> email_split('"a@b"@example.org')
        ('"a@b"', 'example.org')
        >>> email_split("no-at-sign") is None
        True
    """
    if not isinstance(email, str):
        return None
    local, separator, domain = email.strip().rpartition("@")
    domain = domain.strip().lower().rstrip(".")
    if not separator or not local or not domain:
        return None
    return local, domain


# =============================================================================
# Exports
# =============================================================================

__all__: list[str] = ["email_split"]
