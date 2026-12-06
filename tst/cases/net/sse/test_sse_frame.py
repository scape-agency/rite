# =============================================================================
# Test: sse_frame
# =============================================================================

"""
Tests for rite.net.sse.sse_frame.
"""

# =============================================================================
# Imports
# =============================================================================


# Import | Future
from __future__ import annotations

# Import | Standard Library
from typing import Any

# Import | Libraries
import pytest

# Import | Local Modules
from rite.net.sse.sse_frame import sse_frame

# =============================================================================
# Test Functions
# =============================================================================


def test_sse_frame_event_and_data() -> None:
    """The common case: an event name and one line of JSON."""
    assert sse_frame("delta", '{"a": 1}') == 'event: delta\ndata: {"a": 1}\n\n'


def test_sse_frame_all_fields() -> None:
    """id, event, retry, then one data line per line."""
    frame = sse_frame("update", "a\r\nb\rc", id="42", retry=3000)
    assert frame == (
        "id: 42\nevent: update\nretry: 3000\n" "data: a\ndata: b\ndata: c\n\n"
    )


def test_sse_frame_without_data() -> None:
    """Only id or retry: no data lines."""
    assert sse_frame(None, None, retry=0) == "retry: 0\n\n"
    assert sse_frame(None, None, id="") == "id: \n\n"


def test_sse_frame_empty_data() -> None:
    """Empty data is one empty data line (the event is dispatched)."""
    assert sse_frame(None, "") == "data: \n\n"


@pytest.mark.parametrize(
    ("kwargs", "match"),
    [
        ({"event": "a\nb", "data": "x"}, "line break"),
        ({"event": "a\rb", "data": "x"}, "line break"),
        ({"event": None, "data": "x", "id": "1\n2"}, "line break"),
        ({"event": None, "data": "x", "id": "1\x002"}, "NUL"),
        ({"event": None, "data": "x", "retry": -1}, "negative"),
        ({"event": None, "data": None}, "at least one field"),
    ],
)
def test_sse_frame_refuses(kwargs: dict[str, Any], match: str) -> None:
    """Field values that would break the stream raise ValueError."""
    with pytest.raises(ValueError, match=match):
        sse_frame(**kwargs)


@pytest.mark.parametrize(
    "kwargs",
    [
        {"event": 5, "data": "x"},
        {"event": None, "data": "x", "id": 7},
        {"event": None, "data": "x", "retry": True},
        {"event": None, "data": "x", "retry": 1.5},
        {"event": None, "data": b"x"},
    ],
)
def test_sse_frame_refuses_types(kwargs: dict[str, Any]) -> None:
    """Wrong types raise TypeError."""
    with pytest.raises(TypeError):
        sse_frame(**kwargs)
