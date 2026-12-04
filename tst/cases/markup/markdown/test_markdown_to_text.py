# =============================================================================
# Test: markdown_to_text
# =============================================================================

"""
Tests for rite.markup.markdown.markdown_to_text.
"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Libraries
import pytest

# Import | Local Modules
from rite.markup.markdown.markdown_to_text import markdown_to_text

# =============================================================================
# Test Functions
# =============================================================================


@pytest.mark.parametrize(
    ("text", "expected"),
    [
        ("**Conclusion:** We *build* on.", "We build on."),
        ("**Conclusion**: we go", "we go"),
        ("# Title\n\nFirst.\n\n- one\n- two", "First.\n\none\ntwo"),
        ("**Label:**\n\n\nAnswer", "Answer"),
        ("# Only a heading", "Only a heading"),
        ("2 * 3 = 6", "2 * 3 = 6"),
        ("1. a\n2) b\n• c", "a\nb\nc"),
        ("a\n\n---\n\nb", "a\n\nb"),
        ("x\n\n\n\n\ny", "x\n\ny"),
        ("a **b** __c__ ** d", "a b c  d"),
        ("trailing   \nspace", "trailing\nspace"),
        ("", ""),
        (None, ""),
    ],
)
def test_markdown_to_text(text: str | None, expected: str) -> None:
    """Stray Markdown goes; paragraphs stay."""
    assert markdown_to_text(text) == expected
