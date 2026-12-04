# =============================================================================
# Test: text_truncate_bytes
# =============================================================================

"""
Tests for rite.text.manipulation.text_truncate_bytes.
"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Libraries
import pytest

# Import | Local Modules
from rite.text.manipulation.text_truncate_bytes import text_truncate_bytes

# =============================================================================
# Test Functions
# =============================================================================


def test_text_truncate_bytes_never_splits_a_character() -> None:
    """A character that does not fit whole is dropped."""
    assert text_truncate_bytes("héllo", 2) == "h"
    assert text_truncate_bytes("héllo", 3) == "hé"
    assert text_truncate_bytes("\U0001f600x", 3) == ""
    assert text_truncate_bytes("\U0001f600x", 5) == "\U0001f600x"


def test_text_truncate_bytes_fits() -> None:
    """A text that fits comes back whole; the result is valid UTF-8."""
    assert text_truncate_bytes("abc", 3) == "abc"
    for limit in range(0, 12):
        out = text_truncate_bytes("é€\U0001f600a", limit)
        assert len(out.encode("utf-8")) <= limit


@pytest.mark.parametrize("limit", [0, -5])
def test_text_truncate_bytes_non_positive(limit: int) -> None:
    """No room gives an empty string."""
    assert text_truncate_bytes("abc", limit) == ""


def test_text_truncate_bytes_lone_surrogate() -> None:
    """A lone surrogate cannot be encoded."""
    with pytest.raises(UnicodeEncodeError):
        text_truncate_bytes("a\ud800b", 10)
