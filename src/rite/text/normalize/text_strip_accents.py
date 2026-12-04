# =============================================================================
# Docstring
# =============================================================================

"""
Strip Accents
=============

Remove accents (combining marks) from letters, keeping non-ASCII text.

"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Standard Library
from typing import Any
import unicodedata

# =============================================================================
# Functions
# =============================================================================


def text_strip_accents(text: Any) -> str:
    """
    Return ``text`` with the accents taken off its letters.

    The text is decomposed (NFKD), its combining marks are dropped and the
    rest is composed again (NFC), so ``"Café"`` gives ``"Cafe"`` while
    letters without a decomposition (``ß``, ``ø``, ``ł``) and scripts
    such as Greek, Cyrillic or Hangul stay. Unlike an ASCII conversion
    nothing else is lost. Compatibility forms are unfolded too (``ﬁ`` gives
    ``fi``). ``None`` gives ``""``.

    Args:
        text: The text (anything; ``str()`` is taken).

    Returns:
        The text without accents.

    Example:
        >>> text_strip_accents("Crème brûlée")
        'Creme brulee'
        >>> text_strip_accents("Straße")
        'Straße'
    """
    value = "" if text is None else str(text)
    decomposed = unicodedata.normalize("NFKD", value)
    kept = "".join(c for c in decomposed if not unicodedata.combining(c))
    return unicodedata.normalize("NFC", kept)


# =============================================================================
# Module Exports
# =============================================================================

__all__: list[str] = ["text_strip_accents"]
