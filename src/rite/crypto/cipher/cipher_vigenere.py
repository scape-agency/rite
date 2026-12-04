# =============================================================================
# Docstring
# =============================================================================

"""
Rite - Cryptography - Cipher - Vigenère Cipher Module
=====================================================

Provides functionality to encode and decode text using the Vigenère cipher.

The Vigenère cipher is a method of encrypting alphabetic text by using a
simple form of polyalphabetic substitution based on a keyword.

References
----------
- https://en.wikipedia.org/wiki/Vigen%C3%A8re_cipher
- https://www.dcode.fr/vigenere-cipher

"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# =============================================================================
# Functions
# =============================================================================


def _key_shifts(key: str) -> list[int]:
    """
    Return the shift (0-25) of every ASCII letter in ``key``.

    Args:
        key: The keyword; characters other than ASCII letters are skipped.

    Returns:
        One shift per key letter.

    Raises:
        ValueError: ``key`` holds no ASCII letter.
    """
    shifts = [
        ord(char) - ord("a")
        for char in key.lower()
        if char.isascii() and char.isalpha()
    ]
    if not shifts:
        raise ValueError("Key must contain at least one ASCII letter.")
    return shifts


def _apply(text: str, key: str, sign: int) -> str:
    """
    Shift the ASCII letters of ``text`` by the key letters times ``sign``.

    Args:
        text: The text to transform.
        key: The keyword.
        sign: ``1`` to encode, ``-1`` to decode.

    Returns:
        The transformed text; other characters are kept as they are.
    """
    shifts = _key_shifts(key)
    result = []
    key_index = 0
    for char in text:
        if char.isascii() and char.isalpha():
            shift = shifts[key_index % len(shifts)] * sign
            base = ord("A") if char.isupper() else ord("a")
            result.append(chr((ord(char) - base + shift) % 26 + base))
            key_index += 1
        else:
            result.append(char)
    return "".join(result)


def encode_vigenere_cipher(text: str, key: str) -> str:
    """
    Encode text using the Vigenère cipher.

    Only ASCII letters are shifted (case kept); every other character is
    preserved and does not use up a key letter.

    Args:
        text: The plaintext to encode.
        key: The keyword; only its ASCII letters are used.

    Returns:
        The encoded ciphertext.

    Raises:
        ValueError: ``key`` holds no ASCII letter.

    Example:
        >>> encode_vigenere_cipher("Attack at dawn", "LEMON")
        'Lxfopv ef rnhr'
    """
    return _apply(text, key, 1)


def decode_vigenere_cipher(encoded_text: str, key: str) -> str:
    """
    Decode text from the Vigenère cipher.

    Args:
        encoded_text: The ciphertext to decode.
        key: The keyword originally used to encode.

    Returns:
        The decoded plaintext.

    Raises:
        ValueError: ``key`` holds no ASCII letter.

    Example:
        >>> decode_vigenere_cipher("Lxfopv ef rnhr", "LEMON")
        'Attack at dawn'
    """
    return _apply(encoded_text, key, -1)


# =============================================================================
# Exports
# =============================================================================

__all__: list[str] = [
    "decode_vigenere_cipher",
    "encode_vigenere_cipher",
]
