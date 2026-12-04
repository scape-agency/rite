# =============================================================================
# Docstring
# =============================================================================

"""
HTTP Accept Quality
===================

The quality (``q``) an ``Accept`` header gives a media type.

Examples
--------
>>> from rite.net.http import http_accept_quality
>>> http_accept_quality("text/html, text/markdown;q=0.9", "text/markdown")
0.9

"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Standard Library
import math
from typing import Any

# =============================================================================
# Functions
# =============================================================================


def _quality(params: list[str]) -> float:
    """
    Return the ``q`` parameter of one media range (``1.0`` when absent).

    Args:
        params: The ``;``-separated parameters after the media range.

    Returns:
        The quality in ``[0, 1]``; an unreadable or non-finite value is 0.
    """
    for param in params:
        key, _sep, value = param.partition("=")
        if key.strip().lower() == "q":
            try:
                quality = float(value.strip())
            except ValueError:
                return 0.0
            if not math.isfinite(quality):
                return 0.0
            return max(0.0, min(1.0, quality))
    return 1.0


def http_accept_quality(
    accept: Any,
    media_type: str,
    *,
    wildcards: bool = False,
) -> float:
    """
    Return the quality ``accept`` gives ``media_type`` (``0.0`` if none).

    Media types compare whole and case-insensitively, so
    ``application/jsonx`` is not ``application/json``. By default only an
    exact match counts (a browser's ``*/*`` never asks for, say, Markdown);
    with ``wildcards`` the most specific of the exact type, ``type/*`` and
    ``*/*`` decides, as RFC 9110 says.

    Args:
        accept: The ``Accept`` header value (``None`` and non-text give
            ``0.0``).
        media_type: The media type to look up (``text/markdown``).
        wildcards: Let ``type/*`` and ``*/*`` count.

    Returns:
        The quality in ``[0, 1]``.

    Example:
        >>> http_accept_quality("*/*", "application/json")
        0.0
        >>> http_accept_quality("*/*;q=0.5", "application/json", wildcards=True)
        0.5
        >>> http_accept_quality("application/jsonx", "application/json")
        0.0
    """
    if not isinstance(accept, str):
        return 0.0
    wanted = media_type.strip().lower()
    main = wanted.split("/", 1)[0]
    found: dict[str, float] = {}
    for part in accept.split(","):
        name, *params = (item.strip() for item in part.split(";"))
        name = name.lower()
        if name in found:
            continue
        if name == wanted or (wildcards and name in (f"{main}/*", "*/*")):
            found[name] = _quality(params)
    for name in (wanted, f"{main}/*", "*/*"):
        if name in found:
            return found[name]
    return 0.0


# =============================================================================
# Exports
# =============================================================================

__all__: list[str] = ["http_accept_quality"]
