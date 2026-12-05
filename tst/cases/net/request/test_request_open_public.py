# =============================================================================
# Test: request_open_public
# =============================================================================

"""
Tests for rite.net.request.request_open_public.
"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Standard Library
import json
import socket
import ssl
from typing import Any
from unittest.mock import MagicMock, patch
from urllib.error import HTTPError, URLError
from urllib.parse import quote, urlsplit

# Import | Libraries
import pytest

# Import | Local Modules
from rite.net.ip import UnsafeAddressError
from rite.net.request._request_pinned_opener import (
    pinned_opener,
    PinnedHTTPConnection,
    PinnedHTTPSConnection,
    PinnedHTTPSHandler,
)
from rite.net.request.request_open_public import request_open_public

# =============================================================================
# Helpers
# =============================================================================


def _local(host: str, port: int | None) -> list[str]:
    """Resolve every name to 127.0.0.1 (the local test server)."""
    return ["127.0.0.1"]


@pytest.fixture()
def public_loopback() -> Any:
    """Treat 127.0.0.1 as public, so the guard lets the local server through."""
    with patch(
        "rite.net.ip.ip_resolve_public.ip_is_public",
        side_effect=lambda address: str(address) == "127.0.0.1",
    ):
        yield


def _named(local_server: str, name: str = "svc.test") -> str:
    """Return the local server's base URL under a host name."""
    return local_server.replace("127.0.0.1", name)


_CREATE = "rite.net.request._request_pinned_opener.socket.create_connection"


def test_pinned_connection_falls_back_to_the_next_address() -> None:
    """A refused first address moves on to the next vetted one."""
    raw = MagicMock(spec=socket.socket)
    with patch(
        _CREATE, side_effect=[ConnectionRefusedError("v6 refused"), raw]
    ) as create:
        conn = PinnedHTTPConnection(
            "svc.test", address=["::1", "127.0.0.1"], port=8080
        )
        conn.connect()
    assert conn.sock is raw
    assert [c.args[0] for c in create.call_args_list] == [
        ("::1", 8080),
        ("127.0.0.1", 8080),
    ]


def test_pinned_connection_raises_the_last_error() -> None:
    """When no address accepts, the last address's error is raised."""
    last = ConnectionRefusedError("v4 refused")
    with patch(_CREATE, side_effect=[OSError("v6 unreachable"), last]):
        conn = PinnedHTTPConnection("svc.test", address=("::1", "127.0.0.1"))
        with pytest.raises(ConnectionRefusedError) as raised:
            conn.connect()
    assert raised.value is last


def test_pinned_connection_without_addresses() -> None:
    """No address at all is an OSError, without any connection attempt."""
    with patch(_CREATE) as create:
        conn = PinnedHTTPConnection("svc.test", address=[])
        with pytest.raises(OSError, match="no address to connect to"):
            conn.connect()
    create.assert_not_called()


def test_request_open_public_tries_every_vetted_address() -> None:
    """The opener gets every vetted address, not only the first."""
    with (
        patch(
            "rite.net.request.request_open_public.url_check_outbound",
            return_value=["2001:db8::1", "93.184.216.34"],
        ),
        patch(
            "rite.net.request.request_open_public.pinned_opener",
            side_effect=URLError("stop"),
        ) as opener,
    ):
        with pytest.raises(URLError):
            request_open_public("https://svc.test/")
    assert opener.call_args[0][0] == ["2001:db8::1", "93.184.216.34"]


# =============================================================================
# Test Functions
# =============================================================================


def test_pinned_get(local_server: str, public_loopback: Any) -> None:
    """The name is resolved once and the socket goes to that address."""
    base = _named(local_server)
    response = request_open_public(
        f"{base}/echo", headers={"User-Agent": "rite"}, resolver=_local
    )
    seen = json.loads(response.body)
    assert response.status == 200
    assert response.url == f"{base}/echo"
    assert seen["host"] == urlsplit(base).netloc
    assert seen["user_agent"] == "rite"
    assert response.headers.get("Content-Type") == "application/json"
    assert request_open_public(f"{base}/ok", resolver=_local).text == "héllo"


@pytest.mark.security
def test_private_address_refused(local_server: str) -> None:
    """Without the patch, loopback is refused before any connection."""
    with pytest.raises(UnsafeAddressError, match="non-public"):
        request_open_public(f"{local_server}/ok")
    with pytest.raises(UnsafeAddressError, match="non-public"):
        request_open_public(f"{_named(local_server)}/ok", resolver=_local)


def test_private_hosts(local_server: str) -> None:
    """A named private host may reach a private address."""
    base = _named(local_server, "minio.internal")
    response = request_open_public(
        f"{base}/ok", resolver=_local, private_hosts=["minio.internal"]
    )
    assert response.text == "héllo"


def test_post_body_and_method(local_server: str, public_loopback: Any) -> None:
    """Method, text body and headers are sent."""
    response = request_open_public(
        f"{local_server}/echo",
        method="put",
        data="é",
        headers={"Content-Type": "text/plain"},
    )
    seen = json.loads(response.body)
    assert seen["method"] == "PUT"
    assert seen["body"] == "é".encode().decode("latin-1")


def test_redirect_followed_and_rechecked(
    local_server: str, public_loopback: Any
) -> None:
    """A redirect is followed after its target is checked again."""
    target = f"{local_server}/ok"
    response = request_open_public(
        f"{local_server}/redirect?to={quote(target)}&code=301"
    )
    assert response.text == "héllo"
    assert response.url == target
    relative = request_open_public(f"{local_server}/redirect?to=/ok")
    assert relative.url == f"{local_server}/ok"


@pytest.mark.security
def test_redirect_to_private_refused(
    local_server: str, public_loopback: Any
) -> None:
    """A redirect to a private or non-http target is refused."""
    for target in (
        "http://10.0.0.1/",
        "http://169.254.169.254/latest/meta-data/",
        "file:///etc/passwd",
        "ftp://example.org/",
    ):
        with pytest.raises(UnsafeAddressError):
            request_open_public(
                f"{local_server}/redirect?to={quote(target)}", resolver=_local
            )


@pytest.mark.security
def test_redirect_host_not_allowed(
    local_server: str, public_loopback: Any
) -> None:
    """allowed_hosts applies to every hop."""
    base = _named(local_server, "a.test")
    other = _named(local_server, "b.test")
    with pytest.raises(UnsafeAddressError, match="not allowed"):
        request_open_public(
            f"{base}/redirect?to={quote(other + '/ok')}",
            allowed_hosts=["a.test"],
            resolver=_local,
        )


@pytest.mark.security
def test_redirect_drops_credentials_across_origins(
    local_server: str, public_loopback: Any
) -> None:
    """Credentials survive a same-origin redirect, not a cross-origin one."""
    headers = {
        "Authorization": "Bearer secret",
        "Cookie": "a=1",
        "X-Keep": "1",
    }
    same = request_open_public(
        f"{local_server}/redirect?to=/echo", headers=headers
    )
    assert json.loads(same.body)["authorization"] == "Bearer secret"
    other = _named(local_server, "other.test")
    cross = request_open_public(
        f"{local_server}/redirect?to={quote(other + '/echo')}",
        headers=headers,
        resolver=_local,
    )
    seen = json.loads(cross.body)
    assert seen["authorization"] is None
    assert seen["cookie"] is None


@pytest.mark.parametrize(
    "code,method,expected_method,expected_body",
    [
        (303, "POST", "GET", ""),
        (302, "POST", "GET", ""),
        (301, "PUT", "GET", ""),
        (307, "POST", "POST", "payload"),
        (308, "PUT", "PUT", "payload"),
        (302, "GET", "GET", ""),
        (303, "HEAD", "HEAD", None),
    ],
)
def test_redirect_methods(
    local_server: str,
    public_loopback: Any,
    code: int,
    method: str,
    expected_method: str,
    expected_body: str | None,
) -> None:
    """303/301/302 continue as GET without body; 307/308 keep them."""
    response = request_open_public(
        f"{local_server}/redirect?to=/echo&code={code}",
        method=method,
        data=None if method in ("GET", "HEAD") else b"payload",
        headers={"Content-Type": "text/plain"},
    )
    if expected_body is None:
        assert response.body == b""
        return
    seen = json.loads(response.body)
    assert seen["method"] == expected_method
    assert seen["body"] == expected_body
    if expected_body == "" and method != "GET":
        assert seen["content_type"] is None


def test_redirect_limits(local_server: str, public_loopback: Any) -> None:
    """Past max_redirects, or without Location, the 3xx raises."""
    with pytest.raises(HTTPError) as info:
        request_open_public(f"{local_server}/redirect?to=/ok", max_redirects=0)
    assert info.value.code == 302
    info.value.close()
    loop = f"{local_server}/redirect?to=" + quote("/redirect?to=/ok")
    with pytest.raises(HTTPError) as again:
        request_open_public(loop, max_redirects=1)
    again.value.close()
    assert request_open_public(loop, max_redirects=2).text == "héllo"
    with pytest.raises(HTTPError) as no_location:
        request_open_public(f"{local_server}/redirect")
    assert no_location.value.code == 302
    no_location.value.close()


def test_errors_and_limits(local_server: str, public_loopback: Any) -> None:
    """HTTP errors keep their status; size caps and bad limits raise."""
    with pytest.raises(HTTPError) as info:
        request_open_public(f"{local_server}/status/500")
    assert info.value.code == 500
    info.value.close()
    with pytest.raises(ValueError, match="larger than"):
        request_open_public(f"{local_server}/big", max_bytes=10)
    with pytest.raises(ValueError, match="larger than"):
        request_open_public(f"{local_server}/nolength", max_bytes=10)
    with pytest.raises(ValueError, match="negative"):
        request_open_public(f"{local_server}/ok", max_bytes=-1)
    with pytest.raises(ValueError, match="negative"):
        request_open_public(f"{local_server}/ok", max_redirects=-1)
    # Import | Standard Library
    import http.client

    with pytest.raises(http.client.IncompleteRead):
        request_open_public(f"{local_server}/short")


def test_connection_refused(public_loopback: Any) -> None:
    """A refused connection raises URLError."""
    with pytest.raises(URLError):
        request_open_public("http://127.0.0.1:9/", timeout=5)


@pytest.mark.security
def test_env_proxy_ignored(local_server: str, public_loopback: Any) -> None:
    """Environment proxies are never used."""
    with patch.dict("os.environ", {"http_proxy": "http://10.9.9.9:1"}):
        assert request_open_public(f"{local_server}/ok").text == "héllo"


def test_pinned_https_connection_wraps_for_host_name() -> None:
    """HTTPS connects to the pinned address and verifies the host name."""
    context = MagicMock(spec=ssl.SSLContext)
    raw = MagicMock(spec=socket.socket)
    with patch(
        "rite.net.request._request_pinned_opener.socket.create_connection",
        return_value=raw,
    ) as create:
        conn = PinnedHTTPSConnection(
            "hooks.example.com", address="93.184.216.34", context=context
        )
        conn.connect()
    create.assert_called_once_with(("93.184.216.34", 443), conn.timeout, None)
    context.wrap_socket.assert_called_once_with(
        raw, server_hostname="hooks.example.com"
    )


def test_pinned_https_handler_opens_over_pinned_connection() -> None:
    """The HTTPS handler hands do_open the pinned connection class."""
    handler = PinnedHTTPSHandler("93.184.216.34")
    assert isinstance(handler._context, ssl.SSLContext)  # type: ignore[attr-defined]
    with patch.object(handler, "do_open", return_value="resp") as do_open:
        assert handler.https_open(MagicMock()) == "resp"
    factory = do_open.call_args[0][0]
    assert factory.keywords == {"address": "93.184.216.34"}
    assert pinned_opener("93.184.216.34") is not None
