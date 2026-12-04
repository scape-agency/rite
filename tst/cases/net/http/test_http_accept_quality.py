# =============================================================================
# Test: http_accept_quality
# =============================================================================

"""
Tests for rite.net.http.http_accept_quality.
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
from rite.net.http.http_accept_quality import http_accept_quality

# =============================================================================
# Test Functions
# =============================================================================


@pytest.mark.parametrize(
    "accept,media,kwargs,expected",
    [
        ("text/html, text/markdown;q=0.9", "text/markdown", {}, 0.9),
        ("text/markdown", "text/markdown", {}, 1.0),
        ("Text/Markdown; charset=utf-8", "text/markdown", {}, 1.0),
        ("text/markdown", "Text/Markdown", {}, 1.0),
        ("text/markdown;q=2", "text/markdown", {}, 1.0),
        ("text/markdown;q=-1", "text/markdown", {}, 0.0),
        ("text/markdown;q=abc", "text/markdown", {}, 0.0),
        ("text/markdown;q=nan", "text/markdown", {}, 0.0),
        ("text/markdown;q=inf", "text/markdown", {}, 0.0),
        ("text/markdown; Q = 0.5", "text/markdown", {}, 0.5),
        ("text/markdown;q=0.2, text/markdown;q=0.8", "text/markdown", {}, 0.2),
        ("application/jsonx", "application/json", {}, 0.0),
        ("*/*", "application/json", {}, 0.0),
        ("*/*;q=0.5", "application/json", {"wildcards": True}, 0.5),
        (
            "*/*;q=0.1, application/*;q=0.4",
            "application/json",
            {"wildcards": True},
            0.4,
        ),
        (
            "application/*;q=0.4, application/json;q=0.7",
            "application/json",
            {"wildcards": True},
            0.7,
        ),
        ("text/*", "application/json", {"wildcards": True}, 0.0),
        ("", "text/html", {}, 0.0),
        (None, "text/html", {}, 0.0),
    ],
)
def test_http_accept_quality(
    accept: Any, media: str, kwargs: dict[str, bool], expected: float
) -> None:
    """The q value of the matching media range, clamped to [0, 1]."""
    assert http_accept_quality(accept, media, **kwargs) == expected
