# =============================================================================
# Docstring
# =============================================================================

"""
IPv6 Validator
==============

Validate IPv6 address format.

Examples
--------
>>> from rite.net.validation import validation_is_ipv6
>>> validation_is_ipv6("2001:db8::1")
True

"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Standard Library
import ipaddress
from typing import Any

# =============================================================================
# Functions
# =============================================================================


def validation_is_ipv6(ip: Any, *, allow_zone: bool = False) -> bool:
    """
    Validate IPv6 address format.

    Args:
        ip: IP address string (non-text gives ``False``). No brackets, no
            port, no surrounding whitespace.
        allow_zone: Accept a zone suffix (``fe80::1%eth0``).

    Returns:
        True if valid IPv6 address.

    Examples:
        >>> validation_is_ipv6("::1")
        True
        >>> validation_is_ipv6("::ffff:192.0.2.1")
        True
        >>> validation_is_ipv6("[::1]")
        False
        >>> validation_is_ipv6("fe80::1%eth0")
        False
        >>> validation_is_ipv6("fe80::1%eth0", allow_zone=True)
        True
        >>> validation_is_ipv6("192.0.2.1")
        False
    """
    if not isinstance(ip, str):
        return False
    if "%" in ip and not allow_zone:
        return False
    try:
        ipaddress.IPv6Address(ip)
    except ValueError:
        return False
    return True


# =============================================================================
# Exports
# =============================================================================

__all__: list[str] = ["validation_is_ipv6"]
