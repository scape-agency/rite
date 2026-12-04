# =============================================================================
# Docstring
# =============================================================================

"""
HTTP Status Codes
=================

HTTP status code constants and utilities.

Examples
--------
>>> from rite.net.http import http_status_code
>>> http_status_code(200)
'OK'

"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Standard Library
from http import HTTPStatus
from typing import Any

# =============================================================================
# Functions
# =============================================================================


def http_status_code(code: Any, default: str | None = None) -> str | None:
    """
    Get the reason phrase of an HTTP status code.

    Args:
        code: HTTP status code.
        default: Returned for an unknown code or a non-integer (a bool,
            text, ``None``).

    Returns:
        The reason phrase, or ``default``.

    Examples:
        >>> http_status_code(200)
        'OK'
        >>> http_status_code(404)
        'Not Found'
        >>> http_status_code(799) is None
        True
        >>> http_status_code(799, default="799")
        '799'

    Notes:
        Uses http.HTTPStatus from standard library.
    """
    if isinstance(code, bool) or not isinstance(code, int):
        return default
    try:
        return HTTPStatus(code).phrase
    except ValueError:
        return default


# =============================================================================
# Exports
# =============================================================================

__all__: list[str] = ["http_status_code"]
