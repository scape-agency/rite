# =============================================================================
# Docstring
# =============================================================================

"""
Email Domain
============

The normalised (lower-case ASCII) domain of an email address.

Examples
--------
>>> from rite.net.email import email_domain
>>> email_domain("ann@Bücher.Example")
'xn--bcher-kva.example'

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


def email_domain(email: Any) -> str:
    """
    Return the lower-case ASCII (IDNA) domain of ``email``, or ``""``.

    The domain follows the last ``@``. A trailing dot is dropped; a domain
    with whitespace, slashes, colons, ``@``, brackets or control
    characters, or one IDNA cannot encode, counts as none.

    Args:
        email: The address (``None`` and non-text give ``""``).

    Returns:
        The domain, or ``""`` when there is none.

    Example:
        >>> email_domain("Ann@Example.ORG.")
        'example.org'
        >>> email_domain("ann@[192.0.2.1]")
        ''
        >>> email_domain("not an address")
        ''
    """
    if not isinstance(email, str) or "@" not in email:
        return ""
    domain = email.strip().rsplit("@", 1)[1].strip().lower().rstrip(".")
    if not domain or any(
        char in "/:@[]\\"
        or char.isspace()
        or ord(char) < 32
        or ord(char) == 127
        for char in domain
    ):
        return ""
    try:
        return domain.encode("idna").decode("ascii")
    except UnicodeError:
        return ""


# =============================================================================
# Exports
# =============================================================================

__all__: list[str] = ["email_domain"]
