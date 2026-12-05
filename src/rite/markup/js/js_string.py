# =============================================================================
# Docstring
# =============================================================================

"""
JS String
=========

Quote a text as a JavaScript string literal that is safe in ES3 hosts
(ExtendScript) and as UTF-8.

"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Standard Library
import json
import re

# =============================================================================
# Constants
# =============================================================================

# <, > and & can end or change an inline <script> block; U+2028/U+2029
# end a line inside an ES3/ES5 string literal; lone surrogates cannot be
# written as UTF-8.
_UNSAFE = re.compile("[<>&\u2028\u2029\ud800-\udfff]")

# =============================================================================
# Functions
# =============================================================================


def js_string(text: str) -> str:
    r"""
    Return ``text`` as a double-quoted JavaScript string literal.

    The literal is JSON's (``json.dumps`` without ASCII escaping, so other
    characters stay as they are), with U+2028 and U+2029, which end a
    line inside a string before ES2019, lone surrogates, which UTF-8
    cannot hold, and ``<``, ``>`` and ``&``, so ``"</script>"`` or
    ``"<!--"`` cannot end or change an inline ``<script>`` block,
    written as ``\uXXXX`` escapes. See :func:`js_json` for other
    values.

    Args:
        text: The text.

    Returns:
        The literal, quotes included.

    Examples:
        >>> js_string('say "hi"\n')
        '"say \\"hi\\"\\n"'
        >>> js_string("a\u2028b")
        '"a\\u2028b"'
        >>> js_string("</script>")
        '"\\u003c/script\\u003e"'
    """
    return _UNSAFE.sub(
        lambda match: f"\\u{ord(match.group()):04x}",
        json.dumps(text, ensure_ascii=False),
    )


# =============================================================================
# Module Exports
# =============================================================================

__all__: list[str] = ["js_string"]
