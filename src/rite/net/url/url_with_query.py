# =============================================================================
# Docstring
# =============================================================================

"""
URL With Query
==============

Add parameters to a URL's query, keeping what it already has.

Examples
--------
>>> from rite.net.url import url_with_query
>>> url_with_query("/lobby/?a=1#top", {"all": "1"}, skip="1")
'/lobby/?a=1&all=1&skip=1#top'

"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Standard Library
from collections.abc import Mapping
from typing import Any
from urllib.parse import urlencode

# =============================================================================
# Functions
# =============================================================================


def url_with_query(
    url: str,
    params: Mapping[str, Any] | None = None,
    /,
    **more: Any,
) -> str:
    """
    Return ``url`` with ``params`` and ``more`` added to its query.

    The parameters are URL-encoded and appended after any query the URL
    has (``&``) or as its query (``?``), before a ``#fragment``. A sequence
    value repeats its key (``tag=a&tag=b``). Nothing to add gives ``url``
    unchanged (no lone ``?``).

    Args:
        url: A path or URL.
        params: Parameters, in order.
        **more: More parameters (after ``params``; same key wins).

    Returns:
        The URL with the parameters.

    Example:
        >>> url_with_query("/search", q="a b")
        '/search?q=a+b'
        >>> url_with_query("/s?", {"tag": ["x", "y"]})
        '/s?tag=x&tag=y'
        >>> url_with_query("/s#top")
        '/s#top'
    """
    query = urlencode({**(params or {}), **more}, doseq=True)
    if not query:
        # Nothing to add (or only empty sequences).
        return url
    head, hash_mark, fragment = url.partition("#")
    joiner = "&" if "?" in head else "?"
    if head.endswith(("?", "&")):
        joiner = ""
    return f"{head}{joiner}{query}{hash_mark}{fragment}"


# =============================================================================
# Exports
# =============================================================================

__all__: list[str] = ["url_with_query"]
