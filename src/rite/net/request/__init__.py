# =============================================================================
# Docstring
# =============================================================================

"""
Request Module
==============

HTTP request utilities.

This submodule provides utilities for making HTTP GET and POST
requests using the standard library, and an SSRF-safe request for URLs
from outside (``request_open_public``).

Examples
--------
>>> from rite.net.request import request_get
>>> response = request_get("http://example.com")  # doctest: +SKIP

"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Local Modules
from .request_get import request_get
from .request_open_public import request_open_public
from .request_post import request_post
from .request_response import RequestResponse

# =============================================================================
# Exports
# =============================================================================

__all__: list[str] = [
    "RequestResponse",
    "request_get",
    "request_open_public",
    "request_post",
]
