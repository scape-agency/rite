# =============================================================================
# Docstring
# =============================================================================

"""
Number Formatting Module
========================

Locale-aware number formatting with a small built-in locale table (after
CLDR), stdlib only: the output never depends on the host's ``locale``.

Examples
--------
>>> from rite.numeric.formatting import format_decimal, format_percent
>>> format_decimal(1234.5, 2, "de")
'1.234,50'
>>> format_percent(0.215, "nl")
'22%'

"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Local Modules
from .format_decimal import format_decimal
from .format_decimal_plain import format_decimal_plain
from .format_number_locale import format_number_locale
from .format_number_pattern import format_number_pattern
from .format_percent import format_percent
from .format_percent_plain import format_percent_plain
from .number_locale import NumberLocale
from .number_locales import NUMBER_LOCALES

# =============================================================================
# Exports
# =============================================================================

__all__: list[str] = [
    "NUMBER_LOCALES",
    "NumberLocale",
    "format_decimal",
    "format_decimal_plain",
    "format_number_locale",
    "format_number_pattern",
    "format_percent",
    "format_percent_plain",
]
