# =============================================================================
# Test: cipher_vigenere
# =============================================================================

"""
Tests for rite.crypto.cipher.cipher_vigenere.
"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Libraries
import pytest

# Import | Local Modules
from rite.crypto.cipher.cipher_vigenere import (
    decode_vigenere_cipher,
    encode_vigenere_cipher,
)

# =============================================================================
# Test Functions
# =============================================================================


def test_encode_vigenere_cipher() -> None:
    """Test encode_vigenere_cipher() function."""
    result = encode_vigenere_cipher("HELLO", "KEY")
    assert isinstance(result, str)
    assert len(result) == len("HELLO")


def test_decode_vigenere_cipher() -> None:
    """Test decode_vigenere_cipher() function."""
    encoded = encode_vigenere_cipher("HELLO", "KEY")
    result = decode_vigenere_cipher(encoded, "KEY")
    assert result == "HELLO"
    assert isinstance(result, str)


def test_encode_vigenere_cipher_with_non_alpha() -> None:
    """Test encoding with non-alpha characters (line 60)."""
    result = encode_vigenere_cipher("HEL LO!", "KEY")
    assert " " in result
    assert "!" in result


def test_decode_vigenere_cipher_with_non_alpha() -> None:
    """Test decoding with non-alpha characters (line 91)."""
    encoded = encode_vigenere_cipher("A B C", "KEY")
    decoded = decode_vigenere_cipher(encoded, "KEY")
    assert decoded == "A B C"


def test_vigenere_cipher_lowercase() -> None:
    """Test with lowercase letters."""
    encoded = encode_vigenere_cipher("hello", "key")
    decoded = decode_vigenere_cipher(encoded, "key")
    assert decoded == "hello"


def test_vigenere_known_vector() -> None:
    """Classic example with key LEMON."""
    assert encode_vigenere_cipher("ATTACKATDAWN", "LEMON") == "LXFOPVEFRNHR"
    assert decode_vigenere_cipher("LXFOPVEFRNHR", "lemon") == "ATTACKATDAWN"


def test_vigenere_key_non_letters_skipped() -> None:
    """Non-letters in the key are ignored."""
    assert encode_vigenere_cipher("attack", "le-mon 1") == (
        encode_vigenere_cipher("attack", "lemon")
    )


def test_vigenere_non_ascii_text_kept() -> None:
    """Non-ASCII letters pass through and round-trip."""
    text = "Café ß Ж"
    encoded = encode_vigenere_cipher(text, "key")
    assert "é" in encoded and "ß" in encoded and "Ж" in encoded
    assert decode_vigenere_cipher(encoded, "key") == text


@pytest.mark.parametrize("key", ["", "123", "ü"])
def test_vigenere_key_without_letters(key: str) -> None:
    """A key with no ASCII letter raises ValueError."""
    with pytest.raises(ValueError):
        encode_vigenere_cipher("text", key)
    with pytest.raises(ValueError):
        decode_vigenere_cipher("text", key)
