# =============================================================================
# Test: slug_unique
# =============================================================================

"""
Tests for rite.text.slug.slug_unique.
"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Libraries
import pytest

# Import | Local Modules
from rite.text.slug.slug_unique import unique_slug

# =============================================================================
# Test Functions
# =============================================================================


def test_unique_slug_numbers_from_two() -> None:
    """The second slug of a name is name-2."""
    assert unique_slug("hello-world", {"hello-world"}) == "hello-world-2"
    assert (
        unique_slug("hello-world", ["hello-world", "hello-world-2"])
        == "hello-world-3"
    )
    assert unique_slug("hello-world", []) == "hello-world"


def test_unique_slug_start_and_delimiter() -> None:
    """The first number and the delimiter can be chosen."""
    assert unique_slug("a", {"a"}, start=1) == "a-1"
    assert unique_slug("a", {"a", "a_2"}, "_") == "a_3"


def test_unique_slug_any_iterable() -> None:
    """Sets, frozensets, lists, tuples and generators all work."""
    assert unique_slug("a", frozenset({"a"})) == "a-2"
    assert unique_slug("a", ("a", "a-2")) == "a-3"
    assert unique_slug("a", (s for s in ["a"])) == "a-2"


def test_unique_slug_max_length() -> None:
    """The base is cut so the numbered slug fits."""
    assert unique_slug("hello", [], max_length=3) == "hel"
    assert unique_slug("hello", {"hel"}, max_length=3, start=1) == "h-1"
    assert unique_slug("ab-cd", {"ab-cd"}, max_length=5) == "ab-2"
    taken = {"abcdef"} | {f"abcd-{n}" for n in range(2, 10)}
    assert unique_slug("abcdef", taken, max_length=6) == "abc-10"
    for slug in [unique_slug("abcdef", taken, max_length=6)]:
        assert len(slug) <= 6


def test_unique_slug_no_room() -> None:
    """A limit without room for the number raises."""
    with pytest.raises(ValueError):
        unique_slug("ab", {"ab"}, max_length=2)


def test_unique_slug_delimiter_only_base() -> None:
    """A base of delimiters is not stripped to nothing."""
    assert unique_slug("---", {"---"}, max_length=3, start=1) == "--1"
    assert unique_slug("a", {"a"}, "", max_length=3) == "a2"
