# =============================================================================
# Docstring
# =============================================================================

"""
Cryptography Module
===================

Comprehensive cryptographic operations for hashing, encryption,
random generation, and UUIDs.

This module provides four main categories:

1. **Hashing** (hash submodule)
   - MD5, SHA-1, SHA-2 (256, 384, 512)
   - SHA-3 (256, 512)
   - BLAKE2b, BLAKE2s
   - HMAC with any algorithm, constant-time compare and verify
   - Digests of JSON values, record parts and files

2. **Ciphers** (cipher submodule)
   - Classical ciphers: Caesar, Vigenère, Atbash, ROT13
   - Transposition ciphers: Rail Fence, Scytale
   - Substitution ciphers: Playfair, Four Square, Baconian
   - Modern: XOR, Autokey

3. **Random** (random submodule)
   - Cryptographically secure random bytes, hex, strings, codes
   - Random integers and choices

4. **UUID** (uuid submodule)
   - UUID generation and validation
   - UUID version detection

Examples
--------
>>> from rite.crypto import hash_sha256, random_hex
>>> hash_sha256("hello")[:16]
'2cf24dba5fb0a30e'
>>> len(random_hex(16))
32

"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Local Modules
# Import | Local Modules - Ciphers
from .cipher import (
    decode_atbash_cipher,
    decode_autokey_cipher,
    decode_baconian_cipher,
    decode_caesar_cipher,
    decode_four_square_cipher,
    decode_playfair_cipher,
    decode_rail_fence_cipher,
    decode_rot13_cipher,
    decode_scytale_cipher,
    decode_transposition_cipher,
    decode_vigenere_cipher,
    decode_xor_cipher,
    encode_atbash_cipher,
    encode_autokey_cipher,
    encode_baconian_cipher,
    encode_caesar_cipher,
    encode_four_square_cipher,
    encode_playfair_cipher,
    encode_rail_fence_cipher,
    encode_rot13_cipher,
    encode_scytale_cipher,
    encode_transposition_cipher,
    encode_vigenere_cipher,
    encode_xor_cipher,
    four_square_cipher_pair,
)

# Import | Local Modules - Hashing
from .hash import (
    hash_blake2b,
    hash_blake2s,
    hash_compare,
    hash_file,
    hash_hmac,
    hash_json,
    hash_md5,
    hash_new,
    hash_parts,
    hash_sha1,
    hash_sha3_256,
    hash_sha3_512,
    hash_sha256,
    hash_sha384,
    hash_sha512,
    hash_unit_interval,
    hash_verify,
)

# Import | Local Modules - Random
from .random import (
    random_bytes,
    random_choice,
    random_hex,
    random_int,
    random_password,
    random_string,
    random_urlsafe,
)

# Import | Local Modules - UUID
from .uuid import (
    uuid_find,
    uuid_from_name,
    uuid_get_version,
    uuid_hex,
    uuid_is_random,
    uuid_is_valid,
    uuid_parse,
    uuid_random,
    uuid_string,
)

# =============================================================================
# Exports
# =============================================================================

__all__: list[str] = [
    "decode_atbash_cipher",
    "decode_autokey_cipher",
    "decode_baconian_cipher",
    "decode_caesar_cipher",
    "decode_four_square_cipher",
    "decode_playfair_cipher",
    "decode_rail_fence_cipher",
    "decode_rot13_cipher",
    "decode_scytale_cipher",
    "decode_transposition_cipher",
    "decode_vigenere_cipher",
    "decode_xor_cipher",
    "encode_atbash_cipher",
    "encode_autokey_cipher",
    "encode_baconian_cipher",
    "encode_caesar_cipher",
    "encode_four_square_cipher",
    "encode_playfair_cipher",
    "encode_rail_fence_cipher",
    "encode_rot13_cipher",
    "encode_scytale_cipher",
    "encode_transposition_cipher",
    "encode_vigenere_cipher",
    "encode_xor_cipher",
    "four_square_cipher_pair",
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
    "random_bytes",
    "random_choice",
    "random_hex",
    "random_int",
    "random_password",
    "random_string",
    "random_urlsafe",
    "uuid_find",
    "uuid_from_name",
    "uuid_get_version",
    "uuid_hex",
    "uuid_is_random",
    "uuid_is_valid",
    "uuid_parse",
    "uuid_random",
    "uuid_string",
]
