# =============================================================================
# Docstring
# =============================================================================

"""
Sanitize Module
===============

Make content from outside safe: URLs, ``data:`` images, file names and
HTML (allowlist sanitizer on the standard library's HTML parser).

"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Local Modules
from .sanitize_css import sanitize_css
from .sanitize_css_import_targets import (
    css_import_targets,
    CSS_IMPORTS_MAX_SIZE,
)
from .sanitize_data_image import DATA_IMAGE_TYPES, sanitize_data_image
from .sanitize_html import (
    ALLOWED_ATTRIBUTES,
    ALLOWED_TAGS,
    DROPPED_TAGS,
    LINK_REL,
    sanitize_html,
)
from .sanitize_url import HOST_URL_SCHEMES, SAFE_URL_SCHEMES, sanitize_url

# =============================================================================
# Exports
# =============================================================================

__all__: list[str] = [
    "ALLOWED_ATTRIBUTES",
    "ALLOWED_TAGS",
    "CSS_IMPORTS_MAX_SIZE",
    "DATA_IMAGE_TYPES",
    "DROPPED_TAGS",
    "HOST_URL_SCHEMES",
    "LINK_REL",
    "SAFE_URL_SCHEMES",
    "css_import_targets",
    "sanitize_css",
    "sanitize_data_image",
    "sanitize_html",
    "sanitize_url",
]
