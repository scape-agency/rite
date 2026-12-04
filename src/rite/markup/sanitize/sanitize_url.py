# =============================================================================
# Docstring
# =============================================================================

"""
URL Sanitization
================

Keep a URL from outside only when a browser may safely follow it.

"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Standard Library
from collections.abc import Collection
import html
from typing import Any
from urllib.parse import urlsplit

# =============================================================================
# Constants
# =============================================================================

#: The schemes a link from outside may use by default.
SAFE_URL_SCHEMES: frozenset[str] = frozenset({"http", "https", "mailto"})

#: Schemes whose URL must name a host (``http:foo`` has none).
HOST_URL_SCHEMES: frozenset[str] = frozenset(
    {"ftp", "ftps", "http", "https", "ws", "wss"}
)

# =============================================================================
# Functions
# =============================================================================


def _check(text: str, schemes: Collection[str], allow_relative: bool) -> bool:
    """
    Whether one spelling of a URL is safe.

    Args:
        text: The stripped URL.
        schemes: The allowed schemes, lower case.
        allow_relative: Whether a relative URL is safe.

    Returns:
        True when the URL may be followed.
    """
    if any(ord(c) < 0x20 or 0x7F <= ord(c) <= 0x9F for c in text):
        return False
    # Browsers read a backslash as a slash in http(s) URLs.
    slashed = text.replace("\\", "/")
    try:
        parts = urlsplit(slashed)
    except ValueError:
        return False
    scheme = parts.scheme.lower()
    if scheme:
        if scheme not in schemes:
            return False
        return scheme not in HOST_URL_SCHEMES or bool(parts.netloc)
    if not allow_relative or slashed.startswith("//"):
        return False
    # No scheme found, but a colon before the first "/", "?" or "#" would
    # be read as one by a browser.
    head = slashed.split("/", 1)[0].split("?", 1)[0].split("#", 1)[0]
    return ":" not in head


def sanitize_url(
    url: Any,
    allowed_schemes: Collection[str] | None = None,
    *,
    allow_relative: bool = False,
) -> str:
    r"""
    Keep a URL only if a browser may safely follow it.

    The URL is stripped. A URL with a control character (tab, newline,
    NUL, DEL, C1) is refused outright, since browsers drop those inside a
    scheme (``"java\tscript:"``). A backslash counts as a slash, as
    browsers read it, so ``/\host`` is scheme-relative. The scheme must
    be in ``allowed_schemes`` (case-insensitive), and an ``http``-like
    scheme must name a host (``https:evil`` is refused). With
    ``allow_relative`` a path, query or ``#fragment`` is kept too, but a
    scheme-relative URL (``//host``) never is, nor a "relative" URL with a
    colon before its first slash. The check also runs on the HTML-unescaped
    form, so ``javascript&colon;…`` is refused even if the caller forgets
    to escape the result. Anything not a string is read with ``str()``;
    ``None`` gives ``""``.

    Args:
        url: The URL, from outside.
        allowed_schemes: The allowed schemes (default http, https, mailto).
        allow_relative: Also keep a relative URL.

    Returns:
        The stripped URL, or ``""`` when it is not safe.

    Examples:
        >>> sanitize_url(" https://example.com ")
        'https://example.com'
        >>> sanitize_url("javascript:void(0)")
        ''
        >>> sanitize_url("https:evil.example")
        ''
        >>> sanitize_url("/docs/", allow_relative=True)
        '/docs/'
        >>> sanitize_url("//evil.example", allow_relative=True)
        ''
        >>> sanitize_url("ftp://server.com/f", ["ftp"])
        'ftp://server.com/f'
    """
    schemes = (
        SAFE_URL_SCHEMES
        if allowed_schemes is None
        else frozenset(s.lower() for s in allowed_schemes)
    )
    text = "" if url is None else str(url).strip()
    if not text:
        return ""
    if not _check(text, schemes, allow_relative):
        return ""
    unescaped = html.unescape(text).strip()
    if unescaped != text and not _check(unescaped, schemes, allow_relative):
        return ""
    return text


# =============================================================================
# Module Exports
# =============================================================================

__all__: list[str] = [
    "HOST_URL_SCHEMES",
    "SAFE_URL_SCHEMES",
    "sanitize_url",
]
