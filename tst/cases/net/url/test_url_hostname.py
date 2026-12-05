# =============================================================================
# Test: url_hostname
# =============================================================================

"""
Tests for rite.net.url.url_hostname.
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
from rite.net.url.url_hostname import url_hostname

# =============================================================================
# Test Functions
# =============================================================================


@pytest.mark.parametrize(
    "value,kwargs,expected",
    [
        ("https://www.Example.org:8443/x?y", {}, "www.example.org"),
        ("https://www.Example.org/x", {"strip_www": True}, "example.org"),
        ("Example.org", {}, "example.org"),
        ("example.org:8080/path", {}, "example.org"),
        ("//example.org/", {}, "example.org"),
        ("https://user:pw@example.org/", {}, "example.org"),
        ("https://example.org./", {}, "example.org"),
        ("[2001:DB8::1]:443", {}, "2001:db8::1"),
        ("http://[::1]/", {}, "::1"),
        ("www.example.org", {"strip_www": True}, "example.org"),
        ("wwwexample.org", {"strip_www": True}, "wwwexample.org"),
        ("http://[::1", {}, ""),
        ("http://exa mple.org/", {}, ""),
        ("http://" + "a" * 254 + "/", {}, ""),
        ("http:///path", {}, ""),
        ("", {}, ""),
        ("   ", {}, ""),
        (None, {}, ""),
        (42, {}, ""),
    ],
)
def test_url_hostname(
    value: Any, kwargs: dict[str, bool], expected: str
) -> None:
    """Hosts come back clean and lower-case."""
    assert url_hostname(value, **kwargs) == expected


def test_url_hostname_control_characters() -> None:
    """Control characters and backslashes in the host give none."""
    assert url_hostname("exa\x01mple.org") == ""
    assert url_hostname("exa\\mple.org") == ""
    assert url_hostname("exa\x7fmple.org") == ""


@pytest.mark.parametrize(
    "value",
    [
        "example.com\r\nQUIT",
        "https://exa\tmple.org/",
        "//example.org\n/",
        "https://us\ter@example.org/",
        "example.org:8\r0",
    ],
)
def test_url_hostname_refuses_what_urlsplit_drops(value: str) -> None:
    """Tab, CR and LF in the authority give none instead of being dropped."""
    assert url_hostname(value) == ""


def test_url_hostname_controls_after_the_authority() -> None:
    """Controls in the path, query or fragment leave the host alone."""
    assert url_hostname("https://example.org/a\tb") == "example.org"
    assert url_hostname("example.org?q=\n") == "example.org"
    assert url_hostname("example.org#\r") == "example.org"
