# =============================================================================
# Docstring
# =============================================================================

"""
Text Processing Module
======================

This module provides text processing utilities similar to Python's str,
string, and textwrap modules.

The text module includes functions for:
- Case conversions (snake_case, camelCase, PascalCase, kebab-case, etc.)
- Slug generation for URL-friendly strings
- Text analysis (character frequency, word count, etc.)
- String sanitization and cleaning (one line, NUL removal, identifiers)
- Normalization for comparison (case folding, accent stripping)
- Text validation (numeric, alpha, alphanumeric)
- Text manipulation (truncate, clip, excerpt, pad, wrap)
- Text search (contains, starts_with, ends_with, find, count)
- Morse code encoding/decoding
- Random string generation

Example:
    >>> from rite.text import to_snake_case, slugify
    >>> to_snake_case("Hello World")
    'hello_world'
    >>> slugify("Hello World!")
    'hello-world'

"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Local Modules
from .analysis import (
    char_frequency,
    is_palindrome,
    longest_word,
    text_levenshtein,
    text_similarity,
    word_count,
)
from .case import (
    split_words,
    to_camel_case,
    to_constant_case,
    to_dot_case,
    to_kebab_case,
    to_lower_case,
    to_pascal_case,
    to_path_case,
    to_sentence_case,
    to_snake_case,
    to_title_case,
    to_upper_case,
)
from .manipulation import (
    text_clip,
    text_excerpt,
    text_pad_left,
    text_pad_right,
    text_split_values,
    text_truncate,
    text_truncate_bytes,
    text_truncate_middle,
    text_wrap,
)
from .morse import morse_decode, morse_encode
from .normalize import (
    text_fold,
    text_language_code,
    text_normalise_header,
    text_strip_accents,
)
from .random import random_alphanumeric, random_hex, random_string
from .sanitize import (
    EMAIL_REDACTED,
    ensure_str,
    has_nul,
    is_secret_name,
    one_line,
    redact_secrets,
    sanitize,
    sql_like_escape,
    sql_quote_identifier,
    sql_quote_literal,
    strip_nul,
    strip_unprintable,
    text_mask,
    text_redact_emails,
)
from .search import (
    text_contains,
    text_count,
    text_ends_with,
    text_find,
    text_find_excerpt,
    text_starts_with,
)
from .slug import (
    add_slug_prefix,
    add_slug_suffix,
    hash_slug,
    is_valid_slug,
    slugify,
    unique_slug,
)
from .validation import (
    text_is_alpha,
    text_is_alphanumeric,
    text_is_isbn,
    text_is_numeric,
    text_require_identifier,
)

# =============================================================================
# Exports
# =============================================================================

__all__: list[str] = [
    "add_slug_prefix",
    "add_slug_suffix",
    "char_frequency",
    "ensure_str",
    "has_nul",
    "hash_slug",
    "is_palindrome",
    "is_secret_name",
    "is_valid_slug",
    "longest_word",
    "morse_decode",
    "morse_encode",
    "one_line",
    "random_alphanumeric",
    "random_hex",
    "random_string",
    "redact_secrets",
    "sanitize",
    "slugify",
    "split_words",
    "sql_like_escape",
    "strip_nul",
    "strip_unprintable",
    "text_clip",
    "text_contains",
    "text_count",
    "text_ends_with",
    "text_excerpt",
    "text_find",
    "text_find_excerpt",
    "text_fold",
    "text_is_alpha",
    "text_is_alphanumeric",
    "text_is_numeric",
    "text_levenshtein",
    "text_mask",
    "text_normalise_header",
    "text_pad_left",
    "text_pad_right",
    "text_require_identifier",
    "text_split_values",
    "text_starts_with",
    "text_strip_accents",
    "text_truncate",
    "text_truncate_bytes",
    "text_wrap",
    "to_camel_case",
    "to_constant_case",
    "to_dot_case",
    "to_kebab_case",
    "to_lower_case",
    "to_pascal_case",
    "to_path_case",
    "to_sentence_case",
    "to_snake_case",
    "to_title_case",
    "to_upper_case",
    "unique_slug",
    "word_count",
    "EMAIL_REDACTED",
    "sql_quote_identifier",
    "sql_quote_literal",
    "text_redact_emails",
    "text_language_code",
    "text_similarity",
    "text_is_isbn",
    "text_truncate_middle",
]
