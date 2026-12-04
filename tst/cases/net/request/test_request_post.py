# =============================================================================
# Test: request_post
# =============================================================================

"""
Tests for rite.net.request.request_post.
"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Standard Library
import json
from urllib.error import HTTPError

# Import | Libraries
import pytest

# Import | Local Modules
from rite.net.request.request_post import request_post

# =============================================================================
# Test Functions
# =============================================================================


def _echo(local_server: str, **kwargs: object) -> dict[str, str]:
    """POST to /echo and return what the server saw."""
    return json.loads(request_post(f"{local_server}/echo", **kwargs))  # type: ignore[arg-type]


def test_request_post_bodies(local_server: str) -> None:
    """Mappings are form-encoded, text UTF-8, bytes as they are."""
    seen = _echo(local_server, data={"a": "1", "tag": ["x", "y"]})
    assert seen["method"] == "POST"
    assert seen["body"] == "a=1&tag=x&tag=y"
    assert seen["content_type"] == "application/x-www-form-urlencoded"
    assert _echo(local_server, data="é")["body"] == "é".encode().decode(
        "latin-1"
    )
    assert _echo(local_server, data=b"\x00\x01")["body"] == "\x00\x01"
    assert _echo(local_server, data=bytearray(b"ab"))["body"] == "ab"
    assert _echo(local_server)["body"] == ""


def test_request_post_keeps_content_type(local_server: str) -> None:
    """A caller's Content-Type is not overwritten."""
    seen = _echo(
        local_server, data={"a": "1"}, headers={"content-type": "text/plain"}
    )
    assert seen["content_type"] == "text/plain"


def test_request_post_http_error(local_server: str) -> None:
    """HTTPError keeps its status."""
    with pytest.raises(HTTPError) as info:
        request_post(f"{local_server}/status/503", data=b"x")
    assert info.value.code == 503
    info.value.close()


@pytest.mark.security
def test_request_post_refuses_file_scheme() -> None:
    """Only http(s) URLs are requested."""
    with pytest.raises(ValueError):
        request_post("file:///etc/passwd", data=b"x")


def test_request_post_size_cap(local_server: str) -> None:
    """max_bytes caps the response; negative values are refused."""
    with pytest.raises(ValueError, match="negative"):
        request_post(f"{local_server}/echo", max_bytes=-1)
    with pytest.raises(ValueError, match="larger than"):
        request_post(f"{local_server}/echo", data=b"x" * 50, max_bytes=10)
