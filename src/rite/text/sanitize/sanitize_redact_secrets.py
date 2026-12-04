# =============================================================================
# Docstring
# =============================================================================

"""
Redact Secrets
==============

Mask secrets in text bound for a log: values of query or form parameters
whose name holds a secret word, bearer tokens, and known secret values.

Examples
--------
>>> from rite.text.sanitize import redact_secrets
>>> redact_secrets("GET /cb?code=abc&state=s")
'GET /cb?code=***&state=s'
>>> redact_secrets("Authorization: Bearer eyJhbGc.x.y")
'Authorization: Bearer ***'

"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Standard Library
from collections.abc import Iterable
import re
from typing import Any

# =============================================================================
# Constants
# =============================================================================

#: Parameter names holding one of these words (any case) are secret.
SECRET_WORDS: tuple[str, ...] = (
    "key",
    "token",
    "secret",
    "password",
    "code",
    "authorization",
    "signature",
)

#: The default replacement.
MASK: str = "***"

_BEARER = re.compile(r"(?i)(bearer\s+)[\w.~+/=-]+")

#: A parameter name and its ``=``; a name starts where a run of name
#: characters starts (the lookbehind), so the search stays linear.
_NAME = re.compile(r"(?<![\w.-])[\w.-]*=")

#: A parameter value: up to ``&``, ``;``, ``#`` or white space.
_VALUE = re.compile(r"[^&;#\s]*")

# =============================================================================
# Functions
# =============================================================================


def _mask_parameters(text: str, words: tuple[str, ...], mask: str) -> str:
    """Return ``text`` with the values of secret parameters masked."""
    if not words:
        return text
    parts: list[str] = []
    kept = 0
    scan = 0
    while match := _NAME.search(text, scan):
        name = match.group()[:-1].lower()
        if any(word in name for word in words):
            value = _VALUE.match(text, match.end())
            end = value.end() if value else match.end()
            parts += [text[kept : match.end()], mask]
            kept = scan = end
        else:
            scan = match.end()
    parts.append(text[kept:])
    return "".join(parts)


def redact_secrets(
    text: Any,
    secrets: Iterable[str | None] = (),
    *,
    words: Iterable[str] = SECRET_WORDS,
    mask: str = MASK,
    min_length: int = 4,
) -> str:
    """
    Return ``text`` with its secrets replaced by ``mask``.

    Three kinds of secret are masked:

    - the value of a ``name=value`` pair (query string, form body,
      ``key=value`` log fields) whose name contains one of ``words``, any
      case (``access_token=…``, ``X-Api-Key=…``); the value runs up to
      ``&``, ``;``, ``#`` or white space;
    - a bearer token (``Bearer eyJ…``);
    - every literal value in ``secrets`` of at least ``min_length``
      characters (shorter ones would mask ordinary text), longest first.

    Args:
        text: The text (``str()`` is taken).
        secrets: Known secret values (``None`` and short ones skipped).
        words: Words that make a parameter name secret.
        mask: The replacement.
        min_length: The shortest literal secret masked.

    Returns:
        The text with the secrets masked.

    Examples:
        >>> redact_secrets("https://x/?access_token=t1&page=2")
        'https://x/?access_token=***&page=2'
        >>> redact_secrets("my s3cret", ["s3cret"])
        'my ***'
        >>> redact_secrets("pin=1234", words=("pin",), mask="[hidden]")
        'pin=[hidden]'
    """
    result = str(text)
    lowered = tuple(word.lower() for word in words if word)
    result = _mask_parameters(result, lowered, mask)
    result = _BEARER.sub(lambda m: m.group(1) + mask, result)
    literals = {s for s in secrets if s and len(s) >= min_length}
    for secret in sorted(literals, key=len, reverse=True):
        result = result.replace(secret, mask)
    return result


# =============================================================================
# Exports
# =============================================================================

__all__: list[str] = ["MASK", "SECRET_WORDS", "redact_secrets"]
