# =============================================================================
# Docstring
# =============================================================================

"""
HTTP Methods
============

Check if HTTP method is valid.

Examples
--------
>>> from rite.net.http import http_is_method
>>> http_is_method("GET")
True

"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Standard Library
from typing import Any

# =============================================================================
# Constants
# =============================================================================

#: The standard methods (RFC 9110 and RFC 5789 for PATCH).
VALID_HTTP_METHODS: frozenset[str] = frozenset(
    [
        "CONNECT",
        "DELETE",
        "GET",
        "HEAD",
        "OPTIONS",
        "PATCH",
        "POST",
        "PUT",
        "TRACE",
    ]
)

# =============================================================================
# Functions
# =============================================================================


def http_is_method(method: Any) -> bool:
    """
    Check if ``method`` is a standard HTTP method.

    Args:
        method: HTTP method to check (non-text gives ``False``).

    Returns:
        True if valid HTTP method.

    Examples:
        >>> http_is_method("GET")
        True
        >>> http_is_method("connect")
        True
        >>> http_is_method("INVALID")
        False

    Notes:
        Case-insensitive (``get`` is ``GET``), although methods are
        case-sensitive on the wire; surrounding whitespace is not allowed.
    """
    if not isinstance(method, str):
        return False
    return method.upper() in VALID_HTTP_METHODS


# =============================================================================
# Exports
# =============================================================================

__all__: list[str] = ["http_is_method", "VALID_HTTP_METHODS"]
