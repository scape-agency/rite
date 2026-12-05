# =============================================================================
# Test: json_schema_type_matches
# =============================================================================

"""
Tests for rite.serialization.json.json_schema_type_matches.
"""

# =============================================================================
# Imports
# =============================================================================


# Import | Future
from __future__ import annotations

# Import | Standard Library
from types import MappingProxyType

# Import | Libraries
import pytest

# Import | Local Modules
from rite.serialization.json.json_schema_type_matches import (
    json_schema_type_matches,
)

# =============================================================================
# Test Functions
# =============================================================================


@pytest.mark.parametrize(
    ("value", "expected", "result"),
    [
        (None, "null", True),
        (0, "null", False),
        (True, "boolean", True),
        (1, "boolean", False),
        (3, "integer", True),
        (3.0, "integer", True),
        (3.5, "integer", False),
        (True, "integer", False),
        (2.5, "number", True),
        (2, "number", True),
        (False, "number", False),
        ("x", "string", True),
        (b"x", "string", False),
        ([1], "array", True),
        ((1,), "array", True),
        ({"a": 1}, "object", True),
        (MappingProxyType({}), "object", True),
        ([], "object", False),
        (None, ["string", "null"], True),
        (1.5, ("integer", "string"), False),
        (True, ["integer", "boolean"], True),
        (1, [], False),
    ],
)
def test_json_schema_type_matches(
    value: object, expected: str | list[str], result: bool
) -> None:
    """The seven types; bool is not a number; 2.0 is an integer."""
    assert json_schema_type_matches(value, expected) is result


def test_json_schema_type_matches_unknown_name() -> None:
    """An unknown type name refuses unless unknown=True."""
    assert json_schema_type_matches(1, "decimal") is False
    assert json_schema_type_matches(1, "decimal", unknown=True) is True
    assert json_schema_type_matches(1, ["decimal", "integer"]) is True
