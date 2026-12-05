# =============================================================================
# Test: json_loads_strict
# =============================================================================

"""
Tests for rite.serialization.json.json_loads_strict.
"""

# =============================================================================
# Imports
# =============================================================================


# Import | Future
from __future__ import annotations

# Import | Libraries
import pytest

# Import | Local Modules
from rite.serialization.json.json_loads_strict import json_loads_strict

# =============================================================================
# Test Functions
# =============================================================================


@pytest.mark.parametrize(
    ("text", "expected"),
    [
        (
            '{"a": [1, 2.5, -3e2, null, true]}',
            {"a": [1, 2.5, -300.0, None, True]},
        ),
        (b'"caf\xc3\xa9"', "caf" + chr(0xE9)),
        ("12345678901234567890123", 12345678901234567890123),
        ("1.7976931348623157e308", 1.7976931348623157e308),
    ],
)
def test_json_loads_strict(text: str | bytes, expected: object) -> None:
    """Ordinary JSON parses as json.loads parses it."""
    assert json_loads_strict(text) == expected


@pytest.mark.parametrize(
    ("text", "message"),
    [
        ("NaN", "NaN is not a JSON number"),
        ("[Infinity]", "Infinity is not a JSON number"),
        ('{"x": -Infinity}', "-Infinity is not a JSON number"),
        ("1e400", "1e400 is too large a number"),
        ("[-1.5e999]", "-1.5e999 is too large a number"),
        ("{", "Expecting"),
    ],
)
def test_json_loads_strict_refuses(text: str, message: str) -> None:
    """Constants, overflowing floats and bad JSON raise ValueError."""
    with pytest.raises(ValueError, match=message):
        json_loads_strict(text)


def test_json_loads_strict_passes_kwargs() -> None:
    """Other json.loads options apply."""
    result = json_loads_strict('{"a": 1}', object_hook=lambda d: sorted(d))
    assert result == ["a"]
