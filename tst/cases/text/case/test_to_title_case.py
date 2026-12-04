# =============================================================================
# Test: to_title_case
# =============================================================================

"""
Tests for rite.text.case.to_title_case.
"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Libraries
import pytest

# Import | Local Modules
from rite.text.case.to_title_case import (
    to_title_case,
)

# =============================================================================
# Test Functions
# =============================================================================


def test_to_title_case() -> None:
    """Test to_title_case() function."""
    result = to_title_case("hello")
    assert isinstance(result, str)
    assert len(result) > 0


@pytest.mark.parametrize(
    ("text", "expected"),
    [
        ("don't stop", "Don't Stop"),
        ("o\u2019neil\u2019s cafe", "O\u2019neil\u2019s Cafe"),
        ("hello-world", "Hello-World"),
        ("1st place", "1st Place"),
        ("snake_case", "Snake_Case"),
    ],
)
def test_to_title_case_words(text: str, expected: str) -> None:
    """Acronyms, camelCase input and non-ASCII letters keep their words."""
    assert to_title_case(text) == expected
