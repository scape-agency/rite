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
from .json_depth_exceeds import json_depth_exceeds
from .json_dump import json_dump
from .json_dumps import json_dumps
from .json_encoder import JsonEncoder
from .json_equal import json_equal
from .json_extract import json_extract
from .json_load import json_load
from .json_loads import json_loads
from .json_loads_strict import json_loads_strict
from .json_repair import json_repair
from .json_schema_type_matches import json_schema_type_matches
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
    "json_equal",
    "json_extract",
    "json_load",
    "json_loads",
    "json_loads_strict",
    "json_repair",
    "json_schema_type_matches",
    "json_validate",
    "jsonl_read",
    "jsonl_write",
    "json_depth_exceeds",
]
