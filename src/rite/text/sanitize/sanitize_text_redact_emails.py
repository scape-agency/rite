# =============================================================================
# Docstring
# =============================================================================

"""
Text Redact E-mails
===================

Replace address-like words in free text, in linear time.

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

#: What stands in for an address by default.
EMAIL_REDACTED = "[address removed]"

#: What separates words: white space, angle brackets, quotes, commas,
#: semicolons, colons and parentheses.
_SEPARATORS = re.compile(r"""([\s<>"',;:()]+)""")

# =============================================================================
# Functions
# =============================================================================


def text_redact_emails(
    text: Any,
    *,
    replacement: str = EMAIL_REDACTED,
) -> str:
    """
    Return ``text`` with every address-like word replaced.

    A word is a run of characters between white space, ``<``, ``>``,
    quotes, ``,``, ``;``, ``:`` and parentheses; a word with an ``@``
    that has a character on both sides is replaced whole, so
    ``bob@x.org`` and ``user@host`` go but a lone ``@`` stays. This
    is what ``[^\\s<>"',;:()]+@[^\\s<>"',;:()]+`` replaces, without
    the quadratic backtracking that regular expression shows on long
    text without an ``@`` (40,000 characters took seconds): the text
    is split once and each word checked once.

    Args:
        text: Free text, such as a reason a person typed (``None``
            gives ``""``; other values ``str()``).
        replacement: What replaces each address.

    Returns:
        The text with every address replaced.

    Examples:
        >>> text_redact_emails("mail bob@x.org now")
        'mail [address removed] now'
        >>> text_redact_emails("<a@b>, c@d", replacement="*")
        '<*>, *'
    """
    parts = _SEPARATORS.split("" if text is None else str(text))
    # The words are at the even indices, the separators between them.
    for index in range(0, len(parts), 2):
        if "@" in parts[index][1:-1]:
            parts[index] = replacement
    return "".join(parts)


# =============================================================================
# Exports
# =============================================================================

__all__: list[str] = ["EMAIL_REDACTED", "text_redact_emails"]
