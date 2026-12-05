# =============================================================================
# Docstring
# =============================================================================

"""
MIME Module
===========

MIME type utilities.

This submodule provides utilities for working with MIME types,
including type guessing, parsing and the ``type/subtype`` essence.

Examples
--------
>>> from rite.net.mime import mime_guess_type, mime_parse
>>> mime_guess_type("file.json")
'application/json'
>>> mime_parse("text/html")
('text', 'html')

"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Local Modules
from .mime_essence import mime_essence
from .mime_guess_extension import mime_guess_extension
from .mime_guess_type import mime_guess_type
from .mime_is_json import mime_is_json
from .mime_parse import mime_parse

# =============================================================================
# Exports
# =============================================================================

__all__: list[str] = [
    "mime_essence",
    "mime_guess_extension",
    "mime_guess_type",
    "mime_is_json",
    "mime_parse",
]
