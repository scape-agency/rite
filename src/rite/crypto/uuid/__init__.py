# =============================================================================
# Docstring
# =============================================================================

"""
UUID Module
===========

Generate, derive and check UUIDs.

Examples
--------
>>> from rite.crypto.uuid import uuid_is_valid, uuid_string
>>> uuid_is_valid(uuid_string(), version=4)
True

"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Local Modules
from .uuid_find import uuid_find
from .uuid_from_name import uuid_from_name
from .uuid_get_version import uuid_get_version
from .uuid_hex import uuid_hex
from .uuid_is_random import uuid_is_random
from .uuid_is_valid import uuid_is_valid
from .uuid_parse import uuid_parse
from .uuid_random import uuid_random
from .uuid_string import uuid_string

# =============================================================================
# Exports
# =============================================================================

__all__: list[str] = [
    "uuid_find",
    "uuid_from_name",
    "uuid_get_version",
    "uuid_hex",
    "uuid_is_random",
    "uuid_is_valid",
    "uuid_parse",
    "uuid_random",
    "uuid_string",
]
