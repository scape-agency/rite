# =============================================================================
# Docstring
# =============================================================================

r"""
HTTP Headers Parser
===================

Parse HTTP headers from string.

Examples
--------
>>> from rite.net.http import http_parse_headers
>>> headers = "Content-Type: application/json\r\nHost: example.com"
>>> http_parse_headers(headers)
{'Content-Type': 'application/json', 'Host': 'example.com'}

"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Standard Library
import re

# =============================================================================
# Constants
# =============================================================================

#: A header name (RFC 9110 ``token``).
_TOKEN: re.Pattern[str] = re.compile(r"[!#$%&'*+\-.^_`|~0-9A-Za-z]+")

# =============================================================================
# Functions
# =============================================================================


def http_parse_headers(headers_str: str) -> dict[str, str]:
    r"""
    Parse raw HTTP header lines into a dictionary.

    Lines may end in ``\r\n`` or ``\n``. A repeated header (names
    compare case-insensitively; the first spelling is kept) is combined
    into one comma-separated value, as RFC 9110 allows. An obsolete folded
    line (starting with a space or tab) continues the previous value.
    A request or status line (``GET / HTTP/1.1``), lines without a colon
    and lines whose name is not a token are skipped.

    Args:
        headers_str: Raw headers string.

    Returns:
        Dictionary of header name to value.

    Examples:
        >>> http_parse_headers("User-Agent: Mozilla/5.0")
        {'User-Agent': 'Mozilla/5.0'}
        >>> http_parse_headers(
        ...     "Accept: text/html\nAccept: application/json"
        ... )
        {'Accept': 'text/html, application/json'}

    Notes:
        ``Set-Cookie`` values are joined with ``", "`` too; parse them one
        line at a time if you need each cookie.
    """
    headers: dict[str, str] = {}
    names: dict[str, str] = {}
    last: str | None = None

    for raw in re.split(r"\r?\n", headers_str):
        if raw[:1] in (" ", "\t") and last is not None:
            folded = raw.strip()
            if folded:
                headers[last] = f"{headers[last]} {folded}".strip()
            continue
        line = raw.strip()
        key, colon, value = line.partition(":")
        key = key.strip()
        if not colon or not _TOKEN.fullmatch(key):
            last = None
            continue
        value = value.strip()
        name = names.setdefault(key.lower(), key)
        if name in headers:
            headers[name] = f"{headers[name]}, {value}"
        else:
            headers[name] = value
        last = name

    return headers


# =============================================================================
# Exports
# =============================================================================

__all__: list[str] = ["http_parse_headers"]
