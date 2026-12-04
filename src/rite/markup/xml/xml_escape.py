# =============================================================================
# Docstring
# =============================================================================

"""
XML Escaper
===========

Escape special XML characters.

Examples
--------
>>> from rite.markup.xml import xml_escape
>>> xml_escape("<tag>value & more</tag>")
'&lt;tag&gt;value &amp; more&lt;/tag&gt;'

"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Standard Library
from typing import Any
import xml.sax.saxutils

# Import | Local Modules
from .xml_strip_invalid import xml_strip_invalid

# =============================================================================
# Functions
# =============================================================================


def xml_escape(text: Any, *, strip_invalid: bool = True) -> str:
    r"""
    Escape special XML characters, for element text and attribute values.

    The five XML entities are written for ``& < > " '``. Characters XML
    1.0 cannot carry (C0 controls but tab/LF/CR, surrogates, U+FFFE,
    U+FFFF) are left out first, so the output always parses; pass
    ``strip_invalid=False`` to keep them. ``None`` gives ``""``.

    Args:
        text: Text to escape (anything; ``str()`` is taken).
        strip_invalid: Leave out characters XML 1.0 refuses.

    Returns:
        XML-escaped text.

    Examples:
        >>> xml_escape("5 < 10 & 10 > 5")
        '5 &lt; 10 &amp; 10 &gt; 5'
        >>> xml_escape('"quoted"')
        '&quot;quoted&quot;'
        >>> xml_escape("tab\there, vtab\x0bgone")
        'tab\there, vtabgone'

    Notes:
        Escapes: &, <, >, ", '
        Uses xml.sax.saxutils.escape.
    """
    value = "" if text is None else str(text)
    if strip_invalid:
        value = xml_strip_invalid(value)
    return xml.sax.saxutils.escape(value, {"'": "&apos;", '"': "&quot;"})


# =============================================================================
# Exports
# =============================================================================

__all__: list[str] = ["xml_escape"]
