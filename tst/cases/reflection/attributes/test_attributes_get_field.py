# =============================================================================
# Test: attributes_get_field
# =============================================================================

"""
Tests for rite.reflection.attributes.attributes_get_field.
"""

# =============================================================================
# Imports
# =============================================================================


# Import | Future
from __future__ import annotations

# Import | Standard Library
from dataclasses import dataclass
from types import MappingProxyType

# Import | Libraries
import pytest

# Import | Local Modules
from rite.reflection.attributes.attributes_get_field import (
    attributes_get_field,
)

# =============================================================================
# Test Functions
# =============================================================================


@dataclass
class _Message:
    role: str
    content: str = ""


def test_attributes_get_field_mapping() -> None:
    """A mapping is read by key; missing keys give the default."""
    data = MappingProxyType({"role": "user", "items": 1})
    assert attributes_get_field(data, "role") == "user"
    assert attributes_get_field(data, "content") is None
    assert attributes_get_field(data, "content", "") == ""


def test_attributes_get_field_mapping_ignores_attributes() -> None:
    """A dict's own attributes (items, keys) are not fields."""
    assert attributes_get_field({}, "items") is None


def test_attributes_get_field_object() -> None:
    """Other objects are read by attribute."""
    message = _Message(role="tool")
    assert attributes_get_field(message, "role") == "tool"
    assert attributes_get_field(message, "missing", 7) == 7
    assert attributes_get_field(None, "role") is None
