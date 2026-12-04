# =============================================================================
# Test: json_repair
# =============================================================================

"""
Tests for rite.serialization.json.json_repair.
"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Standard Library
import json

# Import | Libraries
import pytest

# Import | Local Modules
from rite.serialization.json.json_repair import json_repair

# =============================================================================
# Test Functions
# =============================================================================


@pytest.mark.parametrize(
    ("text", "expected"),
    [
        ('{"a": 1,}', {"a": 1}),
        ("[1, 2 , ]", [1, 2]),
        ("{'a': 'b'}", {"a": "b"}),
        ("{'a': 'it's'}", {"a": "it's"}),
        ("{'a': 'say \"hi\"'}", {"a": 'say "hi"'}),
        ("{'a': 'it\\'s'}", {"a": "it's"}),
        ("{'a': 'x\\ny'}", {"a": "x\ny"}),
        ('{"a": "x, }", "b": "it\'s",}', {"a": "x, }", "b": "it's"}),
        ('{"a": "esc \\" ,]"}', {"a": 'esc " ,]'}),
    ],
)
def test_repairs(text: str, expected: object) -> None:
    """Trailing commas and single quotes are fixed; strings kept."""
    assert json.loads(json_repair(text)) == expected


def test_valid_json_unchanged() -> None:
    """Valid JSON is not changed."""
    text = '{"a": [1, 2], "b": "c, ]"}'
    assert json_repair(text) == text


def test_unterminated_strings() -> None:
    """Unterminated strings do not crash the scanner."""
    assert json_repair('{"a": "open') == '{"a": "open'
    assert json_repair("{'a") == '{"a"'
    assert json_repair("'trailing\\") == '"trailing\\"'
    assert json_repair("") == ""


def test_single_quoted_at_end_of_text() -> None:
    """A single-quoted string at the end (spaces only after) is fixed."""
    assert json_repair("'a'") == '"a"'
    assert json_repair("'a' ") == '"a" '
