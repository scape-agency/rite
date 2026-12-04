# =============================================================================
# Test: json_extract
# =============================================================================

"""
Tests for rite.serialization.json.json_extract.
"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Libraries
import pytest

# Import | Local Modules
from rite.serialization.json.json_extract import json_extract

# =============================================================================
# Test Functions
# =============================================================================


@pytest.mark.parametrize(
    ("text", "expected"),
    [
        ('{"a": 1}', {"a": 1}),
        ('Sure! ```json\n{"a": 1}\n``` Hope it helps.', {"a": 1}),
        ('```\n{"a": 2}\n```', {"a": 2}),
        ('```json\n{"a": 3}', {"a": 3}),
        ('```{"a": 4}', {"a": 4}),
        ('Here\'s the result: {"a": "x"} and more {"b": 2}', {"a": "x"}),
        ("{'a': 'it's', 'b': [1,],}", {"a": "it's", "b": [1]}),
        ('{"text": "line\nbreak"}', {"text": "line\nbreak"}),
        ('[{"a": 1}]', {"a": 1}),
    ],
)
def test_objects(text: str, expected: dict[str, object]) -> None:
    """Objects are found in fences, prose and almost-JSON."""
    assert json_extract(text) == expected


def test_kinds() -> None:
    """list, any and string kinds."""
    assert json_extract("Result: [1, 2,]", list) == [1, 2]
    assert json_extract('{"items": [1, 2]}', "list") == [1, 2]
    assert json_extract("[1]", "any") == [1]
    assert json_extract('x {"a": 1}', any) == {"a": 1}
    assert json_extract('{"a": [1]}', "array") == [1]
    assert json_extract('[{"a": 1}]', "object") == {"a": 1}
    assert json_extract("[1]", None) == [1]


def test_nothing_found() -> None:
    """Nothing found raises unless a default is given."""
    with pytest.raises(ValueError, match="no JSON object"):
        json_extract("no json here")
    with pytest.raises(ValueError, match="no JSON array"):
        json_extract('{"a": 1}', list)
    with pytest.raises(ValueError, match="no JSON value"):
        json_extract("42", "any")
    assert json_extract(None, default={}) == {}
    assert json_extract("{broken", default=None) is None


def test_unknown_kind() -> None:
    """An unknown kind raises."""
    with pytest.raises(ValueError, match="unknown JSON kind"):
        json_extract("{}", kind="tuple")


def test_repair_failure_continues() -> None:
    """A block that stays broken after repair is skipped."""
    assert json_extract("{a b} [1]", "any") == [1]
    assert json_extract("{x: } ", default="none") == "none"
