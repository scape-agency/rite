# =============================================================================
# Test: sanitize_has_nul
# =============================================================================

"""
Tests for rite.text.sanitize.sanitize_has_nul.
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
from rite.text.sanitize.sanitize_has_nul import has_nul

# =============================================================================
# Test Functions
# =============================================================================


@pytest.mark.parametrize(
    ("value", "expected"),
    [
        ("a\x00b", True),
        ("ab", False),
        ("", False),
        ({"k\x00": 1}, True),
        ({"k": "v\x00"}, True),
        ({"k": ["a", ("b", "c\x00")]}, True),
        ({"k": ["a", ("b", "c")]}, False),
        ([1, 2.5, None, True], False),
        (b"a\x00b", False),
        (None, False),
    ],
)
def test_has_nul(value: Any, expected: bool) -> None:
    """Strings, dict keys and values, lists and tuples are searched."""
    assert has_nul(value) is expected
