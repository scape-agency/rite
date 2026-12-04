# =============================================================================
# Docstring
# =============================================================================

"""
XML Strip Invalid
=================

Leave out the characters XML 1.0 cannot carry.

"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Standard Library
import re
from typing import Any

# =============================================================================
# Constants
# =============================================================================

#: Characters XML 1.0 refuses: C0 controls but tab, LF and CR; surrogates;
#: U+FFFE and U+FFFF.
XML_INVALID = re.compile(
    r"[\x00-\x08\x0b\x0c\x0e-\x1f\ud800-\udfff\ufffe\uffff]"
)

# =============================================================================
# Functions
# =============================================================================


def xml_strip_invalid(text: Any) -> str:
    r"""
    Return ``text`` without the characters XML 1.0 cannot carry.

    Left out: C0 control characters except tab, line feed and carriage
    return (a pasted vertical tab or NUL), lone surrogates, and U+FFFE and
    U+FFFF. A document with them cannot be parsed (python-docx, openpyxl
    and every XML parser refuse it). ``None`` gives ``""``; anything else
    is read with ``str()``.

    Args:
        text: The text.

    Returns:
        The text, safe to put in XML (after escaping).

    Example:
        >>> xml_strip_invalid("a\x0bb\x00c")
        'abc'
        >>> xml_strip_invalid(None)
        ''
    """
    return XML_INVALID.sub("", "" if text is None else str(text))


# =============================================================================
# Module Exports
# =============================================================================

__all__: list[str] = [
    "XML_INVALID",
    "xml_strip_invalid",
]
