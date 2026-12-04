# =============================================================================
# Docstring
# =============================================================================

"""
XML Parse Safe
==============

Parse XML from outside into an element tree, refusing DTDs and entity
declarations (billion laughs, external entities) and oversized input.

"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Standard Library
import re
import xml.etree.ElementTree as ET  # nosec B405  # DTDs refused

# =============================================================================
# Constants
# =============================================================================

#: The largest XML accepted by default (32 MiB).
MAX_XML_BYTES: int = 32 * 1024 * 1024

#: A DTD or one of its declarations.
XML_DECLARATIONS = re.compile(
    r"<!\s*(doctype|entity|element|attlist|notation)", re.IGNORECASE
)

_XML_DECL = re.compile(r"^\s*<\?xml[^>]*\?>")

# =============================================================================
# Functions
# =============================================================================


def _xml_decode(data: bytes | str) -> str:
    """
    Return XML bytes as text: UTF-16 with a byte order mark, else UTF-8.

    Args:
        data: The XML, bytes or text.

    Returns:
        The XML text, without a leading byte order mark.

    Raises:
        ValueError: When the bytes are neither UTF-8 nor UTF-16.
    """
    if isinstance(data, str):
        return data.lstrip("\ufeff")
    try:
        if data.startswith((b"\xff\xfe", b"\xfe\xff")):
            return data.decode("utf-16").lstrip("\ufeff")
        return data.decode("utf-8-sig")
    except UnicodeDecodeError as error:
        raise ValueError("XML is not UTF-8 or UTF-16") from error


def xml_parse_safe(
    data: bytes | str,
    *,
    max_bytes: int = MAX_XML_BYTES,
) -> ET.Element:
    """
    Parse XML from outside into the root element, or refuse it.

    Refused with ``ValueError``: input longer than ``max_bytes``; bytes
    that are neither UTF-8 nor UTF-16 (with a byte order mark); any DTD or
    ``<!ENTITY``, ``<!ELEMENT``, ``<!ATTLIST``, ``<!NOTATION``
    declaration, which is what entity-expansion ("billion laughs") and
    external-entity attacks need; and anything that does not parse. The
    XML declaration is dropped before parsing (the text is decoded
    already).

    Args:
        data: The XML, bytes or text.
        max_bytes: The longest input accepted (bytes, or characters for
            text).

    Returns:
        The root element.

    Raises:
        ValueError: When the XML is unsafe, too large or unreadable.

    Example:
        >>> xml_parse_safe("<root><a>1</a></root>").find("a").text
        '1'
        >>> xml_parse_safe('<!DOCTYPE x [<!ENTITY a "b">]><x>&a;</x>')
        Traceback (most recent call last):
        ...
        ValueError: DTD and entity declarations are not allowed
    """
    if len(data) > max_bytes:
        raise ValueError(f"XML is larger than {max_bytes} bytes")
    text = _xml_decode(data)
    if XML_DECLARATIONS.search(text):
        raise ValueError("DTD and entity declarations are not allowed")
    try:
        # DTD/entity declarations were refused above.
        return ET.fromstring(_XML_DECL.sub("", text, count=1))  # nosec B314
    except (ET.ParseError, ValueError) as error:
        raise ValueError(f"unreadable XML ({error})") from error


# =============================================================================
# Module Exports
# =============================================================================

__all__: list[str] = [
    "MAX_XML_BYTES",
    "XML_DECLARATIONS",
    "xml_parse_safe",
]
