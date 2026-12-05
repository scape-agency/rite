# =============================================================================
# Test: sanitize_text_mask
# =============================================================================

"""
Tests for rite.text.sanitize.text_mask.
"""

# =============================================================================
# Imports
# =============================================================================


# Import | Future
from __future__ import annotations

# Import | Libraries
import pytest

# Import | Local Modules
from rite.text.sanitize.sanitize_text_mask import text_mask

# =============================================================================
# Test Functions
# =============================================================================


@pytest.mark.parametrize(
    ("value", "visible", "mask_char", "expected"),
    [
        ("ghp_token123456", 4, "*", "***********3456"),
        ("abcdef", 2, "*", "****ef"),
        ("abcd", 4, "*", "****"),
        ("abc", 4, "*", "***"),
        ("abcdef", 0, "*", "******"),
        ("abcdef", -3, "*", "******"),
        ("abcdef", 3, "x", "xxxdef"),
        (123456789, 4, "*", "*****6789"),
        ("", 4, "*", ""),
        (None, 4, "*", ""),
    ],
)
def test_text_mask(
    value: object, visible: int, mask_char: str, expected: str
) -> None:
    """Only the tail shows; short or zero-visible values fully masked."""
    assert text_mask(value, visible, mask_char) == expected
