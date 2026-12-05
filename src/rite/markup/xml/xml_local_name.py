# =============================================================================
# Docstring
# =============================================================================

"""
XML Local Name
==============

The local name of an ElementTree tag, without its ``{namespace}``.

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


def xml_local_name(tag: Any) -> str:
    """
    Return the local name of an ElementTree tag.

    ElementTree writes a namespaced tag as ``{uri}name``; the part
    after the closing brace is returned, a tag without a namespace as
    it is. Comments and processing instructions have a function, not
    a string, as their tag; they (and anything else that is not a
    string) give ``""``, so a loop over ``element.iter()`` can skip
    them without an ``AttributeError``.

    Args:
        tag: An element's ``tag``.

    Returns:
        The local name, or ``""``.

    Examples:
        >>> xml_local_name("{http://www.opengis.net/gml/3.2}Point")
        'Point'
        >>> xml_local_name("Point")
        'Point'
        >>> from xml.etree.ElementTree import Comment
        >>> xml_local_name(Comment("note").tag)
        ''
    """
    if not isinstance(tag, str):
        return ""
    return tag.rpartition("}")[2]


# =============================================================================
# Exports
# =============================================================================

__all__: list[str] = ["xml_local_name"]
