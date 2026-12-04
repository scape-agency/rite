# =============================================================================
# Docstring
# =============================================================================

"""
Query String Parser
===================

Parse query string to dictionary.

Examples
--------
>>> from rite.net.url import url_parse_query
>>> url_parse_query("a=1&b=2&c=3")
{'a': ['1'], 'b': ['2'], 'c': ['3']}

"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Standard Library
from urllib.parse import parse_qs

# =============================================================================
# Functions
# =============================================================================


def url_parse_query(
    query: str,
    keep_blank_values: bool = True,
) -> dict[str, list[str]]:
    """
    Parse a query string into a dictionary of value lists.

    Args:
        query: Query string; a leading ``?`` is ignored.
        keep_blank_values: Keep keys with blank values (``a=&b=1`` gives
            ``{'a': [''], 'b': ['1']}``). With ``False`` they are dropped,
            as ``urllib.parse.parse_qs`` does by default.

    Returns:
        Dictionary of key to list of values, in order of appearance.

    Examples:
        >>> url_parse_query("key=value")
        {'key': ['value']}
        >>> url_parse_query("a=1&a=2&b=3")
        {'a': ['1', '2'], 'b': ['3']}
        >>> url_parse_query("?a=&b=1")
        {'a': [''], 'b': ['1']}

    Notes:
        Uses urllib.parse.parse_qs; ``+`` and ``%XX`` are decoded.
    """
    if query.startswith("?"):
        query = query[1:]
    return parse_qs(query, keep_blank_values=keep_blank_values)


# =============================================================================
# Exports
# =============================================================================

__all__: list[str] = ["url_parse_query"]
