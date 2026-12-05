# =============================================================================
# Test: sanitize_strip_unprintable
# =============================================================================

"""
Tests for rite.text.sanitize.strip_unprintable.
"""

# =============================================================================
# Imports
# =============================================================================


# Import | Future
from __future__ import annotations

# Import | Libraries
import pytest

# Import | Local Modules
from rite.text.sanitize.sanitize_strip_unprintable import strip_unprintable

# =============================================================================
# Test Functions
# =============================================================================


@pytest.mark.parametrize(
    ("value", "expected"),
    [
        ("plain text", "plain text"),
        ("  padded  ", "padded"),
        ("a\x00b\x07c\x7fd\x9fe", "abcde"),
        ("line\nbreak\ttab\r", "linebreaktab"),
        ("zero​width‮flip", "zerowidthflip"),
        ("no break", "nobreak"),
        ("café ☃", "café ☃"),
        ("lone\ud800", "lone"),
        (42, "42"),
        (None, ""),
    ],
)
def test_strip_unprintable(value: object, expected: str) -> None:
    """Unprintable characters are dropped and the ends stripped."""
    assert strip_unprintable(value) == expected


@pytest.mark.parametrize(
    ("limit", "expected"),
    [(None, "abc def"), (5, "abc d"), (0, ""), (-1, "")],
)
def test_strip_unprintable_limit(limit: int | None, expected: str) -> None:
    """The stripped text is cut at limit."""
    assert strip_unprintable(" abc\x00 def ", limit) == expected
