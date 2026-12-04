# =============================================================================
# Docstring
# =============================================================================

"""
URL Host Within
===============

Check whether a host is one of some domains or a subdomain of one.

Examples
--------
>>> from rite.net.url import url_host_within
>>> url_host_within("api.example.org", ["example.org"])
True
>>> url_host_within("evilexample.org", ["example.org"])
False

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


def url_host_within(host: Any, domains: Iterable[Any] | str | None) -> bool:
    """
    Return whether ``host`` equals one of ``domains`` or ends in ``.<domain>``.

    Comparison is case-insensitive and ignores a trailing dot on ``host``
    and surrounding dots on the domains, so ``example.org.`` is
    ``example.org``; ``evilexample.org`` is not within ``example.org``.
    Blank domains never match. Pass a host, not a URL (see
    :func:`url_hostname`).

    Args:
        host: The host name (``None`` and non-text give ``False``).
        domains: The domains; a lone string is one domain.

    Returns:
        ``True`` when the host is a domain or one of its subdomains.

    Example:
        >>> url_host_within("Example.ORG.", "example.org")
        True
        >>> url_host_within("example.org", [""])
        False
    """
    if not isinstance(host, str):
        return False
    name = host.strip().lower().rstrip(".")
    if not name:
        return False
    if domains is None:
        return False
    if isinstance(domains, str):
        domains = (domains,)
    for domain in domains:
        if not isinstance(domain, str):
            continue
        suffix = domain.strip().lower().strip(".")
        if suffix and (name == suffix or name.endswith("." + suffix)):
            return True
    return False


# =============================================================================
# Exports
# =============================================================================

__all__: list[str] = ["url_host_within"]
