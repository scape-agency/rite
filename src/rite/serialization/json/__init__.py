# =============================================================================
# Docstring
# =============================================================================

"""
JSON Helpers
============

Read, write, encode, canonicalise, extract and repair JSON and JSON Lines.

"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Local Modules
from .json_canonical import json_canonical
from .json_canonical_hash import json_canonical_hash
from .json_dump import json_dump
from .json_dumps import json_dumps
from .json_encoder import JsonEncoder
from .json_extract import json_extract
from .json_load import json_load
from .json_loads import json_loads
from .json_repair import json_repair
from .json_validate import json_validate
from .jsonl_read import jsonl_read
from .jsonl_write import jsonl_write

# =============================================================================
# Module Exports
# =============================================================================

__all__: list[str] = [
    "JsonEncoder",
    "json_canonical",
    "json_canonical_hash",
    "json_dump",
    "json_dumps",
    "json_extract",
    "json_load",
    "json_loads",
    "json_repair",
    "json_validate",
    "jsonl_read",
    "jsonl_write",
]
