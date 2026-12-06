# =============================================================================
# Docstring
# =============================================================================

"""
Text Language Code
==================

The primary language subtag of a BCP 47 or POSIX language tag.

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

#: What ends the language part: a region or script (``-``, ``_``), a
#: codeset (``.UTF-8``) or a modifier (``@euro``).
_END = re.compile(r"[-_.@]")

#: A primary language subtag: two to eight ASCII letters (BCP 47).
_PRIMARY = re.compile(r"[A-Za-z]{2,8}")

#: POSIX locale names that are not languages.
_NOT_LANGUAGES = frozenset({"posix"})

# =============================================================================
# Functions
# =============================================================================


def text_language_code(tag: Any) -> str:
    """
    Return the primary language subtag of ``tag``, lower-cased.

    ``"nl-BE"``, ``"nl_be"``, ``" NL "`` and ``"nl_NL.UTF-8@euro"``
    give ``"nl"``. Anything whose language part is not two to eight
    ASCII letters (``None``, ``""``, ``"C"``, ``"POSIX"``, digits,
    markup, paths) gives ``""``, so the result is safe in a file
    name, a prompt or a cache key. The code is not checked against
    ISO 639.

    Args:
        tag: A BCP 47 or POSIX language tag, or a bare code (other
            values ``str()``).

    Returns:
        The language code, or ``""``.

    Examples:
        >>> text_language_code("en_GB.UTF-8")
        'en'
        >>> text_language_code("../etc")
        ''
    """
    text = "" if tag is None else str(tag)
    head = _END.split(text.strip(), maxsplit=1)[0]
    if not _PRIMARY.fullmatch(head):
        return ""
    code = head.lower()
    return "" if code in _NOT_LANGUAGES else code


# =============================================================================
# Exports
# =============================================================================

__all__: list[str] = ["text_language_code"]
