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
# Functions
# =============================================================================


def url_is_local_path(value: Any) -> bool:
    r"""
    Return ``True`` when ``value`` (stripped) is a path on this site.

    A path starts with ``/`` and may carry a query and a ``#fragment``.
    Refused: a scheme or host, ``//host`` and ``///host``, any backslash
    (a browser reads ``/\host`` as ``//host``) and control characters
    anywhere (browsers drop them, which can join ``/`` and ``/host``).
    Redirect to the *stripped* value.

    Args:
        value: The address, from outside (``None`` and non-text are
            refused).

    Returns:
        Whether ``value.strip()`` is a safe local path.

    Example:
        >>> url_is_local_path(" /a ")
        True
        >>> url_is_local_path("/\\evil.example")
        False
        >>> url_is_local_path("/\t/evil.example")
        False
        >>> url_is_local_path("https://example.com/")
        False
    """
    if not isinstance(value, str):
        return False
    target = value.strip()
    if any(ord(char) < 32 or 127 <= ord(char) < 160 for char in target):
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
