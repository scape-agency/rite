# =============================================================================
# Test: js_string
# =============================================================================

"""
Tests for rite.markup.js.js_string.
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
from rite.markup.js.js_string import js_string

# =============================================================================
# Test Functions
# =============================================================================

LS = chr(0x2028)
PS = chr(0x2029)
LONE = chr(0xD800)


@pytest.mark.parametrize(
    ("text", "expected"),
    [
        ("", '""'),
        ("plain", '"plain"'),
        ('a "b" \\ c', '"a \\"b\\" \\\\ c"'),
        ("line\nbreak\r\t", '"line\\nbreak\\r\\t"'),
        ("</script>", '"\\u003c/script\\u003e"'),
        ("<!-- a & b -->", '"\\u003c!-- a \\u0026 b --\\u003e"'),
        ("a" + LS + "b" + PS, '"a\\u2028b\\u2029"'),
        ("x" + LONE, '"x\\ud800"'),
        ("caf" + chr(0xE9), '"caf' + chr(0xE9) + '"'),
        ("\x00\x1f", '"\\u0000\\u001f"'),
    ],
)
def test_js_string(text: str, expected: str) -> None:
    """JSON quoting, line separators and lone surrogates escaped."""
    assert js_string(text) == expected


def test_js_string_round_trips_and_encodes() -> None:
    """The literal reads back as the text and encodes as UTF-8."""
    text = "q" + LS + PS + chr(0x1F600) + '"</script>&'
    literal = js_string(text)
    assert json.loads(literal) == text
    literal.encode("utf-8")
