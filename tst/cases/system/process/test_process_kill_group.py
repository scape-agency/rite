# =============================================================================
# Test: process_kill_group
# =============================================================================

"""
Tests for rite.system.process.process_kill_group.
"""

# =============================================================================
# Imports
# =============================================================================


# Import | Future
from __future__ import annotations

# Import | Standard Library
import os
from pathlib import Path
import subprocess
import sys
import time
from typing import Any

# Import | Libraries
import pytest

# Import | Local Modules
from rite.system.process.process_kill_group import process_kill_group

# =============================================================================
# Test Functions
# =============================================================================


def _sleeper(**kwargs: Any) -> subprocess.Popen[bytes]:
    return subprocess.Popen(
        [sys.executable, "-c", "import time; time.sleep(60)"], **kwargs
    )


def test_process_kill_group_kills_and_reaps() -> None:
    """A session leader is killed and reaped."""
    child = _sleeper(start_new_session=True)
    process_kill_group(child)
    assert child.returncode is not None


POSIX_ONLY = pytest.mark.skipif(
    sys.platform == "win32", reason="process groups are POSIX-only"
)


@POSIX_ONLY
def test_process_kill_group_kills_grandchildren(tmp_path: Path) -> None:
    """The grandchild in the same group dies with the child."""
    marker = tmp_path / "pid"
    code = (
        "import subprocess, sys, time;"
        "p = subprocess.Popen([sys.executable, '-c', 'import time; time.sleep(60)']);"
        f"open({str(marker)!r}, 'w').write(str(p.pid));"
        "time.sleep(60)"
    )
    child = subprocess.Popen(
        [sys.executable, "-c", code], start_new_session=True
    )
    for _ in range(200):
        if marker.exists() and marker.read_text():
            break
        time.sleep(0.05)
    grandchild = int(marker.read_text())
    process_kill_group(child)
    for _ in range(200):
        try:
            os.kill(grandchild, 0)
        except ProcessLookupError:
            break
        # A zombie until init reaps it; check its state.
        if _is_zombie(grandchild):
            break
        time.sleep(0.05)
    else:
        pytest.fail("the grandchild survived")


def _is_zombie(pid: int) -> bool:
    result = subprocess.run(
        ["ps", "-o", "stat=", "-p", str(pid)],
        capture_output=True,
        text=True,
        check=False,
    )
    return result.stdout.strip().startswith("Z") or not result.stdout.strip()


@POSIX_ONLY
def test_process_kill_group_falls_back_to_kill(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    """When the group cannot be signalled, the child itself is killed."""
    child = _sleeper()

    def _refuse(pid: int, sig: int) -> None:
        raise ProcessLookupError(pid)

    monkeypatch.setattr(os, "killpg", _refuse)
    process_kill_group(child)
    assert child.returncode is not None


def test_process_kill_group_no_wait() -> None:
    """wait=False signals without reaping."""
    child = _sleeper(start_new_session=True)
    process_kill_group(child, wait=False)
    assert child.wait(timeout=10) is not None


def test_process_kill_group_reaped_child_not_signalled(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    """A child that was reaped already is left alone."""
    child = subprocess.Popen([sys.executable, "-c", "pass"])
    child.wait()
    calls: list[int] = []
    monkeypatch.setattr(
        os, "killpg", lambda pid, sig: calls.append(pid), raising=False
    )
    process_kill_group(child)
    assert calls == []


def test_process_kill_group_without_process_groups(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    """Without os.killpg (Windows) the child itself is killed and reaped."""
    child = _sleeper()
    monkeypatch.delattr(os, "killpg", raising=False)
    process_kill_group(child)
    assert child.returncode is not None
