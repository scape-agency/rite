# =============================================================================
# Test: markdown_split_title
# =============================================================================

"""
Tests for rite.markup.markdown.markdown_split_title.
"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Libraries
import pytest

# Import | Local Modules
from rite.markup.markdown.markdown_split_title import markdown_split_title

# =============================================================================
# Test Functions
# =============================================================================


@pytest.mark.parametrize(
    ("text", "expected"),
    [
        ("\n# Plan #\n\nStep one.", ("Plan", "Step one.")),
        ("# Title", ("Title", "")),
        ("## Not a title", ("", "## Not a title")),
        ("#NoSpace\nbody", ("", "#NoSpace\nbody")),
        ("  body only  ", ("", "body only")),
        ("", ("", "")),
        (None, ("", "")),
    ],
)
def test_markdown_split_title(
    text: str | None, expected: tuple[str, str]
) -> None:
    """A leading level-one heading is the title."""
    assert markdown_split_title(text) == expected
