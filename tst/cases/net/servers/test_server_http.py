# =============================================================================
# Test: server_http
# =============================================================================

"""
Tests for rite.net.servers.server_http.
"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Standard Library
from collections.abc import Iterator
import http.client
from http.server import HTTPServer
import threading
from unittest.mock import MagicMock, patch

# Import | Libraries
import pytest

# Import | Local Modules
from rite.net.servers.server_http import BaseHTTPServer

# =============================================================================
# Fixtures
# =============================================================================


@pytest.fixture()
def served() -> Iterator[http.client.HTTPConnection]:
    """Serve BaseHTTPServer on 127.0.0.1 and yield a connection to it."""
    server = HTTPServer(("127.0.0.1", 0), BaseHTTPServer)
    thread = threading.Thread(
        target=server.serve_forever,
        kwargs={"poll_interval": 0.01},
        daemon=True,
    )
    thread.start()
    conn = http.client.HTTPConnection(
        "127.0.0.1", server.server_address[1], timeout=5
    )
    try:
        yield conn
    finally:
        conn.close()
        server.shutdown()
        server.server_close()
        thread.join(timeout=5)


def _get(
    conn: http.client.HTTPConnection, method: str, path: str, **kw: object
) -> tuple[int, bytes, http.client.HTTPResponse]:
    """Send one request and read the answer."""
    conn.request(method, path, **kw)  # type: ignore[arg-type]
    response = conn.getresponse()
    return response.status, response.read(), response


# =============================================================================
# Test Functions
# =============================================================================


def test_get_routes(served: http.client.HTTPConnection) -> None:
    """GET / and /info answer 200 with a Content-Length; others 404."""
    status, body, response = _get(served, "GET", "/")
    assert status == 200 and b"Welcome" in body
    assert response.getheader("Content-Length") == str(len(body))
    assert response.getheader("Content-Type") == "text/html; charset=utf-8"
    status, body, _ = _get(served, "GET", "/info?key=value")
    assert status == 200 and body == b"{'key': ['value']}"
    status, body, _ = _get(served, "GET", "/missing")
    assert status == 404 and b"404" in body


def test_post_routes(served: http.client.HTTPConnection) -> None:
    """POST reads the form body; bad or huge lengths are refused."""
    status, body, _ = _get(served, "POST", "/submit", body=b"key=test")
    assert status == 200 and b"POST request received" in body
    status, _, _ = _get(served, "POST", "/submit", body=b"x=\xff\xfe")
    assert status == 200


def test_post_without_length(served: http.client.HTTPConnection) -> None:
    """A POST without Content-Length reads no body."""
    served.putrequest("POST", "/submit")
    served.endheaders()
    response = served.getresponse()
    assert response.status == 200
    response.read()


@pytest.mark.parametrize(
    "length,status",
    [("abc", 400), ("-1", 400), (str(BaseHTTPServer.max_body_bytes + 1), 413)],
)
def test_post_bad_length(
    served: http.client.HTTPConnection, length: str, status: int
) -> None:
    """Malformed lengths answer 400, oversized ones 413."""
    served.putrequest("POST", "/submit")
    served.putheader("Content-Length", length)
    served.endheaders()
    response = served.getresponse()
    assert response.status == status
    response.read()


def test_send_response_bytes() -> None:
    """Bytes content is written as it is, with its length."""
    handler = MagicMock(spec=BaseHTTPServer)
    handler.wfile = MagicMock()
    BaseHTTPServer._send_response(
        handler, 200, b"abc", "application/octet-stream"
    )
    handler.send_header.assert_any_call("Content-Length", "3")
    handler.wfile.write.assert_called_once_with(b"abc")


@patch("rite.net.servers.server_http.logging")
def test_run_with_keyboard_interrupt(mock_logging: MagicMock) -> None:
    """run() binds to 127.0.0.1 by default and closes on Ctrl-C."""
    server_class = MagicMock()
    server = server_class.return_value
    server.serve_forever.side_effect = KeyboardInterrupt()
    BaseHTTPServer.run(server_class=server_class, port=8888)
    server_class.assert_called_once_with(("127.0.0.1", 8888), BaseHTTPServer)
    server.server_close.assert_called_once()


@patch("rite.net.servers.server_http.logging")
def test_run_custom_handler_and_host(mock_logging: MagicMock) -> None:
    """run() passes the handler and host on; closes after an error too."""
    server_class = MagicMock()
    server = server_class.return_value
    server.serve_forever.side_effect = RuntimeError("boom")
    with pytest.raises(RuntimeError):
        BaseHTTPServer.run(
            server_class=server_class,
            handler_class=BaseHTTPServer,
            port=1,
            host="",
        )
    server_class.assert_called_once_with(("", 1), BaseHTTPServer)
    server.server_close.assert_called_once()
