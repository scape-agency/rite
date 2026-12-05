# =============================================================================
# Docstring
# =============================================================================

"""
XML Module
==========

Escape and unescape XML, strip characters XML 1.0 refuses, parse XML from
outside safely, and pretty-print it.

"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Local Modules
from .xml_escape import xml_escape
from .xml_format import xml_format
from .xml_local_name import xml_local_name
from .xml_parse_safe import MAX_XML_BYTES, XML_DECLARATIONS, xml_parse_safe
from .xml_strip_invalid import XML_INVALID, xml_strip_invalid
from .xml_unescape import xml_unescape

# =============================================================================
# Exports
# =============================================================================

__all__: list[str] = [
    "MAX_XML_BYTES",
    "XML_DECLARATIONS",
    "XML_INVALID",
    "xml_escape",
    "xml_format",
    "xml_local_name",
    "xml_parse_safe",
    "xml_strip_invalid",
    "xml_unescape",
]
