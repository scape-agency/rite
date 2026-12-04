# =============================================================================
# Docstring
# =============================================================================

"""
JSON Extract Module
===================

Find the JSON value in free text, such as a language model's answer with
prose and Markdown fences around it.

"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Standard Library
from collections.abc import Iterator
import json
import re
from typing import Any

# Import | Local Modules
from .json_repair import json_repair

# =============================================================================
# Constants
# =============================================================================

_FENCE = re.compile(
    r"```[ \t]*(?:jsonc|json5|json)?[ \t]*\n?(.*?)```",
    re.DOTALL | re.IGNORECASE,
)
_DECODER = json.JSONDecoder(strict=False)
_NAMES: dict[Any, str] = {dict: "object", list: "array", None: "value"}
_RAISE: Any = object()

# =============================================================================
# Helper Functions
# =============================================================================


def _want(kind: Any) -> type | None:
    """Return ``dict``, ``list`` or ``None`` (any) for a ``kind``."""
    if kind in (dict, "dict", "object"):
        return dict
    if kind in (list, "list", "array"):
        return list
    if kind in (any, object, None, "any"):
        return None
    raise ValueError(f"unknown JSON kind: {kind!r}")


def _sources(text: str) -> list[str]:
    """Return each fence's content, an unclosed fence's rest, the text."""
    sources = [match.strip() for match in _FENCE.findall(text)]
    if text.startswith("```") and not sources:
        rest = text.strip("`")
        sources.append(rest.split("\n", 1)[1] if "\n" in rest else rest)
    sources.append(text)
    return sources


def _pairs(want: type | None) -> list[tuple[str, str]]:
    """Return the bracket pairs to scan for ``want``."""
    pairs = [("{", "}"), ("[", "]")]
    if want is dict:
        return pairs[:1]
    if want is list:
        return pairs[1:]
    return pairs


def _decoded(sources: list[str], openers: str) -> Iterator[Any]:
    """Yield each value that parses from an opening bracket."""
    for source in sources:
        for index, char in enumerate(source):
            if char in openers:
                try:
                    yield _DECODER.raw_decode(source, index)[0]
                except ValueError:
                    continue


def _candidates(text: str, want: type | None) -> Iterator[Any]:
    """Yield every value worth trying, best first."""
    sources = _sources(text)
    for source in sources:
        try:
            yield json.loads(source, strict=False)
        except ValueError:
            pass
    pairs = _pairs(want)
    yield from _decoded(sources, "".join(opener for opener, _ in pairs))
    for source in sources:
        for opener, closer in pairs:
            start, end = source.find(opener), source.rfind(closer)
            if 0 <= start < end:
                try:
                    yield json.loads(
                        json_repair(source[start : end + 1]),
                        strict=False,
                    )
                except ValueError:
                    continue


# =============================================================================
# Functions
# =============================================================================


def json_extract(
    text: str | None,
    kind: Any = dict,
    *,
    default: Any = _RAISE,
) -> Any:
    r"""
    Return the first JSON value of ``kind`` found in ``text``.

    Tried in order, the first value of that kind wins:

    1. the whole text, and each fenced block (```json … ```, also one whose
       closing fence is missing), parsed as they are;
    2. the first value that parses from an opening ``{`` or ``[`` in the
       fences, then in the whole text (prose around it is ignored);
    3. the outermost ``{…}`` (or ``[…]``) block after
       :func:`json_repair` (trailing commas, single quotes).

    Parsing is lenient: a raw line break or tab inside a string is
    accepted. With ``kind=list`` an array wrapped in an object
    (``{"items": [...]}``) is found too.

    Args:
        text: The text (``None`` counts as empty).
        kind: ``dict`` (an object, default), ``list`` (an array) or ``any``
            (either); ``"dict"``, ``"list"``, ``"any"`` work too.
        default: Returned instead of raising when nothing is found.

    Returns:
        The value found, or ``default``.

    Raises:
        ValueError: If nothing of ``kind`` parses (and no ``default``), or
            ``kind`` is unknown.

    Examples:
        >>> json_extract('Sure! ```json\n{"a": 1}\n``` Hope it helps.')
        {'a': 1}
        >>> json_extract("Result: [1, 2,]", list)
        [1, 2]
        >>> json_extract("no json here", default={})
        {}

    """
    want = _want(kind)
    raw = str(text or "").strip()
    for value in _candidates(raw, want):
        if (want is None and isinstance(value, (dict, list))) or (
            want is not None and isinstance(value, want)
        ):
            return value
    if default is not _RAISE:
        return default
    raise ValueError(f"no JSON {_NAMES[want]} in text")


# =============================================================================
# Module Exports
# =============================================================================

__all__: list[str] = [
    "json_extract",
]
