# =============================================================================
# Docstring
# =============================================================================

"""
URL Module
==========

URL parsing and manipulation utilities.

This submodule provides utilities for parsing, building, encoding,
and decoding URLs, appending query parameters, open-redirect and
outbound (SSRF) checks, and host names.

Examples
--------
>>> from rite.net.url import (
...     url_parse,
...     url_encode,
...     url_decode
... )
>>> url_encode("hello world")
'hello%20world'

"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Local Modules
from .url_build import url_build
from .url_check_outbound import ALLOWED_SCHEMES, url_check_outbound
from .url_decode import url_decode
from .url_encode import url_encode
from .url_has_allowed_host_and_scheme import (
    MAX_URL_LENGTH,
    url_has_allowed_host_and_scheme,
)
from .url_host_matches import url_host_matches
from .url_host_within import url_host_within
from .url_hostname import url_hostname
from .url_is_local_path import url_is_local_path
from .url_parse import url_parse
from .url_parse_query import url_parse_query
from .url_with_query import url_with_query

# =============================================================================
# Exports
# =============================================================================

__all__: list[str] = [
    "ALLOWED_SCHEMES",
    "MAX_URL_LENGTH",
    "url_build",
    "url_check_outbound",
    "url_decode",
    "url_encode",
    "url_has_allowed_host_and_scheme",
    "url_host_matches",
    "url_host_within",
    "url_hostname",
    "url_is_local_path",
    "url_parse",
    "url_parse_query",
    "url_with_query",
]
