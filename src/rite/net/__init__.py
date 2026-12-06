# =============================================================================
# Docstring
# =============================================================================

"""
Network Module
==============

Comprehensive networking utilities for HTTP, URLs, requests,
validation, and MIME types.

This module provides utilities organized into semantic submodules:

- email: Email addresses (domain, split)
- http: HTTP utilities (status codes, methods, headers, dates,
  Authorization, Retry-After, Accept, X-Forwarded-For, signatures)
- ip: IP addresses (parse, public/SSRF checks, networks, truncation)
- mime: MIME type utilities (guess type, parse, essence)
- request: HTTP requests (GET, POST, SSRF-safe public request)
- url: URL manipulation (parse, build, query, redirect/outbound checks)
- validation: Network validation (email, URL, IPv4/IPv6, port)

Examples
--------
>>> from rite.net import http_status_code, url_parse
>>> http_status_code(200)
'OK'
>>> result = url_parse("https://example.com/path")
>>> result.scheme
'https'

Legacy Classes
--------------
>>> from rite.net import BaseHTTPServer, SQLiteServer
>>> server = BaseHTTPServer(port=8000)

"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Local Modules
# Import | Email Utilities
from .email import email_domain, email_parse_tag_list, email_split

# Import | HTTP Utilities
from .http import (
    http_accept_quality,
    http_bearer_token,
    http_date_format,
    http_date_parse,
    http_forwarded_client,
    http_header_is_safe,
    http_is_method,
    http_is_retryable_status,
    http_parse_authorization,
    http_parse_etag,
    http_parse_headers,
    http_parse_range,
    http_parse_retry_after,
    http_signature_timestamped_sign,
    http_signature_timestamped_verify,
    http_status_code,
    http_validators_from_stat,
    RETRYABLE_STATUSES,
    VALID_HTTP_METHODS,
)

# Import | IP Utilities
from .ip import (
    ip_in_networks,
    ip_is_public,
    ip_parse,
    ip_resolve_public,
    ip_strip_port,
    ip_truncate,
    IPV4_EMBEDDING_NETWORKS,
    IPV6_GLOBAL_UNICAST,
    SHARED_ADDRESS_SPACE,
    UnsafeAddressError,
)

# Import | MIME Utilities
from .mime import (
    mime_essence,
    mime_guess_extension,
    mime_guess_type,
    mime_is_json,
    mime_parse,
)

# Import | Request Utilities
from .request import (
    request_get,
    request_open_public,
    request_post,
    RequestResponse,
)

# Import | Servers (Legacy)
from .servers.server_http import BaseHTTPServer
from .servers.server_sqlite import SQLiteServer
from .sse import sse_frame, sse_lines

# Import | URL Utilities
from .url import (
    ALLOWED_SCHEMES,
    MAX_URL_LENGTH,
    url_build,
    url_check_outbound,
    url_decode,
    url_encode,
    url_has_allowed_host_and_scheme,
    url_host_matches,
    url_host_within,
    url_hostname,
    url_is_local_path,
    url_parse,
    url_parse_query,
    url_with_query,
)

# Import | Validation Utilities
from .validation import (
    validation_is_email,
    validation_is_ipv4,
    validation_is_ipv6,
    validation_is_port,
    validation_is_url,
)

# =============================================================================
# Exports
# =============================================================================

__all__: list[str] = [
    "ALLOWED_SCHEMES",
    "BaseHTTPServer",
    "IPV4_EMBEDDING_NETWORKS",
    "IPV6_GLOBAL_UNICAST",
    "MAX_URL_LENGTH",
    "RETRYABLE_STATUSES",
    "RequestResponse",
    "SHARED_ADDRESS_SPACE",
    "SQLiteServer",
    "UnsafeAddressError",
    "VALID_HTTP_METHODS",
    "email_domain",
    "email_parse_tag_list",
    "email_split",
    "http_accept_quality",
    "http_bearer_token",
    "http_date_format",
    "http_date_parse",
    "http_forwarded_client",
    "http_header_is_safe",
    "http_is_method",
    "http_is_retryable_status",
    "http_parse_authorization",
    "http_parse_etag",
    "http_parse_headers",
    "http_parse_range",
    "http_parse_retry_after",
    "http_signature_timestamped_sign",
    "http_signature_timestamped_verify",
    "http_status_code",
    "ip_in_networks",
    "ip_is_public",
    "ip_parse",
    "ip_resolve_public",
    "ip_strip_port",
    "ip_truncate",
    "mime_essence",
    "mime_guess_extension",
    "mime_guess_type",
    "mime_is_json",
    "mime_parse",
    "request_get",
    "request_open_public",
    "request_post",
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
    "validation_is_email",
    "validation_is_ipv4",
    "validation_is_ipv6",
    "validation_is_port",
    "validation_is_url",
    "http_validators_from_stat",
    "sse_frame",
    "sse_lines",
]
