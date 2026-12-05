# =============================================================================
# Docstring
# =============================================================================

"""
JS JSON
=======

Write a value as JSON that is safe inside an HTML ``<script>`` block.

"""

# =============================================================================
# Imports
# =============================================================================


# Import | Future
from __future__ import annotations

# Import | Standard Library
import json
import re
from typing import Any

# =============================================================================
# Constants
# =============================================================================

# Characters that can end a <script> block or a JavaScript string, and
# lone surrogates, which cannot be written as UTF-8.
_UNSAFE = re.compile("[<>&\u2028\u2029\ud800-\udfff]")

# =============================================================================
# Functions
# =============================================================================


def js_json(value: Any, **dumps_kwargs: Any) -> str:
    r"""
    Return ``value`` as JSON that can be inlined in a ``<script>``.

    ``json.dumps`` leaves ``<``, ``>`` and ``&`` as they are, so a
    string holding ``</script>`` or ``<!--`` would end or change the
    script block. Those characters, U+2028 and U+2029 (line ends in a
    JavaScript string before ES2019) and lone surrogates (which UTF-8
    cannot hold) are written as ``\uXXXX`` escapes, which every JSON
    and JavaScript parser reads back as the same text. The table is
    Django's ``json_script`` one plus the line separators.

    Args:
        value: A JSON-serialisable value.
        **dumps_kwargs: Passed to ``json.dumps`` (``default``,
            ``sort_keys``, ``ensure_ascii``, ``separators``, ...).

    Returns:
        The escaped JSON text.

    Examples:
        >>> js_json({"html": "</script>"})
        '{"html": "\\u003c/script\\u003e"}'
        >>> js_json(["a & b"], separators=(",", ":"))
        '["a \\u0026 b"]'
    """
    return _UNSAFE.sub(
        lambda match: f"\\u{ord(match.group()):04x}",
        json.dumps(value, **dumps_kwargs),
    )


# =============================================================================
# Exports
# =============================================================================

__all__: list[str] = ["js_json"]
