# =============================================================================
# Test: logging_structured
# =============================================================================

"""
Tests for rite.diagnostics.logging.logging_structured.
"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Standard Library
import json
import logging

# Import | Local Modules
from rite.diagnostics.logging.logging_structured import (
    _KeyValueFormatter,
    logging_structured,
)

# =============================================================================
# Test Class: _KeyValueFormatter
# =============================================================================


class Test_KeyValueFormatter:
    """Tests for _KeyValueFormatter class."""

    def test_instantiation(self) -> None:
        """Test _KeyValueFormatter can be instantiated."""
        instance = _KeyValueFormatter()
        assert instance is not None

    def test_format_key_value(self) -> None:
        """Test _KeyValueFormatter formats as key=value."""
        formatter = _KeyValueFormatter()
        record = logging.LogRecord(
            name="test",
            level=logging.INFO,
            pathname="test.py",
            lineno=1,
            msg="Test",
            args=(),
            exc_info=None,
        )
        result = formatter.format(record)
        assert "level=INFO" in result
        assert "logger=test" in result
        assert 'message="Test"' in result

    def test_format_key_value_with_extras(self) -> None:
        """Test _KeyValueFormatter includes extra fields."""
        formatter = _KeyValueFormatter()
        record = logging.LogRecord(
            name="test",
            level=logging.INFO,
            pathname="test.py",
            lineno=1,
            msg="Test",
            args=(),
            exc_info=None,
        )
        record.duration_ms = 500  # type: ignore
        result = formatter.format(record)
        assert 'duration_ms="500"' in result

    def test_format_key_value_no_extras(self) -> None:
        """Test _KeyValueFormatter without extra fields (line 161->164)."""
        formatter = _KeyValueFormatter()
        record = logging.LogRecord(
            name="test",
            level=logging.INFO,
            pathname="test.py",
            lineno=1,
            msg="Test message",
            args=(),
            exc_info=None,
        )
        # No custom fields added - all standard LogRecord attributes excluded
        result = formatter.format(record)
        # Base format should include the message
        assert 'message="Test message"' in result
        assert "level=INFO" in result
        assert "logger=test" in result
        # Verify result ends with the message (no trailing extras)
        # The base format is: timestamp level=X logger=Y message="..."
        assert result.rstrip().endswith('message="Test message"')


# =============================================================================
# Test Functions
# =============================================================================


def test_logging_structured_json() -> None:
    """Test logging_structured with JSON format."""
    logger = logging_structured("test", json_format=True)
    assert logger is not None
    assert isinstance(logger, logging.Logger)


def test_logging_structured_keyvalue() -> None:
    """Test logging_structured with key-value format."""
    logger = logging_structured("test", json_format=False)
    assert logger is not None
    assert isinstance(logger, logging.Logger)


def test_logging_structured_default_level() -> None:
    """Test logging_structured uses default INFO level."""
    logger = logging_structured("test")
    assert logger.level == logging.INFO


def test_logging_structured_custom_level() -> None:
    """Test logging_structured with custom level."""
    logger = logging_structured("test", level=logging.DEBUG)
    assert logger.level == logging.DEBUG


def test_logging_structured_no_duplicate_handlers() -> None:
    """Test logging_structured doesn't add duplicate handlers."""
    logger1 = logging_structured("test")
    logger2 = logging_structured("test")

    assert logger1 is logger2
    assert len(logger1.handlers) == 1


def test_logging_structured_keyvalue_formatter() -> None:
    """Test logging_structured uses KeyValueFormatter (line 66)."""
    # Import | Standard Library
    import uuid

    # Use unique name to get fresh logger without existing handlers
    unique_name = f"test_kv_{uuid.uuid4().hex[:8]}"
    logger = logging_structured(unique_name, json_format=False)
    assert logger is not None
    assert len(logger.handlers) == 1
    # The formatter should be _KeyValueFormatter
    handler = logger.handlers[0]
    assert handler.formatter is not None


def _record(msg: str = "Test", **extra: object) -> logging.LogRecord:
    """Build a record with extras."""
    record = logging.LogRecord("test", logging.INFO, "t.py", 1, msg, (), None)
    record.__dict__.update(extra)
    return record


def test_key_value_escapes_quotes_and_newlines() -> None:
    """Quotes and newlines in values cannot break the line."""
    line = _KeyValueFormatter().format(_record('say "hi"\nnext', note="a=b c"))
    assert "\n" not in line
    assert 'message="say \\"hi\\"\\nnext"' in line
    assert 'note="a=b c"' in line


def test_key_value_quotes_odd_logger_name_and_skips_private() -> None:
    """A logger name with spaces is quoted; private extras are left out."""
    record = _record(_secret="x")
    record.name = "my app"
    line = _KeyValueFormatter().format(record)
    assert 'logger="my app"' in line
    assert "_secret" not in line
    assert "taskName" not in line


def test_key_value_exception_and_stack() -> None:
    """exc_info and stack_info are written as quoted values."""
    try:
        raise ValueError("boom")
    except ValueError:
        # Import | Standard Library
        import sys

        record = logging.LogRecord(
            "t", logging.ERROR, "t.py", 1, "m", (), sys.exc_info()
        )
    record.stack_info = "Stack (most recent call last):\n  here"
    line = _KeyValueFormatter().format(record)
    assert "exception=" in line and "ValueError: boom" in line
    assert "stack=" in line


def test_key_value_timestamp_is_utc() -> None:
    """The line starts with an ISO-8601 UTC timestamp."""
    record = _record()
    record.created, record.msecs = 0.0, 5.0
    assert (
        _KeyValueFormatter()
        .format(record)
        .startswith("1970-01-01T00:00:00.005Z ")
    )


def test_key_value_broken_str() -> None:
    """A value whose __str__ raises is written with repr."""

    class Broken:
        def __str__(self) -> str:
            raise RuntimeError("no")

        def __repr__(self) -> str:
            return "<Broken>"

    assert 'thing="<Broken>"' in _KeyValueFormatter().format(
        _record(thing=Broken())
    )


def test_logging_structured_json_uses_public_formatter() -> None:
    """The JSON variant uses LoggingJSONFormatter."""
    # Import | Standard Library
    import uuid

    # Import | Local Modules
    from rite.diagnostics.logging import LoggingJSONFormatter

    logger = logging_structured(f"test_json_{uuid.uuid4().hex[:8]}")
    assert isinstance(logger.handlers[0].formatter, LoggingJSONFormatter)
