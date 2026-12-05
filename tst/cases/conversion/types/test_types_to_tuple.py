# =============================================================================
# Test: types_to_tuple
# =============================================================================

"""
Tests for rite.conversion.types.types_to_tuple.
"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Libraries
import pytest

# Import | Local Modules
from rite.conversion.types.types_to_tuple import (
    types_to_tuple,
)

# =============================================================================
# Test Functions
# =============================================================================


def test_types_to_tuple_basic_iterables() -> None:
    """Test conversion of iterables and scalars to tuple."""
    values = (1, 2, 3)
    assert types_to_tuple(values) is values

    assert types_to_tuple([1, 2, 3]) == (1, 2, 3)

    result = types_to_tuple({1, 2, 3})
    assert sorted(result) == [1, 2, 3]

    assert types_to_tuple("hi") == ("h", "i")
    assert types_to_tuple(42) == (42,)

    # bytes are treated as a single value, not iterated
    data = b"ab"
    assert types_to_tuple(data) == (data,)


def test_types_to_tuple_split_strings_false() -> None:
    """split_strings=False wraps strings, bytes and bytearrays whole."""
    assert types_to_tuple("hi", split_strings=False) == ("hi",)
    assert types_to_tuple(b"ab", split_strings=False) == (b"ab",)
    data = bytearray(b"ab")
    assert types_to_tuple(data, split_strings=False) == (data,)
    assert types_to_tuple(["a", "b"], split_strings=False) == ("a", "b")
    assert types_to_tuple(None, split_strings=False) == (None,)


def test_types_to_tuple_split_strings_default() -> None:
    """The default still splits a string and iterates a bytearray."""
    assert types_to_tuple("hi", True) == ("h", "i")
    assert types_to_tuple(bytearray(b"ab")) == (97, 98)
