# =============================================================================
# Test: sanitize_css_import_targets
# =============================================================================

"""
Tests for rite.markup.sanitize.sanitize_css_import_targets.
"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Standard Library
from typing import Any

# Import | Libraries
import pytest

# Import | Local Modules
from rite.markup.sanitize.sanitize_css_import_targets import css_import_targets

# =============================================================================
# Test Functions
# =============================================================================


@pytest.mark.parametrize(
    ("css", "expected"),
    [
        ("@import 'a.css';", ["a.css"]),
        ('@import "a.css" screen;', ["a.css"]),
        ("@import url(a.css);", ["a.css"]),
        ("@import url( 'a.css' ) layer(x);", ["a.css"]),
        ("@IMPORT url(https://x/a.css);", ["https://x/a.css"]),
        ("/* @import 'a.css'; */ @import 'b.css';", ["b.css"]),
        (
            "@import 'a.css'; @import 'a.css'; @import 'b.css';",
            ["a.css", "b.css"],
        ),
        ("p{color:red}", []),
        ("", []),
        (None, []),
    ],
)
def test_targets(css: Any, expected: list[str]) -> None:
    """Targets as written, distinct, comments ignored."""
    assert css_import_targets(css) == expected


def test_limit_and_distinct() -> None:
    """The limit applies after de-duplication, unless distinct is off."""
    css = "".join(f"@import 'x{i % 3}.css';" for i in range(9))
    assert css_import_targets(css) == ["x0.css", "x1.css", "x2.css"]
    assert css_import_targets(css, 2) == ["x0.css", "x1.css"]
    assert css_import_targets(css, 4, distinct=False) == [
        "x0.css",
        "x1.css",
        "x2.css",
        "x0.css",
    ]


def test_max_size() -> None:
    """Only the first max_size characters are read."""
    css = "p{}" * 10 + "@import 'late.css';"
    assert css_import_targets(css, max_size=30) == []
    assert css_import_targets(css, max_size=None) == ["late.css"]
    assert css_import_targets(css) == ["late.css"]
