# =============================================================================
# Test: json_depth_exceeds
# =============================================================================

"""
Tests for rite.serialization.json.json_depth_exceeds.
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
from rite.serialization.json.json_depth_exceeds import json_depth_exceeds

# =============================================================================
# Test Functions
# =============================================================================


@pytest.mark.parametrize(
    ("value", "limit", "expected"),
    [
        (5, 0, False),
        ("text", 0, False),
        ({}, 0, True),
        ({}, 1, False),
        ([1, 2], 1, False),
        ({"a": [1, 2]}, 2, False),
        ({"a": [[1]]}, 2, True),
        ([1, {"b": (2,)}], 3, False),
        ([1, {"b": (2,)}], 2, True),
        ([[], [[[]]]], 3, True),
        ([[], [[[]]]], 4, False),
    ],
)
def test_json_depth_exceeds(value: Any, limit: int, expected: bool) -> None:
    """Containers count; scalars do not."""
    assert json_depth_exceeds(value, limit) is expected


def test_json_depth_exceeds_deep_document() -> None:
    """100,000 levels: no RecursionError."""
    deep: list[Any] = []
    current = deep
    for _ in range(100_000):
        current.append([])
        current = current[0]
    assert json_depth_exceeds(deep, 64) is True
    assert json_depth_exceeds(deep, 100_001) is False


def test_json_depth_exceeds_self_reference() -> None:
    """A list that contains itself is too deep, not an endless loop."""
    loop: list[Any] = []
    loop.append(loop)
    assert json_depth_exceeds(loop, 50) is True


def test_json_depth_exceeds_refuses_limit() -> None:
    """The limit is a non-negative int."""
    with pytest.raises(ValueError, match="negative"):
        json_depth_exceeds([], -1)
    with pytest.raises(TypeError, match="int"):
        json_depth_exceeds([], True)
    with pytest.raises(TypeError, match="int"):
        json_depth_exceeds([], 2.0)  # type: ignore[arg-type]
