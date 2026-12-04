# =============================================================================
# Test: LoggingJSONFormatter
# =============================================================================

"""
Tests for rite.diagnostics.logging.logging_json_formatter.
"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Standard Library
import json
import logging
import sys

# Import | Local Modules
from rite.diagnostics.logging import LoggingJSONFormatter

# =============================================================================
# Helpers
# =============================================================================


def _record(
    msg: str = "Test", *args: object, **extra: object
) -> logging.LogRecord:
    """Build a record with extras."""
    record = logging.LogRecord(
        "test", logging.INFO, "t.py", 1, msg, args, None
    )
    record.__dict__.update(extra)
    return record


# =============================================================================
# Tests
# =============================================================================


def test_fixed_keys_and_message_args() -> None:
    """Fixed keys are present and the message is formatted."""
    parsed = json.loads(LoggingJSONFormatter().format(_record("hi %s", "you")))
    assert parsed["message"] == "hi you"
    assert parsed["level"] == "INFO"
    assert parsed["logger"] == "test"
    assert set(parsed) == {"timestamp", "level", "logger", "message"}


def test_timestamp_is_iso_utc_with_millis() -> None:
    """The timestamp is UTC whatever the local zone."""
    record = _record()
    record.created, record.msecs = 86400.5, 500.0
    parsed = json.loads(LoggingJSONFormatter().format(record))
    assert parsed["timestamp"] == "1970-01-02T00:00:00.500Z"


def test_extras_flat_and_never_override_fixed_keys() -> None:
    """Extras go top level, cannot replace fixed keys, private skipped."""
    record = _record(user_id=7, _private=1)
    record.__dict__["logger"] = "spoofed"
    parsed = json.loads(LoggingJSONFormatter().format(record))
    assert parsed["user_id"] == 7
    assert parsed["logger"] == "test"
    assert "_private" not in parsed
    assert "taskName" not in parsed


def test_extras_nested() -> None:
    """flatten_extra=False puts extras under 'extra'."""
    parsed = json.loads(
        LoggingJSONFormatter(flatten_extra=False).format(_record(a=1))
    )
    assert parsed["extra"] == {"a": 1}
    assert "a" not in parsed


def test_no_extra_key_without_extras() -> None:
    """Nested mode adds no empty 'extra'."""
    parsed = json.loads(
        LoggingJSONFormatter(flatten_extra=False).format(_record())
    )
    assert "extra" not in parsed


def test_level_key_sort_keys_and_ascii() -> None:
    """level_key, sort_keys and ensure_ascii are honoured."""
    formatter = LoggingJSONFormatter(
        level_key="severity", sort_keys=True, ensure_ascii=False
    )
    line = formatter.format(_record("café"))
    parsed = json.loads(line)
    assert parsed["severity"] == "INFO"
    assert "café" in line
    assert list(parsed) == sorted(parsed)
    assert "\\u00e9" in LoggingJSONFormatter().format(_record("café"))


def test_exception_and_stack() -> None:
    """exc_info and stack_info are formatted."""
    try:
        raise ValueError("boom")
    except ValueError:
        record = logging.LogRecord(
            "t", logging.ERROR, "t.py", 1, "m", (), sys.exc_info()
        )
    record.stack_info = "Stack (most recent call last):\n  here"
    parsed = json.loads(LoggingJSONFormatter().format(record))
    assert "ValueError: boom" in parsed["exception"]
    assert parsed["stack"].startswith("Stack")


def test_cached_exc_text_without_exc_info() -> None:
    """A record that only has exc_text (e.g. pickled) keeps it."""
    record = _record()
    record.exc_text = "Traceback: cached"
    parsed = json.loads(LoggingJSONFormatter().format(record))
    assert parsed["exception"] == "Traceback: cached"


def test_unserialisable_values_use_str() -> None:
    """Objects JSON cannot encode are written with str()."""

    class Thing:
        def __str__(self) -> str:
            return "thing!"

    parsed = json.loads(LoggingJSONFormatter().format(_record(obj=Thing())))
    assert parsed["obj"] == "thing!"


def test_broken_str_and_repr_never_raise() -> None:
    """__str__ and __repr__ that raise give a placeholder."""

    class Broken:
        def __str__(self) -> str:
            raise RuntimeError("no str")

        def __repr__(self) -> str:
            raise RuntimeError("no repr")

    class ReprOnly:
        def __str__(self) -> str:
            raise RuntimeError("no str")

        def __repr__(self) -> str:
            return "<ReprOnly>"

    parsed = json.loads(
        LoggingJSONFormatter().format(_record(a=Broken(), b=ReprOnly()))
    )
    assert parsed["a"] == "<unrepresentable Broken>"
    assert parsed["b"] == "<ReprOnly>"


def test_nan_circular_and_huge_int_fall_back() -> None:
    """NaN, a cycle and a huge int still give valid JSON."""
    cycle: list[object] = []
    cycle.append(cycle)
    huge = 10**5000
    record = _record(nan=float("nan"), inf=float("inf"), cycle=cycle, ok=1.5)
    parsed = json.loads(LoggingJSONFormatter().format(record))
    assert parsed["nan"] == "nan"
    assert parsed["inf"] == "inf"
    assert parsed["cycle"] == "[[...]]"
    assert parsed["ok"] == 1.5
    parsed = json.loads(
        LoggingJSONFormatter().format(_record(big=huge, n=None))
    )
    assert parsed["big"].startswith("<unrepresentable")
    assert parsed["n"] is None
    parsed = json.loads(
        LoggingJSONFormatter().format(_record(cycle=cycle, small=12, t=True))
    )
    assert parsed["small"] == 12 and parsed["t"] is True


def test_dict_config_style_arguments() -> None:
    """fmt/datefmt/style are accepted for dictConfig."""
    formatter = LoggingJSONFormatter("%(message)s", "%H", "%", True)
    assert json.loads(formatter.format(_record()))["message"] == "Test"
    assert formatter.formatTime(_record(), "%H").endswith("Z")
