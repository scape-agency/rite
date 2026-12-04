# =============================================================================
# Test: to_constant_case
# =============================================================================

"""
Tests for rite.text.case.to_constant_case.
"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Libraries
import pytest

# Import | Local Modules
from rite.text.case.to_constant_case import (
    to_constant_case,
)

# =============================================================================
# Test Functions
# =============================================================================


def test_to_constant_case() -> None:
    """Test to_constant_case() function."""
    result = to_constant_case("hello")
    assert isinstance(result, str)
    assert len(result) > 0


@pytest.mark.parametrize(
    ("text", "expected"),
    [
        ("maxHTTPRetries", "MAX_HTTP_RETRIES"),
        ("caf\u00e9", "CAF\u00c9"),
        ("", ""),
    ],
)
def test_to_constant_case_words(text: str, expected: str) -> None:
    """Acronyms, camelCase input and non-ASCII letters keep their words."""
    assert to_constant_case(text) == expected
