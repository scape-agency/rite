# =============================================================================
# Test: text_find_excerpt
# =============================================================================

"""
Tests for rite.text.search.text_find_excerpt.
"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Libraries
import pytest

# Import | Local Modules
from rite.text.search.text_find_excerpt import text_find_excerpt

# =============================================================================
# Test Functions
# =============================================================================


@pytest.mark.parametrize(
    ("text", "excerpt", "taken", "expected"),
    [
        ("the cat sat", "cat", None, (4, 7)),
        ("the Cat sat", "cat", None, (4, 7)),
        ("the cat\n  sat", "cat sat", None, (4, 13)),
        ("the CAT  SAT", "cat sat", None, (4, 12)),
        ("cat cat", "cat", {(0, 3)}, (4, 7)),
        ("cat cat", "cat", {(0, 3), (4, 7)}, (-1, -1)),
        ("Cat cat", "cat", {(4, 7)}, (0, 3)),
        ("a  b a b", "a b", {(5, 8)}, (0, 4)),
        ("aaa", "aa", {(0, 2)}, (1, 3)),
        ("abc", "x", None, (-1, -1)),
        ("abc", "", None, (-1, -1)),
        ("", "a", None, (-1, -1)),
        ("a.b", "a b", None, (-1, -1)),
        ("x (1+1) y", "(1+1)  y", None, (2, 9)),
    ],
)
def test_find_excerpt(
    text: str,
    excerpt: str,
    taken: set[tuple[int, int]] | None,
    expected: tuple[int, int],
) -> None:
    """Exact, then case-insensitive, then white-space-forgiving."""
    assert text_find_excerpt(text, excerpt, taken) == expected


def test_taken_may_be_any_collection() -> None:
    """A list of spans works as well as a set."""
    assert text_find_excerpt("ab ab", "ab", [(0, 2)]) == (3, 5)


def test_white_space_match_already_taken() -> None:
    """A white-space-forgiving match that is taken is not given again."""
    assert text_find_excerpt("a  b", "a b", {(0, 4)}) == (-1, -1)
