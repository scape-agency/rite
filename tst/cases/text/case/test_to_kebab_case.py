# =============================================================================
# Test: to_kebab_case
# =============================================================================

"""
Tests for rite.text.case.to_kebab_case.
"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Libraries
import pytest

# Import | Local Modules
from rite.text.case.to_kebab_case import (
    to_kebab_case,
)

# =============================================================================
# Test Functions
# =============================================================================


def test_to_kebab_case() -> None:
    """Test to_kebab_case() function."""
    result = to_kebab_case("hello world")
    assert isinstance(result, str)
    assert len(result) > 0


@pytest.mark.parametrize(
    ("text", "expected"),
    [
        ("HTTPServer", "http-server"),
        ("caf\u00e9 au_lait", "caf\u00e9-au-lait"),
        ("", ""),
    ],
)
def test_to_kebab_case_words(text: str, expected: str) -> None:
    """Acronyms, camelCase input and non-ASCII letters keep their words."""
    assert to_kebab_case(text) == expected
