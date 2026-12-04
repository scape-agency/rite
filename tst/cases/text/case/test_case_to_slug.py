# =============================================================================
# Test: case_to_slug
# =============================================================================

"""
Tests for rite.text.case.case_to_slug.
"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Libraries
import pytest

# Import | Local Modules
from rite.text.case.case_to_slug import (
    to_slug_case,
)

# =============================================================================
# Test Functions
# =============================================================================


def test_to_slug_case() -> None:
    """Test to_slug_case() function."""
    result = to_slug_case("hello")
    assert isinstance(result, str)
    assert len(result) > 0


def test_to_slug_case_is_slugify() -> None:
    """Punctuation never stays in the slug."""
    assert to_slug_case("Hello World!") == "hello-world"
    assert to_slug_case("Caf\u00e9 & Bar") == "cafe-bar"
