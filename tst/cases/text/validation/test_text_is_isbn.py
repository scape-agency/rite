# =============================================================================
# Test: text_is_isbn
# =============================================================================

"""
Tests for rite.text.validation.text_is_isbn.
"""

# =============================================================================
# Imports
# =============================================================================


# Import | Future
from __future__ import annotations

# Import | Libraries
import pytest

# Import | Local Modules
from rite.text.validation.text_is_isbn import text_is_isbn

# =============================================================================
# Test Functions
# =============================================================================


@pytest.mark.parametrize(
    "value",
    [
        "978-0-306-40615-7",
        "9780306406157",
        "979-10-90636-07-1",
        "0-306-40615-2",
        "0306406152",
        " 0 8044 2957 X ",
        "080442957x",
    ],
)
def test_text_is_isbn_valid(value: str) -> None:
    """ISBN-10 and ISBN-13 with a right check digit."""
    assert text_is_isbn(value) is True


@pytest.mark.parametrize(
    "value",
    [
        "978-0-306-40615-8",
        "0-306-40615-3",
        "1234567890123",
        "9780306406157\n0",
        "978030640615٧",
        "٠306406152",
        "X306406152",
        "97803064061",
        "0306406152\x00",
        "0306406152.",
        "",
        "-" * 100,
        None,
        9780306406157,
    ],
)
def test_text_is_isbn_invalid(value: object) -> None:
    """Wrong check digits, non-ASCII digits, junk and non-strings."""
    assert text_is_isbn(value) is False
