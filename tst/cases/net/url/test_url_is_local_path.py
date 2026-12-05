# =============================================================================
# Test: url_is_local_path
# =============================================================================

"""
Tests for rite.net.url.url_is_local_path.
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
from rite.net.url.url_is_local_path import url_is_local_path

# =============================================================================
# Test Functions
# =============================================================================


@pytest.mark.parametrize(
    "value",
    [
        "/",
        "/nl/workshops/?a=1#b",
        " /a ",
        "\t/a\r\n",
        "/a b",
        "/a:b",
        "/é/ü?x=%2F",
    ],
)
def test_local_paths(value: str) -> None:
    """Paths on this site pass."""
    assert url_is_local_path(value) is True


@pytest.mark.security
@pytest.mark.parametrize(
    "value",
    [
        None,
        "",
        "   ",
        42,
        b"/a",
        "a/b",
        "?a=1",
        "#top",
        "//evil.example/",
        "///evil.example/",
        "/\\evil.example",
        "/a\\b",
        "/\t/evil.example",
        "/\n/evil.example",
        "/a\x00",
        "/a\x7f",
        "/a\x85b",
        "/ok\x85",
        "\x85/ok",
        "/ok\xa0",
        "/ok\u2028",
        "\u3000/ok",
        "/a\u2029/evil.example",
        "\x1c/ok",
        "/ok\x1f",
        "https://example.com/",
        "javascript:alert(1)",
        "http:/evil",
    ],
)
def test_refused(value: Any) -> None:
    """Hosts, schemes, backslashes and control characters are refused."""
    assert url_is_local_path(value) is False
