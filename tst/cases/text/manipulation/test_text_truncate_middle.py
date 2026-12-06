# =============================================================================
# Test: text_truncate_middle
# =============================================================================

"""
Tests for rite.text.manipulation.text_truncate_middle.
"""

# =============================================================================
# Imports
# =============================================================================


# Import | Future
from __future__ import annotations

# Import | Libraries
import pytest

# Import | Local Modules
from rite.text.manipulation.text_truncate_middle import text_truncate_middle

# =============================================================================
# Test Functions
# =============================================================================


@pytest.mark.parametrize(
    ("text", "max_length", "ellipsis", "expected"),
    [
        ("HelloBeautifulWorld", 10, "...", "Hel...orld"),
        (
            "/very/long/file/path/to/document.pdf",
            20,
            "...",
            "/very/lo...ument.pdf",
        ),
        ("short", 20, "...", "short"),
        ("exact", 5, "...", "exact"),
        ("abcdef", 5, "...", "a...f"),
        ("abcdef", 4, "...", "abcd"),
        ("abcdef", 3, "…", "a…f"),
        ("abcdef", 0, "...", ""),
        ("abcdef", -1, "...", ""),
        (None, 3, "...", ""),
        (123456, 4, "-", "1-56"),
    ],
)
def test_text_truncate_middle(
    text: object, max_length: int, ellipsis: str, expected: str
) -> None:
    """Both ends stay; the result is never longer than max_length."""
    result = text_truncate_middle(text, max_length, ellipsis)
    assert result == expected
    assert len(result) <= max(max_length, 0)
