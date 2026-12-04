# =============================================================================
# Test: sanitize_url
# =============================================================================

"""
Tests for rite.markup.sanitize.sanitize_url (hostile input included).
"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Libraries
import pytest

# Import | Local Modules
from rite.markup.sanitize.sanitize_url import (
    HOST_URL_SCHEMES,
    SAFE_URL_SCHEMES,
    sanitize_url,
)

# =============================================================================
# Test Functions
# =============================================================================


@pytest.mark.parametrize(
    "url",
    [
        "https://example.com",
        "http://example.com/path?q=1#frag",
        "HTTPS://EXAMPLE.COM",
        "mailto:someone@example.com",
        "https://example.com/?a=1&amp;b=2",
    ],
)
def test_sanitize_url_keeps_safe(url: str) -> None:
    """Allowed schemes with a host pass unchanged."""
    assert sanitize_url(url) == url


def test_sanitize_url_strips() -> None:
    """The returned URL is stripped."""
    assert sanitize_url("  https://example.com/ \n") == "https://example.com/"


@pytest.mark.parametrize(
    "url",
    [
        "javascript:alert(1)",
        "JavaScript:alert(1)",
        " javascript:alert(1)",
        "java\tscript:alert(1)",
        "java\nscript:alert(1)",
        "java\x00script:alert(1)",
        "javascript\x7f:alert(1)",
        "https://ex\x85ample.com",
        "data:text/html;base64,PHNjcmlwdD4=",
        "vbscript:msgbox(1)",
        "file:///etc/passwd",
        "https:evil.example",
        "http:/evil.example",
        "//evil.example/x",
        "/\\evil.example",
        "\\\\evil.example",
        "relative/path",
        "#fragment",
        "",
        "   ",
        "http://[::1",
    ],
)
def test_sanitize_url_refuses_hostile(url: str) -> None:
    """Dangerous schemes, control characters, host-less and relative URLs."""
    assert sanitize_url(url) == ""


@pytest.mark.parametrize(
    "url", ["/docs/", "page.html", "?q=1", "#top", "a/b:c", "./x", "../y"]
)
def test_sanitize_url_relative_allowed(url: str) -> None:
    """Paths, queries and fragments pass with allow_relative."""
    assert sanitize_url(url, allow_relative=True) == url


@pytest.mark.parametrize(
    "url",
    [
        "//evil.example",
        "/\\evil.example",
        "\\/evil.example",
        "javascript&colon;alert(1)",
        "&#106;avascript:alert(1)",
        "java&#9;script:alert(1)",
        "javascript:alert(1)",
        "evil:payload",
        "x:/y",
    ],
)
def test_sanitize_url_relative_hostile(url: str) -> None:
    """Scheme-relative URLs and hidden schemes stay refused."""
    assert sanitize_url(url, allow_relative=True) == ""


def test_sanitize_url_custom_schemes() -> None:
    """The allowlist can be replaced; comparison ignores case."""
    assert sanitize_url("ftp://server.com/f", ["FTP"]) == "ftp://server.com/f"
    assert sanitize_url("ftp:server.com", ["ftp"]) == ""
    assert sanitize_url("tel:+3100", {"tel"}) == "tel:+3100"
    assert sanitize_url("https://example.com", ["ftp"]) == ""
    assert sanitize_url("mailto:a@b.c", []) == ""


def test_sanitize_url_non_strings() -> None:
    """None gives an empty string; other values are read with str()."""
    assert sanitize_url(None) == ""
    assert sanitize_url(123) == ""


def test_sanitize_url_constants() -> None:
    """The default allowlist and host schemes."""
    assert SAFE_URL_SCHEMES == {"http", "https", "mailto"}
    assert {"http", "https"} <= HOST_URL_SCHEMES
