# =============================================================================
# Test: js_json
# =============================================================================

"""
Tests for rite.markup.js.js_json.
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
from rite.markup.js.js_json import js_json

# =============================================================================
# Test Functions
# =============================================================================


LS = chr(0x2028)
PS = chr(0x2029)


@pytest.mark.parametrize(
    ("value", "expected"),
    [
        ("</script>", '"\\u003c/script\\u003e"'),
        ("a & b", '"a \\u0026 b"'),
        ({"k": [1, None, True]}, '{"k": [1, null, true]}'),
        ("x" + LS + PS, '"x\\u2028\\u2029"'),
    ],
)
def test_js_json(value: object, expected: str) -> None:
    """<, >, & and line separators become escapes."""
    assert js_json(value) == expected


def test_js_json_passes_dumps_kwargs() -> None:
    """ensure_ascii=False keeps other text; separators apply."""
    text = js_json(
        {"b": "caf" + chr(0xE9) + LS, "a": "<"},
        ensure_ascii=False,
        sort_keys=True,
        separators=(",", ":"),
    )
    assert text == '{"a":"\\u003c","b":"caf' + chr(0xE9) + '\\u2028"}'


def test_js_json_lone_surrogate_encodes() -> None:
    """A lone surrogate is escaped, so the text encodes as UTF-8."""
    text = js_json(chr(0xD800), ensure_ascii=False)
    assert text == '"\\ud800"'
    text.encode("utf-8")


def test_js_json_round_trips() -> None:
    """The escaped JSON reads back as the value."""
    value = {"t": "</script><!-- & >" + LS}
    assert json.loads(js_json(value, ensure_ascii=False)) == value
