# =============================================================================
# Test: types_to_hashable
# =============================================================================

"""
Tests for rite.conversion.types.types_to_hashable.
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
from rite.conversion.types.types_to_hashable import types_to_hashable

# =============================================================================
# Test Functions
# =============================================================================


@pytest.mark.parametrize(
    ("value", "expected"),
    [
        (5, 5),
        ("a", "a"),
        (None, None),
        (True, ("bool", True)),
        (float("nan"), ("nan",)),
        ([1, [2]], ("list", (1, ("list", (2,))))),
        ((1, 2), ("list", (1, 2))),
        ({"b": 1, "a": [2]}, ("dict", (("a", ("list", (2,))), ("b", 1)))),
        ({2, 1}, ("set", (1, 2))),
        (frozenset({"x"}), ("set", ("x",))),
    ],
)
def test_types_to_hashable(value: Any, expected: Any) -> None:
    """Tagged, sorted, hashable stand-ins."""
    result = types_to_hashable(value)
    assert result == expected
    hash(result)


def test_types_to_hashable_equal_data() -> None:
    """Equal data gives equal stand-ins; different shapes do not."""
    nan = float("nan")
    assert types_to_hashable({"x": [nan]}) == types_to_hashable(
        {"x": [float("nan")]}
    )
    assert types_to_hashable([True]) != types_to_hashable([1])
    assert types_to_hashable([("a", 1)]) != types_to_hashable({"a": 1})
    assert types_to_hashable({1, 2}) != types_to_hashable([1, 2])
    rows = [{"a": nan, "b": [1]}, {"b": [1], "a": float("nan")}]
    assert len({types_to_hashable(row) for row in rows}) == 1


def test_types_to_hashable_depth() -> None:
    """Too deep (or self-containing) raises ValueError, not RecursionError."""
    assert types_to_hashable([[[]]], max_depth=3) == (
        "list",
        (("list", (("list", ()),)),),
    )
    with pytest.raises(ValueError, match="too deep"):
        types_to_hashable([[[]]], max_depth=2)
    loop: list[Any] = []
    loop.append(loop)
    with pytest.raises(ValueError, match="too deep"):
        types_to_hashable(loop)
