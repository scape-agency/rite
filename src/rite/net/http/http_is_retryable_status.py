# =============================================================================
# Docstring
# =============================================================================

"""
HTTP Is Retryable Status
========================

Decide whether an HTTP status means "try again later".

Examples
--------
>>> from rite.net.http import http_is_retryable_status
>>> http_is_retryable_status(503)
True
>>> http_is_retryable_status(404)
False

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

#: Request Timeout, Too Early, Too Many Requests and the transient 5xx.
RETRYABLE_STATUSES: frozenset[int] = frozenset(
    {408, 425, 429, 500, 502, 503, 504}
)

# =============================================================================
# Functions
# =============================================================================


def http_is_retryable_status(status: Any) -> bool:
    """
    Return whether a response with ``status`` may succeed when retried.

    True for :data:`RETRYABLE_STATUSES` and every other 5xx (a server
    error may be transient); false for 1xx-4xx otherwise, for codes
    outside 100-599 and for non-integers. Whether a non-idempotent request
    (``POST``) may be retried is the caller's call.

    Args:
        status: The HTTP status code.

    Returns:
        ``True`` when retrying later may work.

    Example:
        >>> http_is_retryable_status(429)
        True
        >>> http_is_retryable_status(501)
        True
        >>> http_is_retryable_status(600)
        False
    """
    if isinstance(status, bool) or not isinstance(status, int):
        return False
    return status in RETRYABLE_STATUSES or 500 <= status <= 599


# =============================================================================
# Exports
# =============================================================================

__all__: list[str] = ["RETRYABLE_STATUSES", "http_is_retryable_status"]
