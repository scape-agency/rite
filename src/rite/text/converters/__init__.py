# =============================================================================
# Docstring
# =============================================================================

"""
Rite - String Converters Module
===============================

This module provides utilities for converting strings between
different formats.

Parsing text into values lives elsewhere: ``rite.conversion.types``
(``types_to_bool``, ``types_to_int``, ``types_to_float``),
``rite.numeric.conversion.conversion_to_decimal`` and
``rite.temporal.datetime.datetime_parse_iso``.

"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Local Modules
from .converter_string_to_binary import convert_string_to_binary

# =============================================================================
# Exports
# =============================================================================

__all__: list[str] = [
    "convert_string_to_binary",
]
