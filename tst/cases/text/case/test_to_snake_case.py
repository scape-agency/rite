# =============================================================================
# Test: to_snake_case
# =============================================================================

"""
Tests for rite.text.case.to_snake_case.
"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Libraries
import pytest

# Import | Local Modules
from rite.text.case.to_snake_case import (
    to_snake_case,
)

# =============================================================================
# Test Functions
# =============================================================================


def test_to_snake_case() -> None:
    """Test to_snake_case() function."""
    result = to_snake_case("hello world")
    assert isinstance(result, str)
    assert len(result) > 0


@pytest.mark.parametrize(
    ("text", "expected"),
    [
        ("HTTPServer", "http_server"),
        ("getHTTPResponse", "get_http_response"),
        ("caf\u00e9 au-lait", "caf\u00e9_au_lait"),
        ("userID2Name", "user_id2_name"),
        ("", ""),
    ],
)
def test_to_snake_case_words(text: str, expected: str) -> None:
    """Acronyms, camelCase input and non-ASCII letters keep their words."""
    assert to_snake_case(text) == expected
