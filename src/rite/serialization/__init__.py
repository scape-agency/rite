# =============================================================================
# Docstring
# =============================================================================

"""
Serialization Module
====================

CSV, INI, JSON (and JSON Lines), pickle, PNG chunks, TOML and XLSX (read)
helpers.

"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Local Modules
from .csv import (
    csv_count_delimiter,
    csv_detect_delimiter,
    CSV_FORMULA_PREFIXES,
    csv_neutralise,
    csv_neutralise_row,
    csv_read,
    csv_sniff_dialect,
    csv_text,
    csv_unneutralise,
    csv_write,
)
from .ini import ini_get, ini_read, ini_set, ini_write
from .isobmff import isobmff_boxes
from .json import (
    json_canonical,
    json_canonical_hash,
    json_depth_exceeds,
    json_dump,
    json_dumps,
    json_equal,
    json_extract,
    json_load,
    json_loads,
    json_loads_strict,
    json_repair,
    json_schema_type_matches,
    json_validate,
    JsonEncoder,
    jsonl_read,
    jsonl_write,
)
from .pickle import pickle_dump, pickle_dumps, pickle_load, pickle_loads
from .png import png_chunk
from .riff import riff_chunk
from .toml import toml_load, toml_loads
from .xlsx import (
    xlsx_column_index,
    xlsx_column_letter,
    xlsx_read_rows,
    xlsx_sheet_name,
    xlsx_sheet_names,
    XlsxError,
    XlsxFormula,
)

# =============================================================================
# Module Exports
# =============================================================================

__all__: list[str] = [
    "CSV_FORMULA_PREFIXES",
    "JsonEncoder",
    "XlsxError",
    "XlsxFormula",
    "csv_count_delimiter",
    "csv_detect_delimiter",
    "csv_neutralise",
    "csv_neutralise_row",
    "csv_read",
    "csv_sniff_dialect",
    "csv_text",
    "csv_unneutralise",
    "csv_write",
    "ini_get",
    "ini_read",
    "ini_set",
    "ini_write",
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
    "pickle_dump",
    "pickle_dumps",
    "pickle_load",
    "pickle_loads",
    "png_chunk",
    "toml_load",
    "toml_loads",
    "xlsx_column_index",
    "xlsx_column_letter",
    "xlsx_read_rows",
    "xlsx_sheet_name",
    "xlsx_sheet_names",
    "json_depth_exceeds",
    "isobmff_boxes",
    "riff_chunk",
]
