# =============================================================================
# Test: rite.net fixtures
# =============================================================================

"""
Shared fixtures for the rite.net tests: a local HTTP server on 127.0.0.1
(no test reaches the internet).
"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Standard Library
from collections.abc import Iterator
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
import json
import threading
from urllib.parse import parse_qs, urlsplit

# Import | Libraries
import pytest

# =============================================================================
# Classes
# =============================================================================


class _Handler(BaseHTTPRequestHandler):
    """Answers a few fixed routes used by the request tests."""

    def log_message(self, format: str, *args: object) -> None:  # noqa: A002
        """Keep the test output quiet."""

    def _send(
        self,
        status: int,
        body: bytes,
        content_type: str = "text/plain; charset=utf-8",
        extra: dict[str, str] | None = None,
        length: int | None = None,
    ) -> None:
        """Send one response."""
        self.send_response(status)
        self.send_header("Content-Type", content_type)
        self.send_header(
            "Content-Length", str(len(body) if length is None else length)
        )
        for key, value in (extra or {}).items():
            self.send_header(key, value)
        self.end_headers()
        if self.command != "HEAD":
            self.wfile.write(body)

    def _route(self) -> None:
        """Dispatch on the path."""
        parts = urlsplit(self.path)
        query = {k: v[0] for k, v in parse_qs(parts.query).items()}
        length = int(self.headers.get("Content-Length") or 0)
        body = self.rfile.read(length) if length else b""
        path = parts.path
        if path == "/ok":
            self._send(200, "héllo".encode())
        elif path == "/latin":
            self._send(
                200, "café".encode("latin-1"), "text/plain; charset=latin-1"
            )
        elif path == "/badcharset":
            self._send(200, b"abc", "text/plain; charset=no-such-charset")
        elif path == "/nocharset":
            self._send(200, b"\xff\xfeok", "application/octet-stream")
        elif path == "/big":
            self._send(200, b"x" * 2000)
        elif path == "/nolength":
            self.send_response(200)
            self.send_header("Content-Type", "text/plain")
            self.send_header("Connection", "close")
            self.end_headers()
            self.wfile.write(b"y" * 3000)
            self.close_connection = True
        elif path == "/short":
            self._send(200, b"12345", length=100)
            self.close_connection = True
        elif path.startswith("/status/"):
            code = int(path.rsplit("/", 1)[1])
            self._send(code, f"status {code}".encode())
        elif path == "/redirect":
            code = int(query.get("code", "302"))
            extra = {"Location": query["to"]} if "to" in query else {}
            self._send(code, b"", extra=extra)
        elif path == "/echo":
            payload = {
                "method": self.command,
                "body": body.decode("latin-1"),
                "authorization": self.headers.get("Authorization"),
                "cookie": self.headers.get("Cookie"),
                "content_type": self.headers.get("Content-Type"),
                "host": self.headers.get("Host"),
                "user_agent": self.headers.get("User-Agent"),
            }
            self._send(200, json.dumps(payload).encode(), "application/json")
        else:
            self._send(404, b"not found")

    do_GET = _route  # noqa: N815
    do_POST = _route  # noqa: N815
    do_PUT = _route  # noqa: N815
    do_HEAD = _route  # noqa: N815


# =============================================================================
# Fixtures
# =============================================================================


@pytest.fixture()
def local_server() -> Iterator[str]:
    """Run the routes on 127.0.0.1 and yield ``http://127.0.0.1:<port>``."""
    server = ThreadingHTTPServer(("127.0.0.1", 0), _Handler)
    thread = threading.Thread(
        target=server.serve_forever,
        kwargs={"poll_interval": 0.01},
        daemon=True,
    )
    thread.start()
    try:
        yield f"http://127.0.0.1:{server.server_address[1]}"
    finally:
        server.shutdown()
        server.server_close()
        thread.join(timeout=5)
