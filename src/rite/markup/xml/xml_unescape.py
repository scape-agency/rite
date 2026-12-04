# =============================================================================
# Docstring
# =============================================================================

"""
XML Unescaper
=============

Unescape XML entities.

Examples
--------
>>> from rite.markup.xml import xml_unescape
>>> xml_unescape("&lt;tag&gt;value&lt;/tag&gt;")
'<tag>value</tag>'

"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Standard Library
import re

# =============================================================================
# Constants
# =============================================================================

_REFERENCE = re.compile(r"&(lt|gt|amp|quot|apos|#[0-9]+|#x[0-9a-fA-F]+);")

_NAMED: dict[str, str] = {
    "lt": "<",
    "gt": ">",
    "amp": "&",
    "quot": '"',
    "apos": "'",
}

# =============================================================================
# Functions
# =============================================================================


def xml_unescape(text: str) -> str:
    """
    Unescape the XML entities and character references.

    The five predefined entities and decimal or hexadecimal character
    references (``&#169;``, ``&#xA9;``) are read, in one pass, so
    ``&amp;lt;`` gives ``&lt;``. A reference to a character XML cannot
    hold (NUL, a surrogate, past U+10FFFF) and any other ``&name;`` are
    left as they are.

    Args:
        text: XML-escaped text.

    Returns:
        Unescaped text.

    Examples:
        >>> xml_unescape("&lt;root&gt;&lt;/root&gt;")
        '<root></root>'
        >>> xml_unescape("&amp;&quot;")
        '&"'
        >>> xml_unescape("&#169; &#xA9; &amp;lt;")
        '© © &lt;'
    """

    def _read(match: re.Match[str]) -> str:
        name = match.group(1)
        if name[0] != "#":
            return _NAMED[name]
        code = int(name[2:], 16) if name[1] == "x" else int(name[1:])
        if code == 0 or 0xD800 <= code <= 0xDFFF or code > 0x10FFFF:
            return match.group(0)
        return chr(code)

    return _REFERENCE.sub(_read, text)


# =============================================================================
# Exports
# =============================================================================

__all__: list[str] = ["xml_unescape"]
