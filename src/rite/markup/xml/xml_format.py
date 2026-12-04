# =============================================================================
# Docstring
# =============================================================================

"""
XML Formatting
==============

Pretty-print XML with indentation, refusing DTDs and entity declarations.

"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Standard Library
from typing import Any
import xml.dom.minidom

# Import | Local Modules
from .xml_parse_safe import MAX_XML_BYTES, XML_DECLARATIONS

# =============================================================================
# Functions
# =============================================================================


def _drop_blank_text(node: Any) -> None:
    """
    Remove whitespace-only text nodes, so formatted input is not spaced
    out again.

    Args:
        node: The node whose descendants are cleaned.
    """
    for child in list(node.childNodes):
        if child.nodeType == child.TEXT_NODE and not child.data.strip():
            node.removeChild(child)
        else:
            _drop_blank_text(child)


def xml_format(
    xml_string: str,
    indent: str = "  ",
    *,
    max_bytes: int = MAX_XML_BYTES,
) -> str:
    """
    Format an XML string with indentation.

    Whitespace-only text between elements is dropped first, so formatting
    already formatted XML gives the same result (no doubled blank lines).
    A DTD or entity declaration is refused, as ``xml_parse_safe`` does, and
    so is input longer than ``max_bytes`` characters.

    Args:
        xml_string: The XML.
        indent: Indentation string (default: 2 spaces).
        max_bytes: The longest input accepted.

    Returns:
        The formatted XML, with an XML declaration.

    Raises:
        ValueError: When the XML is unsafe, too large or malformed.

    Examples:
        >>> print(xml_format("<root><child>text</child></root>"), end="")
        <?xml version="1.0" ?>
        <root>
          <child>text</child>
        </root>
    """
    if len(xml_string) > max_bytes:
        raise ValueError(f"XML is larger than {max_bytes} bytes")
    if XML_DECLARATIONS.search(xml_string):
        raise ValueError("DTD and entity declarations are not allowed")
    try:
        dom = xml.dom.minidom.parseString(xml_string)
    except Exception as error:
        raise ValueError(f"Invalid XML: {error}") from error
    _drop_blank_text(dom)
    return dom.toprettyxml(indent=indent)


# =============================================================================
# Module Exports
# =============================================================================

__all__: list[str] = ["xml_format"]
