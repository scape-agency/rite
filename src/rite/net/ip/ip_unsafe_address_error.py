# =============================================================================
# Docstring
# =============================================================================

"""
Unsafe Address Error
====================

The error raised when an outbound URL or host is refused (SSRF guard).

Examples
--------
>>> from rite.net.ip import UnsafeAddressError
>>> issubclass(UnsafeAddressError, ValueError)
True

"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# =============================================================================
# Classes
# =============================================================================


class UnsafeAddressError(ValueError):
    """
    An outbound URL or host is refused.

    Raised by :func:`rite.net.ip.ip_resolve_public`,
    :func:`rite.net.url.url_check_outbound` and
    :func:`rite.net.request.request_open_public` for a malformed URL, a
    scheme other than http(s), user information, a host that does not
    resolve or resolves to a non-public address.

    Example:
        >>> raise UnsafeAddressError("no host")
        Traceback (most recent call last):
        ...
        rite.net.ip.ip_unsafe_address_error.UnsafeAddressError: no host
    """


# =============================================================================
# Exports
# =============================================================================

__all__: list[str] = ["UnsafeAddressError"]
