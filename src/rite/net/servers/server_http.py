# =============================================================================
# Docstring
# =============================================================================

"""
Rite - HTTP Server Module
=========================

This module provides a simple HTTP server implementation using Python's
built-in http.server library.

"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Standard Library
from http.server import BaseHTTPRequestHandler, HTTPServer
import logging
import urllib.parse

# =============================================================================
# Classes
# =============================================================================


class BaseHTTPServer(BaseHTTPRequestHandler):
    """
    HTTP Server Class
    =================

    A simple HTTP request handler that answers GET and POST requests.

    Attributes
    ----------
        max_body_bytes (int): Largest POST body read (413 above it).

    Methods
    -------
        do_GET(): Handle GET requests (``/`` and ``/info``).
        do_POST(): Handle POST requests (form bodies).
        _send_response(status_code, content, content_type): Send a
            response with ``Content-Type`` and ``Content-Length``.
        _handle_404(): Send 404 Not Found.
        run(server_class, handler_class, port, host): Run the server.
    """

    max_body_bytes: int = 1024 * 1024

    def do_GET(self) -> None:  # noqa: N802 - name fixed by http.server
        """
        Handle GET requests. Parses the request path and query parameters.

        Returns
        -------
            None
        """
        parsed_path = urllib.parse.urlparse(self.path)
        path = parsed_path.path
        query = urllib.parse.parse_qs(parsed_path.query)
        logging.info(
            "GET request,\nPath: %s\nQuery: %s\nHeaders:\n%s",
            path,
            query,
            self.headers,
        )

        if path == "/":
            self._send_response(
                200,
                "<h1>Welcome to the Python HTTP Server</h1>",
                "text/html; charset=utf-8",
            )
        elif path == "/info":
            self._send_response(
                200,
                str(query),
                "text/plain; charset=utf-8",
            )
        else:
            self._handle_404()

    def do_POST(self) -> None:  # noqa: N802 - name fixed by http.server
        """
        Handle POST requests. Parses the posted form data.

        A missing ``Content-Length`` reads no body; a malformed or negative
        one answers 400, one above :attr:`max_body_bytes` answers 413.

        Returns
        -------
            None
        """
        raw_length = str(self.headers.get("Content-Length") or "0").strip()
        if not (raw_length.isascii() and raw_length.isdigit()):
            self._send_response(
                400, "<h1>400 Bad Request</h1>", "text/html; charset=utf-8"
            )
            return
        content_length = int(raw_length)
        if content_length > self.max_body_bytes:
            self._send_response(
                413,
                "<h1>413 Content Too Large</h1>",
                "text/html; charset=utf-8",
            )
            return
        post_data = urllib.parse.parse_qs(
            self.rfile.read(content_length).decode("utf-8", errors="replace")
        )
        logging.info(
            "POST request,\nPath: %s\nHeaders:\n%s\nBody:\n%s\n",
            self.path,
            self.headers,
            post_data,
        )

        self._send_response(
            200,
            "<h1>POST request received</h1>",
            "text/html; charset=utf-8",
        )

    def _send_response(
        self,
        status_code: int,
        content: str | bytes,
        content_type: str,
    ) -> None:
        """
        Helper method to send HTTP responses.

        Args:
            status_code: HTTP status code.
            content: Response content (text is UTF-8).
            content_type: MIME type of the response content.
        """
        if isinstance(content, str):
            content = content.encode("utf-8")
        self.send_response(status_code)
        self.send_header("Content-Type", content_type)
        self.send_header("Content-Length", str(len(content)))
        self.end_headers()
        self.wfile.write(content)

    def _handle_404(self) -> None:
        """
        Helper method to handle 404 Not Found responses.

        Returns
        -------
            None
        """
        self._send_response(
            404,
            "<h1>404 Not Found</h1>",
            "text/html; charset=utf-8",
        )

    @staticmethod
    def run(
        server_class: type[HTTPServer] = HTTPServer,
        handler_class: type[BaseHTTPRequestHandler] | None = None,
        port: int = 8000,
        host: str = "127.0.0.1",
    ) -> None:
        """Run the HTTP server until interrupted.

        Args:
            server_class: HTTP server class to use. Defaults to
                :class:`http.server.HTTPServer`.
            handler_class: Request handler class. Defaults to
                :class:`BaseHTTPServer` if not provided.
            port: Port number to run the server on. Defaults to ``8000``.
            host: Interface to bind. Defaults to ``127.0.0.1`` (this
                machine only); pass ``""`` or ``"0.0.0.0"`` to listen on
                every interface.

        Returns:
            None.
        """
        if handler_class is None:
            handler_class = BaseHTTPServer
        logging.basicConfig(level=logging.INFO)
        server_address = (host, port)
        httpd = server_class(server_address, handler_class)
        logging.info("Starting httpd server on %s:%d", host or "*", port)
        try:
            httpd.serve_forever()
        except KeyboardInterrupt:
            pass  # pylint: disable=unnecessary-pass
        finally:
            httpd.server_close()
        logging.info("Stopping httpd server")


# =============================================================================
# Exports
# =============================================================================

__all__: list[str] = [
    "BaseHTTPServer",
]


# =============================================================================
# Main
# =============================================================================

if __name__ == "__main__":

    # Import | Standard Library
    import doctest

    doctest.testmod()
