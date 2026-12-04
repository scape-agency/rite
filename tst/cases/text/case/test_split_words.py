# =============================================================================
# Test: split_words
# =============================================================================

"""
Tests for rite.text.case.split_words.
"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Libraries
import pytest

# Import | Local Modules
from rite.text.case.split_words import split_words

# =============================================================================
# Test Functions
# =============================================================================


@pytest.mark.parametrize(
    ("text", "expected"),
    [
        ("hello world", ["hello", "world"]),
        ("helloWorld", ["hello", "World"]),
        ("HelloWorld", ["Hello", "World"]),
        ("HTTPServer", ["HTTP", "Server"]),
        ("getHTTPResponse", ["get", "HTTP", "Response"]),
        ("userID2Name", ["user", "ID2", "Name"]),
        ("ABC", ["ABC"]),
        ("snake_case-and.dot/path", ["snake", "case", "and", "dot", "path"]),
        ("café au_lait", ["café", "au", "lait"]),
        ("ÉcoleCentrale", ["École", "Centrale"]),
        ("version2", ["version2"]),
        ("__x__", ["x"]),
        ("", []),
        ("!!!", []),
    ],
)
def test_split_words(text: str, expected: list[str]) -> None:
    """Separators, case changes and acronym ends split words."""
    assert split_words(text) == expected
