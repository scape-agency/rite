# =============================================================================
# Docstring
# =============================================================================

"""
IP Address Validator
====================

Validate IPv4 address format.

Examples
--------
>>> from rite.net.validation import validation_is_ipv4
>>> validation_is_ipv4("192.168.1.1")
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


def validation_is_ipv4(ip: Any) -> bool:
    """
    Validate IPv4 address format.

    Args:
        ip: IP address string (non-text, such as an int, gives ``False``).

    Returns:
        True if valid IPv4 address.

    Examples:
        >>> validation_is_ipv4("192.168.1.1")
        True
        >>> validation_is_ipv4("256.1.1.1")
        False
        >>> validation_is_ipv4("not an ip")
        False
        >>> validation_is_ipv4(3232235777)
        False

    Notes:
        Uses ipaddress module from standard library: dotted-quad only, no
        leading zeros, no port, no surrounding whitespace.
    """
    if not isinstance(ip, str):
        return False
    try:
        ipaddress.IPv4Address(ip)
    except ValueError:
        return False
    return True


# =============================================================================
# Exports
# =============================================================================

__all__: list[str] = ["validation_is_ipv4"]
