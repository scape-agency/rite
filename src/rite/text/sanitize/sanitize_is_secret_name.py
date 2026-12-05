# =============================================================================
# Docstring
# =============================================================================

"""
Is Secret Name
==============

Tell whether a field, header or variable name looks like it holds a secret.

"""

# =============================================================================
# Imports
# =============================================================================


# Import | Future
from __future__ import annotations

# Import | Standard Library
from collections.abc import Iterable
from typing import Any

# Import | Local Modules
from .sanitize_redact_secrets import SECRET_WORDS

# =============================================================================
# Functions
# =============================================================================


def is_secret_name(key: Any, words: Iterable[str] = SECRET_WORDS) -> bool:
    """
    Return whether the name ``key`` holds one of the secret ``words``.

    Name and words are compared lower-cased and without ``-`` and
    ``_``, so ``api_key``, ``apiKey``, ``X-API-Key`` and ``APIKEY``
    all hold ``key``, and a word ``api_key`` matches ``apiKey``. The
    default words are those ``redact_secrets`` masks parameters for
    (``key``, ``token``, ``secret``, ``password``, ``code``,
    ``authorization``, ``signature``); being a substring test, it
    errs towards secret (``monkey``, ``postcode``). For deciding
    which log fields, GraphQL variables or settings to mask.

    Args:
        key: The name (``str()`` is taken; ``None`` is not secret).
        words: The secret words (blank ones are ignored).

    Returns:
        Whether the name looks secret.

    Examples:
        >>> is_secret_name("X-Api-Key")
        True
        >>> is_secret_name("refresh_token")
        True
        >>> is_secret_name("username")
        False
        >>> is_secret_name("api-key", words=("apikey",))
        True
    """
    if key is None:
        return False
    name = _fold(str(key))
    return any(word and word in name for word in map(_fold, words))


def _fold(text: str) -> str:
    """Lower-case ``text`` and drop ``-`` and ``_``."""
    return text.lower().replace("-", "").replace("_", "")


# =============================================================================
# Exports
# =============================================================================

__all__: list[str] = ["is_secret_name"]
