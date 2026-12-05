# =============================================================================
# Docstring
# =============================================================================

"""
Signature Keyword Names
=======================

List the parameters of a callable that can be passed by keyword.

"""

# =============================================================================
# Imports
# =============================================================================


# Import | Future
from __future__ import annotations

# Import | Standard Library
import inspect
from typing import Any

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


def signature_keyword_names(
    fn: Any,
    *,
    unknown: bool = False,
) -> tuple[frozenset[str], bool]:
    """
    Return the keyword parameter names of ``fn`` and its ``**kwargs``.

    The names are those of positional-or-keyword and keyword-only
    parameters (positional-only ones and ``*args`` are left out).
    The second item tells whether ``fn`` takes ``**kwargs``, so any
    other keyword is accepted too. For a class the ``__init__``
    parameters are read, without ``self``.

    Args:
        fn: The callable.
        unknown: The second item when the signature cannot be read
            (a builtin without one, something not callable); the
            names are then empty. Pass ``True`` to treat such a
            callable as accepting anything.

    Returns:
        ``(names, takes_var_keyword)``.

    Examples:
        >>> def form(data, /, *, files=None, **extra): ...
        >>> names, rest = signature_keyword_names(form)
        >>> sorted(names), rest
        (['files'], True)
        >>> signature_keyword_names(42, unknown=True)
        (frozenset(), True)
    """
    try:
        parameters = inspect.signature(fn).parameters.values()
    except (TypeError, ValueError):
        return frozenset(), unknown
    names = frozenset(
        parameter.name
        for parameter in parameters
        if parameter.kind in _BY_KEYWORD
    )
    takes_var_keyword = any(
        parameter.kind is inspect.Parameter.VAR_KEYWORD
        for parameter in parameters
    )
    return names, takes_var_keyword


# =============================================================================
# Exports
# =============================================================================

__all__: list[str] = ["signature_keyword_names"]
