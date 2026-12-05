# =============================================================================
# Docstring
# =============================================================================

"""
HTTP Parse ETag
===============

Split an entity tag into its opaque value and its weak flag.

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


def http_parse_etag(value: Any) -> tuple[str, bool] | None:
    """
    Return ``(opaque, weak)`` for one entity tag, or ``None``.

    An entity tag (RFC 9110 section 8.8.3) is ``"opaque"`` or, when
    weak, ``W/"opaque"``. Surrounding white space is ignored, one
    pair of quotes is removed, and an unquoted tag without any quote
    (sent by some servers) is taken as it is. ``None``, an empty
    value, a lone quote, quotes inside the tag and an unbalanced
    quote give ``None``. For ``If-Match`` and ``If-None-Match``,
    split the list on commas and handle ``*`` first; compare
    ``opaque`` values, and also the weak flags for a strong
    comparison.

    Args:
        value: An ``ETag`` header or one item of a conditional header.

    Returns:
        ``(opaque, weak)``, or ``None``.

    Examples:
        >>> http_parse_etag('W/"abc123"')
        ('abc123', True)
        >>> http_parse_etag('"v2"')
        ('v2', False)
        >>> http_parse_etag('"open') is None
        True
    """
    if not isinstance(value, str):
        return None
    tag = value.strip()
    weak = tag.startswith("W/")
    if weak:
        tag = tag[2:]
    if len(tag) >= 2 and tag[0] == '"' and tag[-1] == '"':
        tag = tag[1:-1]
    elif not tag:
        return None
    if '"' in tag:
        return None
    return tag, weak


# =============================================================================
# Exports
# =============================================================================

__all__: list[str] = ["http_parse_etag"]
