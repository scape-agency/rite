# =============================================================================
# Docstring
# =============================================================================

"""
Port Validator
==============

Validate port number.

Examples
--------
>>> from rite.net.validation import validation_is_port
>>> validation_is_port(8080)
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
# Functions
# =============================================================================


def validation_is_port(port: Any) -> bool:
    """
    Validate port number.

    Args:
        port: Port number, as an int or ASCII digits (``"8080"``).

    Returns:
        True if valid port (1-65535).

    Examples:
        >>> validation_is_port(80)
        True
        >>> validation_is_port("8080")
        True
        >>> validation_is_port(0)
        False
        >>> validation_is_port(70000)
        False
        >>> validation_is_port(True)
        False

    Notes:
        Valid range: 1-65535. Booleans, floats, signs and whitespace are
        refused.
    """
    if isinstance(port, bool):
        return False
    if isinstance(port, str):
        if not (port.isascii() and port.isdigit()) or len(port) > 5:
            return False
        port = int(port)
    if not isinstance(port, int):
        return False
    return 1 <= port <= 65535


# =============================================================================
# Exports
# =============================================================================

__all__: list[str] = ["validation_is_port"]
