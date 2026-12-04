# =============================================================================
# Docstring
# =============================================================================

"""
Class Importer
==============

Dynamically load class from module path.

Examples
--------
>>> from rite.reflection.importing import importing_load_class
>>> OrderedDict = importing_load_class("collections.OrderedDict")
>>> isinstance(OrderedDict(), dict)
True

"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Standard Library
import inspect

# Import | Local Modules
from ._importing_resolve import _importing_resolve

# =============================================================================
# Exceptions
# =============================================================================


class ClassImportError(ImportError):
    """Raised when a class cannot be dynamically imported."""


# =============================================================================
# Functions
# =============================================================================


def importing_load_class(path: str) -> type:
    """
    Dynamically load a class from a dotted module path.

    Args:
        path: Fully qualified path (e.g., "module.Class").

    Returns:
        The class object.

    Raises:
        ClassImportError: If the path is malformed, the module or the
            attribute cannot be imported, or the attribute is not a class.
        TypeError: If ``path`` is not a string.

    Examples:
        >>> importing_load_class("collections.OrderedDict")
        <class 'collections.OrderedDict'>
        >>> importing_load_class("pathlib.Path")
        <class 'pathlib.Path'>
        >>> importing_load_class("json.dumps")
        Traceback (most recent call last):
        ...
        rite.reflection.importing.importing_load_class.ClassImportError: \
'json.dumps' is not a class.

    Notes:
        Path format: "module.submodule.ClassName". ClassImportError is an
        ImportError, so ``except ImportError`` catches it.
    """
    obj = _importing_resolve(path, ClassImportError, "class")
    if not inspect.isclass(obj):
        raise ClassImportError(f"{path!r} is not a class.")
    result: type = obj
    return result


# =============================================================================
# Exports
# =============================================================================

__all__: list[str] = ["importing_load_class", "ClassImportError"]
