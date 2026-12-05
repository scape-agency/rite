# =============================================================================
# Test: process_prlimit_command
# =============================================================================

"""
Tests for rite.system.process.process_prlimit_command.
"""

# =============================================================================
# Imports
# =============================================================================


# Import | Future
from __future__ import annotations

# Import | Standard Library
import shutil
import sys

# Import | Libraries
import pytest

# Import | Local Modules
from rite.system.process.process_prlimit_command import (
    process_prlimit_command,
)

# =============================================================================
# Test Functions
# =============================================================================


@pytest.fixture
def linux(monkeypatch: pytest.MonkeyPatch) -> None:
    """Pretend to be Linux with prlimit installed."""
    monkeypatch.setattr(sys, "platform", "linux")
    monkeypatch.setattr(shutil, "which", lambda name: f"/usr/bin/{name}")


@pytest.mark.usefixtures("linux")
def test_process_prlimit_command_all_limits() -> None:
    """Each limit becomes its option, fractions rounded up."""
    assert process_prlimit_command(
        ("gs", "-q"), cpu_seconds=12.2, file_bytes=1024, memory_bytes=2**30
    ) == [
        "/usr/bin/prlimit",
        "--cpu=13",
        "--fsize=1024",
        f"--as={2**30}",
        "--",
        "gs",
        "-q",
    ]


@pytest.mark.usefixtures("linux")
def test_process_prlimit_command_some_limits() -> None:
    """Only the limits given are set; none gives the bare command."""
    assert process_prlimit_command(["x"], cpu_seconds=5) == [
        "/usr/bin/prlimit",
        "--cpu=5",
        "--",
        "x",
    ]
    assert process_prlimit_command(["x"]) == ["x"]


def test_process_prlimit_command_not_linux(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    """Off Linux the command is returned unchanged."""
    monkeypatch.setattr(sys, "platform", "darwin")
    cmd = ["x", "y"]
    result = process_prlimit_command(cmd, cpu_seconds=5)
    assert result == cmd
    assert result is not cmd


def test_process_prlimit_command_no_prlimit(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    """Without prlimit on the PATH the command is unchanged."""
    monkeypatch.setattr(sys, "platform", "linux")
    monkeypatch.setattr(shutil, "which", lambda name: None)
    assert process_prlimit_command(["x"], memory_bytes=10) == ["x"]


@pytest.mark.parametrize(
    "value", [0, -1, float("nan"), float("inf"), True, "5"]
)
def test_process_prlimit_command_refuses(value: object) -> None:
    """A limit that is not a positive finite number raises."""
    with pytest.raises(ValueError, match="cpu must be a positive number"):
        process_prlimit_command(["x"], cpu_seconds=value)  # type: ignore[arg-type]
