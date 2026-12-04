# =============================================================================
# Test: url_check_outbound
# =============================================================================

"""
Tests for rite.net.url.url_check_outbound.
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
from rite.net.ip import UnsafeAddressError
from rite.net.url.url_check_outbound import url_check_outbound

# =============================================================================
# Helpers
# =============================================================================

_SEEN: list[tuple[str, int | None]] = []


def _public(host: str, port: int | None) -> list[str]:
    """Resolve every name to one public address, recording the call."""
    _SEEN.append((host, port))
    return ["93.184.216.34"]


def _private(host: str, port: int | None) -> list[str]:
    """Resolve every name to a private address."""
    return ["10.0.0.7"]


# =============================================================================
# Test Functions
# =============================================================================


def test_public_url_returns_addresses() -> None:
    """A public URL gives its addresses; the default port is passed."""
    _SEEN.clear()
    assert url_check_outbound("https://Example.org/x", resolver=_public) == [
        "93.184.216.34"
    ]
    assert url_check_outbound("http://example.org.:8080/", resolver=_public)
    assert _SEEN == [("example.org", 443), ("example.org", 8080)]
    assert url_check_outbound("HTTP://93.184.216.34/") == ["93.184.216.34"]


@pytest.mark.security
@pytest.mark.parametrize(
    "url,message",
    [
        (None, "not text"),
        ("", "not text"),
        (b"http://x.org/", "not text"),
        ("http://x.org/ a", "whitespace"),
        ("http://x.org/\n", "whitespace"),
        ("http://x.org\x00/", "whitespace"),
        ("file:///etc/passwd", "only http and https"),
        ("ftp://x.org/", "only http and https"),
        ("gopher://x.org/", "only http and https"),
        ("//x.org/", "only http and https"),
        ("javascript:alert(1)", "only http and https"),
        ("http://user:pw@x.org/", "user information"),
        ("http://@x.org/", "user information"),
        ("http://x.org\\@evil.org/", "user information"),
        ("http:///path", "no host"),
        ("http://:80/", "no host"),
        ("http://x.org:99999/", "malformed"),
        ("http://x.org:abc/", "malformed"),
        ("http://[::1/", "malformed"),
        ("http://127.0.0.1/", "non-public"),
        ("http://[::ffff:127.0.0.1]/", "non-public"),
        ("http://169.254.169.254/latest/", "non-public"),
        ("http://0x7f000001/", "cannot resolve|non-public"),
    ],
)
def test_refused(url: Any, message: str) -> None:
    """Malformed, non-http, credentialed and private URLs are refused."""
    with pytest.raises(UnsafeAddressError, match=message):
        url_check_outbound(url, resolver=_private)


def test_private_name_refused() -> None:
    """A name resolving privately is refused."""
    with pytest.raises(UnsafeAddressError, match="non-public"):
        url_check_outbound("http://intranet.test/", resolver=_private)


def test_allowed_and_private_hosts() -> None:
    """allowed_hosts restricts; private_hosts opens named hosts only."""
    with pytest.raises(UnsafeAddressError, match="not allowed"):
        url_check_outbound(
            "https://other.org/",
            allowed_hosts=["Example.org"],
            resolver=_public,
        )
    assert url_check_outbound(
        "https://example.org/", allowed_hosts="example.org.", resolver=_public
    )
    assert url_check_outbound(
        "http://minio.internal:9000/",
        allowed_hosts=["example.org"],
        private_hosts=["MINIO.internal", "", "  "],
        resolver=_private,
    ) == ["10.0.0.7"]
    assert url_check_outbound(
        "http://minio.internal/",
        private_hosts="minio.internal",
        resolver=_private,
    ) == ["10.0.0.7"]
    with pytest.raises(UnsafeAddressError, match="non-public"):
        url_check_outbound(
            "http://other.internal/",
            private_hosts=["minio.internal"],
            resolver=_private,
        )
