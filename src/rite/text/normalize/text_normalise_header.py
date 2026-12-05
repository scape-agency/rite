# =============================================================================
# Docstring
# =============================================================================

"""
Text Normalise Header Module
============================

Turn a column header into a key that matches however it was written.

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

_CAMEL = re.compile(r"(?<=[a-z0-9])(?=[A-Z])")
_OTHER = re.compile(r"[^a-z0-9]+")

# =============================================================================
# Functions
# =============================================================================


def text_normalise_header(header: Any) -> str:
    """
    Return ``header`` in lower case, words split, separated by one space.

    A camelCase boundary (a lower-case letter or digit before an ASCII
    capital) starts a new word, and every run of anything but ASCII
    letters and digits becomes one space; the ends are stripped. Letters
    outside ASCII count as separators too (see :func:`text_fold` for
    accent folding first).

    Args:
        header: The header (``None`` gives ``""``; anything else
            ``str()``).

    Returns:
        The key.

    Examples:
        >>> text_normalise_header("File Name")
        'file name'
        >>> text_normalise_header("fileName")
        'file name'
        >>> text_normalise_header("FILE_NAME (2)")
        'file name 2'
    """
    text = _CAMEL.sub(" ", str(header or "").strip())
    return _OTHER.sub(" ", text.lower()).strip()


# =============================================================================
# Module Exports
# =============================================================================

__all__: list[str] = ["text_normalise_header"]
