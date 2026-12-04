# =============================================================================
# Docstring
# =============================================================================

"""
Markdown Split Title
====================

Split a Markdown text into its leading ``# Title`` and the body.

"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# =============================================================================
# Functions
# =============================================================================


def markdown_split_title(text: str | None) -> tuple[str, str]:
    r"""
    Return ``(title, body)`` of a Markdown text.

    The title is the first line when it is a level-one ``# `` heading
    (after any blank lines), without its marks; the body is the rest,
    stripped. Without such a heading the title is ``""`` and the body the
    whole text, stripped.

    Args:
        text: The text; ``None`` reads as ``""``.

    Returns:
        The title and the body.

    Example:
        >>> markdown_split_title("\n# Plan #\n\nStep one.")
        ('Plan', 'Step one.')
        >>> markdown_split_title("## Not a title")
        ('', '## Not a title')
    """
    stripped = (text or "").strip()
    lines = stripped.splitlines()
    if lines and lines[0].startswith("# "):
        return (
            lines[0][2:].strip().strip("#").strip(),
            "\n".join(lines[1:]).strip(),
        )
    return "", stripped


# =============================================================================
# Module Exports
# =============================================================================

__all__: list[str] = ["markdown_split_title"]
