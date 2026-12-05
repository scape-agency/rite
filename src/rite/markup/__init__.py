# =============================================================================
# Docstring
# =============================================================================

"""
Markup Module
=============

Markup language processing utilities.

Submodules
----------
- entities: HTML entity encoding
- html: HTML escaping, unescaping, shown text, element removal
- ical: iCalendar/vCard text escaping, line folding, UTC times, VTIMEZONE
- js: JavaScript string literals, script-safe JSON and one-line comments
- markdown: Markdown escaping, code spans, safe subset to HTML, to text,
  title split
- pdf: Text for PDF literal strings
- sanitize: URL, data-image, filename, HTML (allowlist) and CSS sanitization
- svg: SVG sanitization, lengths in pixels
- xml: XML escaping, invalid-character stripping, safe parsing, formatting,
  local names

Examples
--------
    >>> from rite.markup import html_to_text, html_escape
    >>> html_to_text("<p>Hello</p>")
    'Hello'
    >>> html_escape("<tag>")
    '&lt;tag&gt;'
    >>> from rite.markup import sanitize_url
    >>> sanitize_url("javascript:alert(1)")
    ''

"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Local Modules
from .entities import (
    entities_encode,
)
from .html import (
    html_code_spans,
    html_escape,
    html_remove_elements,
    html_to_text,
    html_unescape,
)
from .ical import (
    ical_build_vtimezone,
    ical_escape_text,
    ical_fold_line,
    ical_format_utc,
    ical_unescape_text,
    ical_unfold_lines,
    ICAL_UTC_FORMAT,
    MAX_LINE_OCTETS,
    MAX_VTIMEZONE_SPAN_YEARS,
)
from .js import js_comment, js_json, js_string
from .markdown import (
    markdown_code_span,
    markdown_escape,
    markdown_split_title,
    markdown_to_html,
    markdown_to_text,
)
from .pdf import pdf_escape_text
from .sanitize import (
    ALLOWED_ATTRIBUTES,
    ALLOWED_TAGS,
    css_import_targets,
    CSS_IMPORTS_MAX_SIZE,
    DATA_IMAGE_TYPES,
    DROPPED_TAGS,
    HOST_URL_SCHEMES,
    LINK_REL,
    SAFE_URL_SCHEMES,
    sanitize_css,
    sanitize_data_image,
    sanitize_html,
    sanitize_url,
)
from .svg import svg_length_px, SVG_NS, svg_sanitize, XLINK_NS
from .xml import (
    MAX_XML_BYTES,
    XML_DECLARATIONS,
    xml_escape,
    xml_format,
    XML_INVALID,
    xml_local_name,
    xml_parse_safe,
    xml_strip_invalid,
    xml_unescape,
)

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
    "ICAL_UTC_FORMAT",
    "LINK_REL",
    "MAX_LINE_OCTETS",
    "MAX_VTIMEZONE_SPAN_YEARS",
    "MAX_XML_BYTES",
    "SAFE_URL_SCHEMES",
    "SVG_NS",
    "XLINK_NS",
    "XML_DECLARATIONS",
    "XML_INVALID",
    "css_import_targets",
    "entities_encode",
    "html_code_spans",
    "html_escape",
    "html_remove_elements",
    "html_to_text",
    "html_unescape",
    "ical_build_vtimezone",
    "ical_escape_text",
    "ical_fold_line",
    "ical_format_utc",
    "ical_unescape_text",
    "ical_unfold_lines",
    "js_comment",
    "js_json",
    "js_string",
    "markdown_code_span",
    "markdown_escape",
    "markdown_split_title",
    "markdown_to_html",
    "markdown_to_text",
    "pdf_escape_text",
    "sanitize_css",
    "sanitize_data_image",
    "sanitize_html",
    "sanitize_url",
    "svg_length_px",
    "svg_sanitize",
    "xml_escape",
    "xml_format",
    "xml_local_name",
    "xml_parse_safe",
    "xml_strip_invalid",
    "xml_unescape",
]
