# =============================================================================
# Docstring
# =============================================================================

"""
Text Fold
=========

Fold a text for comparison: case-folded, white space collapsed.

"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Standard Library
import re
from typing import Any
import unicodedata

# Import | Local Modules
from ..sanitize.sanitize_strip_nul import NUL
from .text_strip_accents import text_strip_accents

# =============================================================================
# Constants
# =============================================================================

#: A character that is not a letter, digit, underscore or space.
_PUNCTUATION = re.compile(r"[^\w\s]")

# =============================================================================
# Functions
# =============================================================================


def text_fold(
    text: Any,
    *,
    strip_accents: bool = False,
    strip_punctuation: bool = False,
    alnum_only: bool = False,
) -> str:
    """
    Return ``text`` folded for comparison.

    NUL characters are left out, white space is collapsed to single spaces
    and stripped, and the text is case-folded (``"Straße"`` and
    ``"STRASSE"`` fold alike). With ``strip_accents`` letters lose their
    accents (``"Café"`` → ``"cafe"``); with ``strip_punctuation`` every
    character that is not a letter, digit, underscore or space counts as a
    space. With ``alnum_only`` only letters and digits are kept and
    everything else (white space, underscores, punctuation) is dropped
    (``"Invoice-Date"`` → ``"invoicedate"``), which suits matching column
    headers; with ``strip_accents`` too the text is decomposed (NFKD), not
    composed again. ``None`` gives ``""``.

    Args:
        text: The text (anything; ``str()`` is taken).
        strip_accents: Drop accents (``text_strip_accents``).
        strip_punctuation: Treat punctuation as white space.
        alnum_only: Keep only letters and digits (``str.isalnum``).

    Returns:
        The folded text.

    Example:
        >>> text_fold("  Ada   LOVELACE ")
        'ada lovelace'
        >>> text_fold("Café, s'il!", strip_accents=True, strip_punctuation=True)
        'cafe s il'
        >>> text_fold("Datum (één)", strip_accents=True, alnum_only=True)
        'datumeen'
    """
    value = ("" if text is None else str(text)).replace(NUL, "")
    if alnum_only:
        if strip_accents:
            # Decomposed (NFKD), accents are combining marks, which are
            # no letters, so they drop out with the rest.
            value = unicodedata.normalize("NFKD", value)
        folded = value.casefold()
        return "".join(char for char in folded if char.isalnum())
    if strip_accents:
        value = text_strip_accents(value)
    value = value.casefold()
    if strip_punctuation:
        value = _PUNCTUATION.sub(" ", value)
    return " ".join(value.split())


# =============================================================================
# Module Exports
# =============================================================================

__all__: list[str] = ["text_fold"]
