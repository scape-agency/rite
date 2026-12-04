# =============================================================================
# Test: MimeValidationError
# =============================================================================

"""
Tests for rite.filesystem.mimetype.mimetype_validation_error.
"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Local Modules
from rite.filesystem.mimetype.mimetype_validation_error import (
    MimeValidationError,
)

# =============================================================================
# Test Functions
# =============================================================================


def test_is_value_error() -> None:
    """MimeValidationError is a ValueError with a message."""
    error = MimeValidationError("bad type")
    assert isinstance(error, ValueError)
    assert str(error) == "bad type"
