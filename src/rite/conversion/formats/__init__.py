# =============================================================================
# Docstring
# =============================================================================

"""
Format Conversions
==================

Decode JSON; encode and decode base64, base64url, base32, hex, URL quoting,
data URLs and text.

"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Local Modules
from .formats_base32_decode import formats_base32_decode
from .formats_base32_encode import formats_base32_encode
from .formats_base64_decode import formats_base64_decode
from .formats_base64_encode import formats_base64_encode
from .formats_base64url_decode import formats_base64url_decode
from .formats_base64url_encode import formats_base64url_encode
from .formats_base64url_uint import formats_base64url_uint
from .formats_data_url_decode import formats_data_url_decode
from .formats_data_url_encode import formats_data_url_encode
from .formats_hex_decode import formats_hex_decode
from .formats_hex_encode import formats_hex_encode
from .formats_json_decode import formats_json_decode
from .formats_text_decode import formats_text_decode
from .formats_text_decode_error import TextDecodeError, TextDecodeReason
from .formats_url_decode import formats_url_decode
from .formats_url_encode import formats_url_encode

# =============================================================================
# Module Exports
# =============================================================================

__all__: list[str] = [
    "formats_base32_decode",
    "formats_base32_encode",
    "formats_base64_decode",
    "formats_base64_encode",
    "formats_base64url_decode",
    "formats_base64url_encode",
    "formats_data_url_decode",
    "formats_data_url_encode",
    "formats_hex_decode",
    "formats_hex_encode",
    "formats_json_decode",
    "formats_text_decode",
    "formats_url_decode",
    "formats_url_encode",
    "TextDecodeError",
    "TextDecodeReason",
    "formats_base64url_uint",
]
