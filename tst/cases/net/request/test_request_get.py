# =============================================================================
# Test: request_get
# =============================================================================

"""
Tests for rite.net.request.request_get.
"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Standard Library
import json
import os
from unittest.mock import patch
from urllib.error import HTTPError, URLError

# Import | Libraries
import pytest

# Import | Local Modules
from rite.net.request.request_get import request_get

# =============================================================================
# Test Functions
# =============================================================================


def test_request_get_body_and_charset(local_server: str) -> None:
    """The body is decoded with the response charset."""
    assert request_get(f"{local_server}/ok") == "héllo"
    assert request_get(f"{local_server}/latin") == "café"
    assert request_get(f"{local_server}/badcharset") == "abc"
    assert request_get(f"{local_server}/nocharset") == "��ok"


def test_request_get_headers_sent(local_server: str) -> None:
    """Custom headers reach the server."""
    body = request_get(
        f"{local_server}/echo", headers={"User-Agent": "rite-test"}
    )
    assert json.loads(body)["user_agent"] == "rite-test"


def test_request_get_http_error_keeps_status(local_server: str) -> None:
    """A non-2xx answer raises HTTPError with its status."""
    with pytest.raises(HTTPError) as info:
        request_get(f"{local_server}/status/404")
    assert info.value.code == 404
    info.value.close()


def test_request_get_follows_http_redirect(local_server: str) -> None:
    """Redirects to http(s) are followed."""
    target = f"{local_server}/ok"
    assert request_get(f"{local_server}/redirect?to={target}") == "héllo"


@pytest.mark.security
def test_request_get_refuses_redirect_to_file(local_server: str) -> None:
    """A redirect to file:// or ftp:// is not followed."""
    with pytest.raises(HTTPError) as info:
        request_get(f"{local_server}/redirect?to=file:///etc/passwd")
    info.value.close()
    with pytest.raises(URLError):
        request_get(f"{local_server}/redirect?to=ftp://127.0.0.1/x")


def test_request_get_size_cap(local_server: str) -> None:
    """Bodies above max_bytes raise ValueError, with or without a length."""
    assert len(request_get(f"{local_server}/big", max_bytes=2000)) == 2000
    with pytest.raises(ValueError, match="larger than"):
        request_get(f"{local_server}/big", max_bytes=1999)
    with pytest.raises(ValueError, match="larger than"):
        request_get(f"{local_server}/nolength", max_bytes=100)
    assert len(request_get(f"{local_server}/nolength")) == 3000
    with pytest.raises(ValueError, match="negative"):
        request_get(f"{local_server}/ok", max_bytes=-1)


def test_request_get_short_body(local_server: str) -> None:
    """A body cut short of its Content-Length raises URLError."""
    with pytest.raises(URLError, match="IncompleteRead"):
        request_get(f"{local_server}/short")


@pytest.mark.security
@pytest.mark.parametrize(
    "url",
    [
        "file:///etc/passwd",
        "ftp://example.com/",
        "data:text/plain,hi",
        "gopher://x/",
        "http:///nohost",
        "http://[::1",
        "/relative",
        "",
    ],
)
def test_request_get_refuses_other_schemes(url: str) -> None:
    """Only http(s) URLs with a host are requested."""
    with pytest.raises(ValueError):
        request_get(url)


def test_request_get_not_text() -> None:
    """A non-text URL raises ValueError."""
    with pytest.raises(ValueError, match="not text"):
        request_get(b"http://x/")  # type: ignore[arg-type]


def test_request_get_proxies(local_server: str) -> None:
    """Environment proxies are ignored unless use_proxies is set."""
    env = {"http_proxy": "http://127.0.0.1:9", "no_proxy": ""}
    with patch.dict(os.environ, env):
        assert request_get(f"{local_server}/ok") == "héllo"
        with pytest.raises(URLError):
            request_get(f"{local_server}/ok", use_proxies=True, timeout=5)


def test_request_get_connection_refused() -> None:
    """A refused connection raises URLError."""
    with pytest.raises(URLError):
        request_get("http://127.0.0.1:9/", timeout=5)
