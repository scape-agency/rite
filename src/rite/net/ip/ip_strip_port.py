# =============================================================================
# Docstring
# =============================================================================

"""
IP Strip Port
=============

Remove a ``:port`` suffix (and IPv6 brackets) from an address.

Examples
--------
>>> from rite.net.ip import ip_strip_port
>>> ip_strip_port("89.19.63.96:49342")
'89.19.63.96'

"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# =============================================================================
# Functions
# =============================================================================


def ip_strip_port(value: str | None) -> str:
    """
    Remove a trailing ``:port`` suffix from an address, if present.

    Proxies emit ``X-Forwarded-For`` entries in ``ip:port`` form, which an
    ``inet`` column rejects and which defeats per-IP rate limiting (the
    ephemeral port varies per connection). IPv6 is preserved: bare
    addresses keep their colons, and ``[::1]`` / ``[::1]:443`` are
    unwrapped. The result is not validated (see :func:`ip_parse`).

    Args:
        value: A raw address, optionally carrying a ``:port`` suffix
            (``None`` gives ``""``).

    Returns:
        The address with any port removed, stripped of whitespace.

    Example:
        >>> ip_strip_port("[::1]:443")
        '::1'
        >>> ip_strip_port("2001:db8::1")
        '2001:db8::1'
    """
    text = (value or "").strip()
    if not text:
        return text
    # Bracketed IPv6, with or without a port: ``[::1]`` / ``[::1]:443``.
    if text.startswith("["):
        return text[1:].split("]", 1)[0].strip()
    # IPv4 with a port has exactly one colon; bare IPv6 has several.
    if text.count(":") == 1:
        return text.split(":", 1)[0].strip()
    return text


# =============================================================================
# Exports
# =============================================================================

__all__: list[str] = ["ip_strip_port"]
