# =============================================================================
# Docstring
# =============================================================================

"""
Filename Sanitize Module
========================

Turn any text into a safe, portable ASCII file name.

"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Standard Library
import re
import unicodedata

# Import | Local Modules
from .filename_truncate import filename_truncate

# =============================================================================
# Constants
# =============================================================================

_INVALID = re.compile(r"[^A-Za-z0-9_.\-]+")
_INVALID_UNICODE = re.compile(r"[^\w.\-]+")
_WHITESPACE = re.compile(r"\s")
_DOTFILE = re.compile(r"\.[^.\s/\\]")
_RESERVED = frozenset(
    {"CON", "PRN", "AUX", "NUL"}
    | {f"COM{i}" for i in range(1, 10)}
    | {f"LPT{i}" for i in range(1, 10)}
)

# =============================================================================
# Functions
# =============================================================================


def filename_sanitize(
    filename: str,
    *,
    replacement: str = "",
    space_replacement: str | None = "_",
    max_length: int | None = 255,
    lowercase: bool = False,
    fallback: str = "file",
    suffix: str | None = None,
    ascii_only: bool = True,
) -> str:
    """
    Sanitize text into a safe file name (ASCII ``[A-Za-z0-9_.-]`` only).

    Steps: accents are transliterated (NFKD, ``résumé`` → ``resume``),
    other non-ASCII characters dropped and outer whitespace stripped; each
    inner whitespace character becomes ``space_replacement``; every run of
    other invalid characters (slashes, controls, NUL …) becomes
    ``replacement`` (removed by default). A dotfile keeps one leading dot
    (``.env``), other leading dots go (``../x`` → ``x``); a name that only
    became a dotfile (``日本.txt`` → ``.txt``) gets ``fallback`` in front.
    Trailing dots and spaces go (Windows refuses them), Windows device
    names (``CON``, ``nul.txt`` …) get a ``_`` prefix, and an empty result,
    ``.`` or ``..`` becomes ``fallback``. Truncation to ``max_length`` keeps
    the extension.

    Args:
        filename: The original name.
        replacement: Replaces each run of invalid characters.
        space_replacement: Replaces each whitespace character; ``None``
            treats whitespace like any other invalid character.
        max_length: The longest result (``None``: no limit).
        lowercase: Lower-case the result.
        fallback: The name used when nothing usable is left.
        suffix: An extension (such as ``".csv"``) appended unless the name
            already ends with it (case-insensitive).
        ascii_only: Transliterate to ASCII (``résumé`` → ``resume``). With
            ``False`` letters are kept (NFC) and only control, format and
            unassigned characters are removed.

    Returns:
        The sanitized file name.

    Examples:
        >>> filename_sanitize("my résumé (copy).pdf")
        'my_resume_copy.pdf'
        >>> filename_sanitize("../../etc/passwd")
        'etcpasswd'
        >>> filename_sanitize(".env")
        '.env'
        >>> filename_sanitize("日本.txt")
        'file.txt'
        >>> filename_sanitize("report 2024", replacement="-",
        ...                   space_replacement=None, suffix=".csv")
        'report-2024.csv'

    """
    original = str(filename)
    if ascii_only:
        text = unicodedata.normalize("NFKD", original)
        text = text.encode("ascii", "ignore").decode("ascii").strip()
    else:
        text = "".join(
            char
            for char in unicodedata.normalize("NFC", original)
            if not unicodedata.category(char).startswith("C")
        ).strip()
    if lowercase:
        text = text.lower()
    if space_replacement is not None:
        text = _WHITESPACE.sub(space_replacement, text)
    invalid = _INVALID if ascii_only else _INVALID_UNICODE
    text = invalid.sub(replacement, text).rstrip(". ")

    if text.startswith("."):
        if _DOTFILE.match(original.lstrip()):
            text = "." + text.lstrip(".")
        elif original.lstrip().startswith("."):
            text = text.lstrip(".")
        else:
            text = fallback + text
    if not text:
        text = fallback
    if text.split(".", 1)[0].upper() in _RESERVED:
        text = "_" + text
    if suffix and not text.lower().endswith(suffix.lower()):
        text += suffix

    if max_length is not None:
        text = filename_truncate(text, max_length).rstrip(". ")
        if not text:
            text = fallback[:max_length]
    return text


# =============================================================================
# Module Exports
# =============================================================================

__all__: list[str] = [
    "filename_sanitize",
]
