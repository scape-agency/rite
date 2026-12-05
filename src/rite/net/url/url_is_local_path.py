# =============================================================================
# Docstring
# =============================================================================

"""
URL Is Local Path
=================

Decide whether a ``next`` / ``return`` address from outside is a path on
this site, so a redirect to it cannot leave the site.

Examples
--------
>>> from rite.net.url import url_is_local_path
>>> url_is_local_path("/nl/workshops/?a=1#b")
True
>>> url_is_local_path("//evil.example/")
False

"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Standard Library
from typing import Any

# Import | Local Modules
from .url_has_allowed_host_and_scheme import url_has_allowed_host_and_scheme

# =============================================================================
# Constants
# =============================================================================

#: The white space stripped from both ends: ASCII only.
_ASCII_WHITESPACE: str = " \t\n\r\f\v"

# =============================================================================
# Functions
# =============================================================================


def url_is_local_path(value: Any) -> bool:
    r"""
    Return ``True`` when ``value`` (stripped) is a path on this site.

    A path starts with ``/`` and may carry a query and a ``#fragment``.
    Refused: a scheme or host, ``//host`` and ``///host``, any backslash
    (a browser reads ``/\host`` as ``//host``), control characters
    anywhere (browsers drop them, which can join ``/`` and ``/host``) and
    white space other than the ASCII space anywhere, ends included (NEL
    ``\x85``, no-break and other Unicode spaces, line separators). Only
    ASCII white space (space, tab, CR, LF, FF, VT) is stripped from the
    ends, so for an accepted value ``value.strip()`` is the same string.
    Redirect to the *stripped* value.

    Args:
        value: The address, from outside (``None`` and non-text are
            refused).

    Returns:
        Whether the stripped ``value`` is a safe local path.

    Example:
        >>> url_is_local_path(" /a ")
        True
        >>> url_is_local_path("/\\evil.example")
        False
        >>> url_is_local_path("/\t/evil.example")
        False
        >>> url_is_local_path("/ok\x85")
        False
        >>> url_is_local_path("https://example.com/")
        False
    """
    if not isinstance(value, str):
        return False
    target = value.strip(_ASCII_WHITESPACE)
    if any(
        ord(char) < 32
        or 127 <= ord(char) < 160
        or (char.isspace() and char != " ")
        for char in target
    ):
        return False
    return (
        target.startswith("/")
        and "\\" not in target
        and url_has_allowed_host_and_scheme(target, allowed_hosts=None)
    )


# =============================================================================
# Exports
# =============================================================================

__all__: list[str] = ["url_is_local_path"]
