# =============================================================================
# Docstring
# =============================================================================

"""
HTTP Module
===========

HTTP protocol utilities.

This submodule provides utilities for HTTP status codes, methods,
headers (Authorization, Retry-After, Accept, dates, X-Forwarded-For)
and timestamped webhook signatures.

Examples
--------
>>> from rite.net.http import (
...     http_status_code,
...     http_is_method
... )
>>> http_status_code(200)
'OK'

"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Local Modules
from .http_accept_quality import http_accept_quality
from .http_bearer_token import http_bearer_token
from .http_date_format import http_date_format
from .http_date_parse import http_date_parse
from .http_forwarded_client import http_forwarded_client
from .http_header_is_safe import http_header_is_safe
from .http_is_method import http_is_method, VALID_HTTP_METHODS
from .http_is_retryable_status import (
    http_is_retryable_status,
    RETRYABLE_STATUSES,
)
from .http_parse_authorization import http_parse_authorization
from .http_parse_etag import http_parse_etag
from .http_parse_headers import http_parse_headers
from .http_parse_range import http_parse_range
from .http_parse_retry_after import http_parse_retry_after
from .http_signature_timestamped_sign import http_signature_timestamped_sign
from .http_signature_timestamped_verify import (
    http_signature_timestamped_verify,
)
from .http_status_code import http_status_code
from .http_validators_from_stat import http_validators_from_stat

# =============================================================================
# Exports
# =============================================================================

__all__: list[str] = [
    "RETRYABLE_STATUSES",
    "VALID_HTTP_METHODS",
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
    "http_validators_from_stat",
]
