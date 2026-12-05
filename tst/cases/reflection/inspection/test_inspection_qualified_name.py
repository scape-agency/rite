# =============================================================================
# Test: inspection_qualified_name
# =============================================================================

"""
Tests for rite.reflection.inspection.inspection_qualified_name.
"""

# =============================================================================
# Imports
# =============================================================================


# Import | Future
from __future__ import annotations

# Import | Standard Library
from functools import partial
from types import SimpleNamespace

# Import | Local Modules
from rite.reflection.inspection.inspection_qualified_name import (
    inspection_qualified_name,
)

# =============================================================================
# Test Functions
# =============================================================================


class _Receiver:
    def handle(self) -> None: ...


def test_inspection_qualified_name_function_and_class() -> None:
    """Functions, classes and methods give module.qualname."""
    module = __name__
    assert inspection_qualified_name(_Receiver) == f"{module}._Receiver"
    assert (
        inspection_qualified_name(_Receiver().handle)
        == f"{module}._Receiver.handle"
    )
    assert inspection_qualified_name(len) == "builtins.len"


def test_inspection_qualified_name_falls_back_to_repr() -> None:
    """Instances, partials and odd attributes give repr()."""
    item = _Receiver()
    assert inspection_qualified_name(item) == repr(item)
    bound = partial(int, base=2)
    assert inspection_qualified_name(bound) == repr(bound)
    assert inspection_qualified_name(None) == "None"


def test_inspection_qualified_name_non_string_parts() -> None:
    """A non-string __module__ or __qualname__ gives repr()."""
    odd = SimpleNamespace(__module__=1, __qualname__="x")
    assert inspection_qualified_name(odd) == repr(odd)
    odd = SimpleNamespace(__module__="m", __qualname__=2)
    assert inspection_qualified_name(odd) == repr(odd)
