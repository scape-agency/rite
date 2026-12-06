# =============================================================================
# Test: sse_lines
# =============================================================================

"""
Tests for rite.net.sse.sse_lines.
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
from rite.net.sse.sse_lines import sse_lines

# =============================================================================
# Test Functions
# =============================================================================


@pytest.mark.parametrize(
    ("data", "expected"),
    [
        ("", [""]),
        ("one", ["one"]),
        ("a\r\nb\rc\nd", ["a", "b", "c", "d"]),
        ("a\n\nb", ["a", "", "b"]),
        ("a\n", ["a", ""]),
        ("x y z\x85\x0b\x0c\x1c", ["x y z\x85\x0b\x0c\x1c"]),
    ],
)
def test_sse_lines(data: str, expected: list[str]) -> None:
    """Only CRLF, CR and LF split."""
    assert sse_lines(data) == expected


def test_sse_lines_keeps_json_whole() -> None:
    """JSON with U+2028 stays one line and parses back."""
    text = json.dumps({"t": "a b"}, ensure_ascii=False)
    (line,) = sse_lines(text)
    assert json.loads(line) == {"t": "a b"}


def test_sse_lines_refuses_non_string() -> None:
    """Bytes and other values raise TypeError."""
    with pytest.raises(TypeError, match="string"):
        sse_lines(b"x")  # type: ignore[arg-type]
