# =============================================================================
# Docstring
# =============================================================================

"""
Inspection Qualified Name
=========================

A dotted ``module.qualname`` for a function or class, for log lines.

"""

# =============================================================================
# Imports
# =============================================================================


# Import | Future
from __future__ import annotations

# Import | Standard Library
from typing import Any

# =============================================================================
# Functions
# =============================================================================


def inspection_qualified_name(obj: Any) -> str:
    """
    Return ``obj``'s dotted name, ``module.qualname``.

    Functions, methods, classes and builtins have a ``__module__``
    and a ``__qualname__``; their joined name is returned
    (``"package.module.Class.method"``). Anything without both as
    non-empty strings (an instance, a ``functools.partial``) gives
    its ``repr()``. Meant for log messages about signal receivers,
    hooks and callbacks; it is not an import path (see
    ``importing_load_function``): nested functions hold
    ``<locals>`` in their qualified name.

    Args:
        obj: A function, class, method or any object.

    Returns:
        The dotted name, or ``repr(obj)``.

    Examples:
        >>> from json import dumps
        >>> inspection_qualified_name(dumps)
        'json.dumps'
        >>> inspection_qualified_name(dict)
        'builtins.dict'
        >>> inspection_qualified_name(3)
        '3'
    """
    module = getattr(obj, "__module__", None)
    qualname = getattr(obj, "__qualname__", None)
    if module and qualname and isinstance(module, str):
        if isinstance(qualname, str):
            return f"{module}.{qualname}"
    return repr(obj)


# =============================================================================
# Exports
# =============================================================================

__all__: list[str] = ["inspection_qualified_name"]
