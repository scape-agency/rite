# =============================================================================
# Docstring
# =============================================================================

"""
Rite - Cryptography - Cipher - Autokey Cipher Module
====================================================

Provides functionality to encode and decode text using the Autokey cipher.

The Autokey cipher is a polyalphabetic substitution cipher that extends the key
with the plaintext itself during encoding, and with the decoded text during
decoding.

References
----------
- https://en.wikipedia.org/wiki/Autokey_cipher
- https://www.dcode.fr/autokey-cipher

"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# =============================================================================
# Functions
# =============================================================================


def _letters(text: str) -> str:
    """
    Return the lower-case ASCII letters of ``text``.

    Args:
        text: Any text.

    Returns:
        Only the ASCII letters, lower-cased.
    """
    return "".join(
        char.lower() for char in text if char.isascii() and char.isalpha()
    )


def _shift_char(c: str, k: str, decode: bool = False) -> str:
    """
    Shift ASCII letter ``c`` by lower-case key letter ``k``.

    Preserves the case of ``c``.

    Args:
        c: ASCII letter to shift.
        k: Lower-case ASCII key letter giving the shift.
        decode: Whether to decode (subtract) instead of encode (add).

    Returns:
        Shifted character.
    """
    base = ord("A") if c.isupper() else ord("a")
    offset_k = ord(k) - ord("a")
    if decode:
        offset_k = -offset_k
    return chr(base + (ord(c) - base + offset_k) % 26)


def encode_autokey_cipher(
    text: str,
    key: str,
) -> str:
    """
    Encode text using the Autokey cipher.

    The key stream is the key's letters followed by the plaintext's
    letters. Only ASCII letters are shifted; other characters are kept
    and do not use up key-stream letters.

    Args:
        text: The plaintext to encode.
        key: The cipher key (only its ASCII letters are used).

    Returns:
        Encoded ciphertext.

    Raises:
        ValueError: ``key`` holds no ASCII letter.

    Example:
        >>> encode_autokey_cipher("attack at dawn", "queenly")
        'qnxepv yt wtwp'
    """
    key_letters = _letters(key)
    if not key_letters:
        raise ValueError("Key must contain at least one ASCII letter.")
    key_stream = key_letters + _letters(text)
    result = []
    key_index = 0
    for char in text:
        if char.isascii() and char.isalpha():
            result.append(_shift_char(char, key_stream[key_index]))
            key_index += 1
        else:
            result.append(char)
    return "".join(result)


def decode_autokey_cipher(
    encoded_text: str,
    key: str,
) -> str:
    """
    Decode text using the Autokey cipher.

    Args:
        encoded_text: The ciphertext to decode.
        key: The original cipher key.

    Returns:
        Decoded plaintext.

    Raises:
        ValueError: ``key`` holds no ASCII letter.

    Example:
        >>> decode_autokey_cipher("qnxepv yt wtwp", "queenly")
        'attack at dawn'
    """
    key_stream = _letters(key)
    if not key_stream:
        raise ValueError("Key must contain at least one ASCII letter.")
    result: list[str] = []
    key_index = 0
    for char in encoded_text:
        if char.isascii() and char.isalpha():
            decoded_char = _shift_char(
                char, key_stream[key_index], decode=True
            )
            result.append(decoded_char)
            key_stream += decoded_char.lower()  # extend with plaintext
            key_index += 1
        else:
            result.append(char)
    return "".join(result)


# =============================================================================
# Exports
# =============================================================================

__all__: list[str] = [
    "decode_autokey_cipher",
    "encode_autokey_cipher",
]
