# =============================================================================
# Docstring
# =============================================================================

"""
URL Host Matches
================

Check a host against exact names and ``*.domain`` wildcard patterns.

"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Standard Library
from collections.abc import Iterable
from typing import Any

# =============================================================================
# Functions
# =============================================================================


def url_host_matches(host: Any, patterns: Iterable[Any]) -> bool:
    """
    Return whether ``host`` is allowed by one of ``patterns``.

    A pattern is a host name, matched exactly, or ``*.`` and a domain,
    which matches every subdomain of it (any depth) but not the domain
    itself; the domain needs at least one dot, so ``*.com`` matches
    nothing. Comparison is case-insensitive, surrounding white space and
    a trailing dot are ignored on both sides, and blank patterns never
    match. Pass a host without a port (see :func:`url_hostname`). Unlike
    :func:`url_host_within`, a bare domain does not cover its
    subdomains.

    Args:
        host: The host name (``None`` gives ``False``; anything else
            ``str()``).
        patterns: The allowed names and ``*.domain`` patterns (``None``
            items are skipped).

    Returns:
        ``True`` when a pattern allows the host.

    Examples:
        >>> url_host_matches("docs.Example.org.", ["*.example.org"])
        True
        >>> url_host_matches("example.org", ["*.example.org"])
        False
        >>> url_host_matches("example.org", ["example.org"])
        True
    """
    name = str(host or "").strip().lower().rstrip(".")
    if not name:
        return False
    for raw in patterns:
        pattern = str(raw or "").strip().lower().rstrip(".")
        if pattern.startswith("*."):
            domain = pattern[2:]
            if domain.count(".") >= 1 and name.endswith("." + domain):
                return True
        elif pattern and name == pattern:
            return True
    return False


# =============================================================================
# Module Exports
# =============================================================================

__all__: list[str] = ["url_host_matches"]
