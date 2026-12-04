# =============================================================================
# Docstring
# =============================================================================

"""
Number Locales
==============

Number conventions of common locales, after CLDR (stdlib only, no
``locale`` module, so the output never depends on the host).

Examples
--------
>>> from rite.numeric.formatting import NUMBER_LOCALES
>>> NUMBER_LOCALES["nl"].decimal
','

"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Standard Library
from types import MappingProxyType
from typing import Mapping

# Import | Local Modules
from .number_locale import NumberLocale

# =============================================================================
# Constants
# =============================================================================

_NBSP = " "
_NNBSP = " "
_APOS = "’"

#: Locale tag (lowercase, ``-`` separated) → :class:`NumberLocale`.
NUMBER_LOCALES: Mapping[str, NumberLocale] = MappingProxyType(
    {
        "en": NumberLocale(".", ",", "¤#", "#%"),
        "nl": NumberLocale(",", ".", "¤ #", "#%"),
        "de": NumberLocale(",", ".", "# ¤", "# %"),
        "de-at": NumberLocale(",", _NBSP, "¤ #", "# %"),
        "de-ch": NumberLocale(".", _APOS, "¤ #", "#%"),
        "fr": NumberLocale(",", _NNBSP, "# ¤", "#" + _NNBSP + "%"),
        "fr-ca": NumberLocale(",", _NBSP, "# ¤", "# %"),
        "fr-ch": NumberLocale(",", _NNBSP, "# ¤", "#%"),
        "it": NumberLocale(",", ".", "# ¤", "#%"),
        "it-ch": NumberLocale(".", _APOS, "¤ #", "#%"),
        "es": NumberLocale(",", ".", "# ¤", "# %", min_group=2),
        "pt": NumberLocale(",", ".", "¤ #", "#%"),
        "pt-pt": NumberLocale(",", _NBSP, "# ¤", "#%", min_group=2),
        "da": NumberLocale(",", ".", "# ¤", "# %"),
        "sv": NumberLocale(",", _NBSP, "# ¤", "# %"),
        "nb": NumberLocale(",", _NBSP, "# ¤", "# %"),
        "no": NumberLocale(",", _NBSP, "# ¤", "# %"),
        "fi": NumberLocale(",", _NBSP, "# ¤", "# %"),
        "pl": NumberLocale(",", _NBSP, "# ¤", "#%", min_group=2),
        "cs": NumberLocale(",", _NBSP, "# ¤", "# %"),
        "hu": NumberLocale(",", _NBSP, "# ¤", "#%"),
        "ro": NumberLocale(",", ".", "# ¤", "# %"),
        "el": NumberLocale(",", ".", "# ¤", "#%"),
        "ru": NumberLocale(",", _NBSP, "# ¤", "# %"),
        "uk": NumberLocale(",", _NBSP, "# ¤", "#%"),
        "tr": NumberLocale(",", ".", "¤#", "%#"),
        "ja": NumberLocale(".", ",", "¤#", "#%"),
        "ko": NumberLocale(".", ",", "¤#", "#%"),
        "zh": NumberLocale(".", ",", "¤#", "#%"),
    }
)

# =============================================================================
# Exports
# =============================================================================

__all__: list[str] = ["NUMBER_LOCALES"]
