# =============================================================================
# Docstring
# =============================================================================

"""
Hash Module
===========

Hash functions, HMAC, digest checks and stable fingerprints.

This submodule provides fixed-algorithm hashes (MD5, SHA family, SHA-3,
BLAKE2), a checked ``hashlib`` factory, HMAC with any algorithm,
constant-time comparison and verification, and digests of JSON values,
multi-part records and files.

Examples
--------
>>> from rite.crypto.hash import hash_sha256, hash_blake2b
>>> hash_sha256("hello")[:16]
'2cf24dba5fb0a30e'
>>> len(hash_blake2b("data"))
128

"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Local Modules
from .hash_blake2b import hash_blake2b
from .hash_blake2s import hash_blake2s
from .hash_compare import hash_compare
from .hash_file import hash_file
from .hash_hmac import hash_hmac
from .hash_json import hash_json
from .hash_md5 import hash_md5
from .hash_new import hash_new
from .hash_parts import hash_parts
from .hash_sha1 import hash_sha1
from .hash_sha3_256 import hash_sha3_256
from .hash_sha3_512 import hash_sha3_512
from .hash_sha256 import hash_sha256
from .hash_sha384 import hash_sha384
from .hash_sha512 import hash_sha512
from .hash_unit_interval import hash_unit_interval
from .hash_verify import hash_verify

# =============================================================================
# Exports
# =============================================================================

__all__: list[str] = [
    "hash_blake2b",
    "hash_blake2s",
    "hash_compare",
    "hash_file",
    "hash_hmac",
    "hash_json",
    "hash_md5",
    "hash_new",
    "hash_parts",
    "hash_sha1",
    "hash_sha256",
    "hash_sha384",
    "hash_sha3_256",
    "hash_sha3_512",
    "hash_sha512",
    "hash_unit_interval",
    "hash_verify",
]
