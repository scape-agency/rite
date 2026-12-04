# =============================================================================
# Docstring
# =============================================================================

"""
URL Has Allowed Host And Scheme
===============================

Open-redirect guard: a standard-library port of Django's
``django.utils.http.url_has_allowed_host_and_scheme``.

Examples
--------
>>> from rite.net.url import url_has_allowed_host_and_scheme
>>> url_has_allowed_host_and_scheme("/next/", None)
True
>>> url_has_allowed_host_and_scheme("//evil.example/", None)
False

"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Standard Library
from collections.abc import Iterable
import unicodedata
from urllib.parse import urlsplit

# =============================================================================
# Constants
# =============================================================================

#: Longer URLs are refused (Django's ``MAX_URL_LENGTH``): ``urlsplit``'s
#: Unicode normalisation is slow on long input.
MAX_URL_LENGTH: int = 2048

# =============================================================================
# Functions
# =============================================================================


def _check(url: str, allowed_hosts: set[str], require_https: bool) -> bool:
    """
    Check one spelling of ``url`` (see the public function).

    Args:
        url: The stripped, non-empty URL.
        allowed_hosts: Hosts (``host`` or ``host:port``) allowed.
        require_https: Only ``https`` is a valid scheme.

    Returns:
        Whether this spelling is allowed.
    """
    # Chrome considers any URL with more than two slashes to be absolute.
    if url.startswith("///") or len(url) > MAX_URL_LENGTH:
        return False
    try:
        url_info = urlsplit(url)
    except ValueError:  # e.g. an invalid IPv6 literal
        return False
    # ``http:///example.com``: a scheme but no host; Chrome still reads
    # example.com as the host.
    if not url_info.netloc and url_info.scheme:
        return False
    # Some browsers ignore control characters at the start of a URL and
    # might read the rest as scheme-relative.
    if unicodedata.category(url[0])[0] == "C":
        return False
    scheme = url_info.scheme
    # A URL without a scheme but with a host (``//example.com/p``) is http.
    if not url_info.scheme and url_info.netloc:
        scheme = "http"
    valid_schemes = ("https",) if require_https else ("http", "https")
    return (not url_info.netloc or url_info.netloc in allowed_hosts) and (
        not scheme or scheme in valid_schemes
    )


def url_has_allowed_host_and_scheme(
    url: str | None,
    allowed_hosts: str | Iterable[str] | None,
    require_https: bool = False,
) -> bool:
    r"""
    Return ``True`` if ``url`` uses an allowed host and a safe scheme.

    Same semantics as Django's function of that name: an empty URL is
    refused; a relative URL (no scheme, no host) is allowed; an absolute
    one needs ``http``/``https`` (``https`` only with ``require_https``)
    and a host (``netloc``, so ``host:port`` when a port is given) in
    ``allowed_hosts``. Backslashes are also checked as slashes (Chrome
    reads them so). ``True`` does not make a URL safe to echo unquoted.

    Args:
        url: The candidate redirect target.
        allowed_hosts: Allowed hosts (one string, an iterable, or
            ``None`` for none: then only relative URLs pass).
        require_https: Only ``https`` is a valid scheme.

    Returns:
        Whether a redirect to ``url`` stays on an allowed host.

    Example:
        >>> url_has_allowed_host_and_scheme(
        ...     "https://example.com/a", {"example.com"}, require_https=True
        ... )
        True
        >>> url_has_allowed_host_and_scheme("javascript:alert(1)", None)
        False
        >>> url_has_allowed_host_and_scheme("/\\evil.example", None)
        False
    """
    if not isinstance(url, str):
        return False
    url = url.strip()
    if not url:
        return False
    if allowed_hosts is None:
        hosts: set[str] = set()
    elif isinstance(allowed_hosts, str):
        hosts = {allowed_hosts}
    else:
        hosts = set(allowed_hosts)
    return _check(url, hosts, require_https) and _check(
        url.replace("\\", "/"), hosts, require_https
    )


# =============================================================================
# Exports
# =============================================================================

__all__: list[str] = ["MAX_URL_LENGTH", "url_has_allowed_host_and_scheme"]
