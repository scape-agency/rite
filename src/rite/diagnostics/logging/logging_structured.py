# =============================================================================
# Docstring
# =============================================================================

"""
Structured Logger
=================

Logger with structured output (JSON, key-value pairs).

Examples
--------
>>> from rite.diagnostics.logging import logging_structured
>>> logger = logging_structured("app")
>>> logger.info("User logged in", extra={"user_id": 123})

"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Standard Library
import json
import logging
import re

# Import | Local Modules
from .logging_json_formatter import _RESERVED, _text, LoggingJSONFormatter

# =============================================================================
# Functions
# =============================================================================


def logging_structured(
    name: str, level: int = logging.INFO, json_format: bool = True
) -> logging.Logger:
    """
    Create logger with structured output.

    Handlers are added only the first time a name is configured; later
    calls set the level and return the same logger.

    Args:
        name: Logger name.
        level: Logging level (default INFO).
        json_format: If True, output as JSON (see
            :class:`LoggingJSONFormatter`); else ``key=value`` pairs.

    Returns:
        Configured logger with structured formatter.

    Examples:
        >>> logger = logging_structured("app")
        >>> logger.info("Event occurred", extra={"user_id": 123})
        >>> logger = logging_structured("api", json_format=False)
        >>> logger.warning("Slow query", extra={"duration_ms": 500})
    """
    logger = logging.getLogger(name)
    logger.setLevel(level)

    if not logger.handlers:
        handler = logging.StreamHandler()

        formatter: logging.Formatter
        if json_format:
            formatter = LoggingJSONFormatter()
        else:
            formatter = _KeyValueFormatter()

        handler.setFormatter(formatter)
        logger.addHandler(handler)

    return logger


# =============================================================================
# Formatters
# =============================================================================

_BARE = re.compile(r"[\w.:-]+")


class _KeyValueFormatter(LoggingJSONFormatter):
    """Format log records as ``key="value"`` pairs (logfmt style)."""

    def format(self, record: logging.LogRecord) -> str:
        """Format log record as a key=value line; values are quoted."""
        pairs = [
            ("level", record.levelname),
            ("logger", record.name),
            ("message", record.getMessage()),
        ]
        pairs.extend(
            (key, value)
            for key, value in record.__dict__.items()
            if key not in _RESERVED and not key.startswith("_")
        )
        if record.exc_info:
            pairs.append(("exception", self.formatException(record.exc_info)))
        if record.stack_info:
            pairs.append(("stack", self.formatStack(record.stack_info)))
        # json.dumps quotes and escapes, so quotes and newlines in a value
        # cannot break the line apart. Level and logger stay bare when
        # they are plain words, as before.
        body = " ".join(
            (
                f"{key}={value}"
                if key in ("level", "logger") and _BARE.fullmatch(str(value))
                else f"{key}={json.dumps(_text(value))}"
            )
            for key, value in pairs
        )
        return f"{self.formatTime(record)} {body}"


# =============================================================================
# Module Exports
# =============================================================================

__all__: list[str] = ["logging_structured"]
