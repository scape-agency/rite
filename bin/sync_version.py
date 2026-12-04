#!/usr/bin/env python3
"""Copy the version from ``pyproject.toml`` to the other version files.

``pyproject.toml`` holds the version (set with ``uv version``); this
script writes it to ``VERSION`` and to the fallback in
``src/rite/__version__.py``. Used by the ``bump-*`` make targets and by
semantic-release. Standard library only (Python 3.11+).
"""

# Import | Future
from __future__ import annotations

# Import | Standard Library
from pathlib import Path
import re
import sys
import tomllib

ROOT = Path(__file__).resolve().parent.parent
FALLBACK = re.compile(r'(__version__ = ")[^"]*(")')


def main() -> int:
    """Write the pyproject version to VERSION and __version__.py."""
    with (ROOT / "pyproject.toml").open("rb") as handle:
        version = tomllib.load(handle)["project"]["version"]
    (ROOT / "VERSION").write_text(f"{version}\n", encoding="utf-8")
    module = ROOT / "src" / "rite" / "__version__.py"
    text, count = FALLBACK.subn(
        rf"\g<1>{version}\g<2>", module.read_text(encoding="utf-8")
    )
    if count != 1:
        print(f"expected one fallback version in {module}", file=sys.stderr)
        return 1
    module.write_text(text, encoding="utf-8")
    print(version)
    return 0


if __name__ == "__main__":
    sys.exit(main())
