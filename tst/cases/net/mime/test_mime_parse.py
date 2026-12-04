# =============================================================================
# Test: mime_parse
# =============================================================================

"""
Tests for rite.net.mime.mime_parse.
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
from rite.net.mime.mime_parse import mime_parse

# =============================================================================
# Test Functions
# =============================================================================


@pytest.mark.parametrize(
    "value,expected",
    [
        ("application/json", ("application", "json")),
        ("text/html; charset=utf-8", ("text", "html")),
        ("Text/HTML;charset=UTF-8", ("text", "html")),
        (" image/svg+xml ", ("image", "svg+xml")),
        ("application/vnd.api+json", ("application", "vnd.api+json")),
    ],
)
def test_mime_parse(value: str, expected: tuple[str, str]) -> None:
    """Types parse lower-cased, without parameters."""
    assert mime_parse(value) == expected


@pytest.mark.parametrize(
    "value",
    [
        "text",
        "",
        "invalid/too/many",
        "text/",
        "/html",
        "/",
        "te xt/html",
        "text/ht ml",
        ";charset=utf-8",
        None,
        b"text/html",
    ],
)
def test_mime_parse_invalid_raises_value_error(value: Any) -> None:
    """Invalid MIME types raise ValueError (never AttributeError)."""
    with pytest.raises(ValueError):
        mime_parse(value)
