# =============================================================================
# Test: markdown_code_span
# =============================================================================

"""
Tests for rite.markup.markdown.markdown_code_span.
"""

# =============================================================================
# Imports
# =============================================================================


# Import | Future
from __future__ import annotations

# Import | Libraries
import pytest

# Import | Local Modules
from rite.markup.markdown.markdown_code_span import markdown_code_span

# =============================================================================
# Test Functions
# =============================================================================


@pytest.mark.parametrize(
    ("text", "expected"),
    [
        ("code", "`code`"),
        ("a ` b", "``a ` b``"),
        ("a `` b ` c", "```a `` b ` c```"),
        ("`x`", "`` `x` ``"),
        ("x`", "`` x` ``"),
        (" x ", "`  x  `"),
        ("   ", "`   `"),
        (" x", "` x`"),
        ("", ""),
        (None, ""),
        (7, "`7`"),
    ],
)
def test_markdown_code_span(text: object, expected: str) -> None:
    """Fence longer than any inner run; padding where needed."""
    assert markdown_code_span(text) == expected
