# =============================================================================
# Test: importing_is_available
# =============================================================================

"""
Tests for rite.reflection.importing.importing_is_available.
"""

# =============================================================================
# Imports
# =============================================================================


# Import | Future
from __future__ import annotations

# Import | Standard Library
import sys
import types

# Import | Libraries
import pytest

# Import | Local Modules
from rite.reflection.importing.importing_is_available import (
    importing_is_available,
)

# =============================================================================
# Test Functions
# =============================================================================


@pytest.mark.parametrize(
    ("name", "expected"),
    [
        ("json", True),
        ("json.decoder", True),
        ("rite.reflection", True),
        ("no_such_module_xyz", False),
        ("no_such_package_xyz.sub", False),
        ("json.decoder.sub", False),
        ("json.no_such_sub", False),
        (".relative", False),
        ("", False),
        (None, False),
        (42, False),
    ],
)
def test_importing_is_available(name: object, expected: bool) -> None:
    """find_spec answers; its errors and non-names give False."""
    assert importing_is_available(name) is expected


def test_importing_is_available_spec_none(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    """A loaded module whose __spec__ is None (ValueError) is False."""
    module = types.ModuleType("rite_spec_none_probe")
    module.__spec__ = None
    monkeypatch.setitem(sys.modules, "rite_spec_none_probe", module)
    assert importing_is_available("rite_spec_none_probe") is False
