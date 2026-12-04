# =============================================================================
# Test: url_has_allowed_host_and_scheme
# =============================================================================

"""
Tests for rite.net.url.url_has_allowed_host_and_scheme.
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
from rite.net.url.url_has_allowed_host_and_scheme import (
    MAX_URL_LENGTH,
    url_has_allowed_host_and_scheme,
)

# =============================================================================
# Test Functions
# =============================================================================


@pytest.mark.parametrize(
    "url",
    [
        "/next/",
        "/a?b=1#c",
        "next/",
        "?a=1",
        "https://example.com/a",
        "http://example.com",
        "//example.com/a",
        "  /padded  ",
        "/path/with:colon",
    ],
)
def test_allowed(url: str) -> None:
    """Relative URLs and allowed hosts pass."""
    assert url_has_allowed_host_and_scheme(url, {"example.com"}) is True


@pytest.mark.security
@pytest.mark.parametrize(
    "url",
    [
        None,
        "",
        "   ",
        "//evil.example/",
        "///evil.example/",
        "https://evil.example/",
        "http:///evil.example/",
        "javascript:alert(1)",
        "data:text/html,x",
        "ftp://example.com/",
        "\\\\evil.example",
        "/\\evil.example",
        "\\/evil.example",
        "http:\\\\evil.example",
        "\x08//evil.example",
        "https://example.com@evil.example/",
        "http://[::1",
        "/" + "a" * MAX_URL_LENGTH,
        42,
    ],
)
def test_refused(url: Any) -> None:
    """Other hosts, bad schemes and browser quirks are refused."""
    assert url_has_allowed_host_and_scheme(url, {"example.com"}) is False


def test_allowed_hosts_forms_and_https() -> None:
    """allowed_hosts may be None, a string or an iterable; https only."""
    assert url_has_allowed_host_and_scheme("//example.com", None) is False
    assert url_has_allowed_host_and_scheme("//example.com", "example.com")
    assert url_has_allowed_host_and_scheme(
        "//example.com:8000/", ["example.com:8000"]
    )
    assert not url_has_allowed_host_and_scheme(
        "//example.com:8000/", ["example.com"]
    )
    assert not url_has_allowed_host_and_scheme(
        "http://example.com/", {"example.com"}, require_https=True
    )
    assert not url_has_allowed_host_and_scheme(
        "//example.com/", {"example.com"}, require_https=True
    )
    assert url_has_allowed_host_and_scheme(
        "https://example.com/", {"example.com"}, require_https=True
    )
    assert url_has_allowed_host_and_scheme("/x", None, require_https=True)
