# =============================================================================
# Docstring
# =============================================================================

"""
Email Module
============

Email address utilities (splitting, domain normalisation). Validation
lives in :mod:`rite.net.validation`.

Examples
--------
>>> from rite.net.email import email_domain, email_split
>>> email_domain("ann@Example.org")
'example.org'
>>> email_split("ann@example.org")
('ann', 'example.org')

"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Local Modules
from .email_domain import email_domain
from .email_parse_tag_list import email_parse_tag_list
from .email_split import email_split

# =============================================================================
# Exports
# =============================================================================

__all__: list[str] = [
    "email_domain",
    "email_parse_tag_list",
    "email_split",
]
