# =============================================================================
# Test: html_code_spans
# =============================================================================

"""
Tests for rite.markup.html.html_code_spans.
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
from rite.markup.html.html_code_spans import html_code_spans

# =============================================================================
# Test Functions
# =============================================================================


@pytest.mark.parametrize(
    ("text", "expected"),
    [
        ("plain", "plain"),
        ("use `x`", "use <code>x</code>"),
        ("`a` and `b`", "<code>a</code> and <code>b</code>"),
        ("`<b>`", "<code>&lt;b&gt;</code>"),
        ('it\'s "q" & <i>', "it&#x27;s &quot;q&quot; &amp; &lt;i&gt;"),
        ("a ` b", "a ` b"),
        ("``", "``"),
        ("`a\nb`", "`a\nb`"),
        ("```x```", "``<code>x</code>``"),
        (None, ""),
        (42, "42"),
    ],
)
def test_code_spans(text: Any, expected: str) -> None:
    """Escaped first, then spans wrapped in code."""
    assert html_code_spans(text) == expected
