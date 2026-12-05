# =============================================================================
# Docstring
# =============================================================================

"""
Signature Accepts Keyword
=========================

Tell whether a callable can be called with a given keyword argument.

"""

# =============================================================================
# Imports
# =============================================================================


# Import | Future
from __future__ import annotations

# Import | Standard Library
import inspect
from typing import Any, TypeVar

# =============================================================================
# Types
# =============================================================================

_Unknown = TypeVar("_Unknown")

# =============================================================================
# Constants
# =============================================================================

_BY_KEYWORD = (
    inspect.Parameter.POSITIONAL_OR_KEYWORD,
    inspect.Parameter.KEYWORD_ONLY,
)

# =============================================================================
# Functions
# =============================================================================


def signature_accepts_keyword(
    fn: Any,
    name: str,
    *,
    unknown: _Unknown = False,  # type: ignore[assignment]
) -> bool | _Unknown:
    """
    Return whether ``fn(**{name: value})`` is accepted.

    A parameter called ``name`` counts when it can be passed by
    keyword (positional-or-keyword or keyword-only; a positional-only
    one does not), and so does any ``**kwargs``. For a class the
    ``__init__`` parameters are read, without ``self``.

    Args:
        fn: The callable.
        name: The keyword.
        unknown: What to return when the signature cannot be read (a
            builtin without one, something not callable).

    Returns:
        Whether the keyword is accepted, or ``unknown``.

    Examples:
        >>> def chat(prompt, *, max_tokens=None): ...
        >>> signature_accepts_keyword(chat, "max_tokens")
        True
        >>> signature_accepts_keyword(lambda **kw: kw, "anything")
        True
        >>> signature_accepts_keyword(lambda x, /: x, "x")
        False
        >>> signature_accepts_keyword(42, "x", unknown=None) is None
        True
    """
    try:
        parameters = inspect.signature(fn).parameters.values()
    except (TypeError, ValueError):
        return unknown
    return any(
        parameter.kind is inspect.Parameter.VAR_KEYWORD
        or (parameter.name == name and parameter.kind in _BY_KEYWORD)
        for parameter in parameters
    )


# =============================================================================
# Exports
# =============================================================================

__all__: list[str] = ["signature_accepts_keyword"]
