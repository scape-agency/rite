# =============================================================================
# Docstring
# =============================================================================

"""
JSON Repair Module
==================

Fix the two most common faults in almost-JSON written by people and
language models: trailing commas and single-quoted strings.

"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# =============================================================================
# Constants
# =============================================================================

#: What may follow the closing quote of a single-quoted string.
_AFTER_STRING = ",:}]"

# =============================================================================
# Helper Functions
# =============================================================================


def _next_significant(text: str, start: int) -> str:
    """Return the first non-space character from ``start`` (``""``: end)."""
    for char in text[start:]:
        if not char.isspace():
            return char
    return ""


def _double_quoted_end(text: str, start: int) -> int:
    """Return the index after the double-quoted string at ``start``."""
    i = start + 1
    while i < len(text):
        if text[i] == "\\":
            i += 2
        elif text[i] == '"':
            return i + 1
        else:
            i += 1
    return len(text)


def _single_quoted_end(text: str, start: int) -> int:
    """
    Return the index after the single-quoted string at ``start``.

    The closing quote is the first unescaped ``'`` followed by a structural
    character (or the end), so an apostrophe inside (``'it's'``) does not
    end the string.
    """
    i = start + 1
    while i < len(text):
        if text[i] == "\\":
            i += 2
        elif (
            text[i] == "'" and _next_significant(text, i + 1) in _AFTER_STRING
        ):
            return i + 1
        else:
            i += 1
    return len(text) + 1


def _requote(body: str) -> str:
    """Return a single-quoted string's body as a JSON string."""
    out: list[str] = []
    i = 0
    while i < len(body):
        char = body[i]
        if char == "\\" and i + 1 < len(body):
            following = body[i + 1]
            out.append("'" if following == "'" else char + following)
            i += 2
        elif char == '"':
            out.append('\\"')
            i += 1
        else:
            out.append(char)
            i += 1
    return '"' + "".join(out) + '"'


# =============================================================================
# Functions
# =============================================================================


def json_repair(candidate: str) -> str:
    r"""
    Drop trailing commas and requote single-quoted strings.

    A scanner rather than a blanket replace: double-quoted strings are
    copied verbatim, so apostrophes and commas inside them stay. The result
    is not guaranteed to be valid JSON; parse it to find out.

    Args:
        candidate: The almost-JSON text.

    Returns:
        The repaired text.

    Examples:
        >>> json_repair("{'a': 'it's', 'b': [1, 2,],}")
        '{"a": "it\'s", "b": [1, 2]}'
        >>> json_repair('{"a": "x, }"}')
        '{"a": "x, }"}'

    """
    out: list[str] = []
    i, size = 0, len(candidate)
    while i < size:
        char = candidate[i]
        if char == '"':
            end = _double_quoted_end(candidate, i)
            out.append(candidate[i:end])
            i = end
        elif char == "'":
            end = _single_quoted_end(candidate, i)
            out.append(_requote(candidate[i + 1 : end - 1]))
            i = end
        elif char == "," and _next_significant(candidate, i + 1) in "}]":
            i += 1
        else:
            out.append(char)
            i += 1
    return "".join(out)


# =============================================================================
# Module Exports
# =============================================================================

__all__: list[str] = [
    "json_repair",
]
