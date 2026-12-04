# =============================================================================
# Docstring
# =============================================================================

"""
Function Importer
=================

Dynamically load function from module path.

Examples
--------
>>> from rite.reflection.importing import importing_load_function
>>> dumps = importing_load_function("json.dumps")
>>> dumps({"key": "value"})
'{"key": "value"}'

"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Standard Library
from collections.abc import Callable
from typing import Any

# Import | Local Modules
from ._importing_resolve import _importing_resolve

# =============================================================================
# Functions
# =============================================================================


def importing_load_function(
    path: str, *, require_callable: bool = True
) -> Callable[..., Any]:
    """
    Dynamically load a function (or other attribute) from a module path.

    Args:
        path: Fully qualified path (e.g., "module.function").
        require_callable: Raise when the attribute is not callable
            (default). Pass False to load any object, e.g. a settings
            value.

    Returns:
        The loaded attribute.

    Raises:
        ImportError: If the path is malformed, the module or attribute
            cannot be imported, or (with ``require_callable``) the
            attribute is not callable. The original error is chained.
        TypeError: If ``path`` is not a string.

    Examples:
        >>> importing_load_function("json.dumps")  # doctest: +ELLIPSIS
        <function dumps at 0x...>
        >>> importing_load_function("os.path.join")  # doctest: +ELLIPSIS
        <function join at 0x...>
        >>> importing_load_function("math.pi", require_callable=False)
        3.141592653589793

    Notes:
        Path format: "module.submodule.function_name".
    """
    obj = _importing_resolve(path, ImportError, "function")
    if require_callable and not callable(obj):
        raise ImportError(f"{path!r} is not callable.")
    result: Callable[..., Any] = obj
    return result


# =============================================================================
# Exports
# =============================================================================

__all__: list[str] = ["importing_load_function"]
