# =============================================================================
# Docstring
# =============================================================================

"""
HTTP Bearer Token
=================

The token of a ``Bearer`` ``Authorization`` header.

Examples
--------
>>> from rite.net.http import http_bearer_token
>>> http_bearer_token("Bearer abc.def")
'abc.def'

"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Standard Library
from typing import Any

# Import | Local Modules
from .http_parse_authorization import http_parse_authorization

# =============================================================================
# Functions
# =============================================================================


def http_bearer_token(header: Any) -> str:
    """
    Return the token of a ``Bearer`` ``Authorization`` header, or ``""``.

    The scheme is matched case-insensitively and as a whole word
    (``Bearerx`` is not ``Bearer``). Compare the token against the
    expected one with ``hmac.compare_digest``, never ``==``.

    Args:
        header: The ``Authorization`` header value.

    Returns:
        The token, or ``""`` for another scheme or no header.

    Example:
        >>> http_bearer_token("bearer   tok ")
        'tok'
        >>> http_bearer_token("Basic dXNlcjpwYXNz")
        ''
    """
    scheme, credentials = http_parse_authorization(header)
    return credentials if scheme == "bearer" else ""


# =============================================================================
# Exports
# =============================================================================

__all__: list[str] = ["http_bearer_token"]
