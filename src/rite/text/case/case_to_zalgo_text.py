# Import | Standard Library
import random


def to_zalgo_text_case(text: str) -> str:
    """
    Add a glitch-like effect to the text with Zalgo characters.
    Note: This is a simplified version for demonstration.

    Args:
        text: The text to convert.

    Returns:
        The text with Zalgo effect.
    """
    zalgo_chars = [chr(i) for i in range(0x0300, 0x0370)]
    return "".join(
        char + "".join(random.choices(zalgo_chars, k=2)) for char in text
    )  # noqa E501
