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
    ["/", "/nl/workshops/?a=1#b", " /a ", "/a:b", "/é/ü?x=%2F"],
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
        "https://example.com/",
        "javascript:alert(1)",
        "http:/evil",
    ],
)
def test_refused(value: Any) -> None:
    """Hosts, schemes, backslashes and control characters are refused."""
    assert url_is_local_path(value) is False
