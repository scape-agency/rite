def to_vowel_uppercase_case(text: str) -> str:
    """
    Convert all vowels in the text to uppercase.
    Example: 'Hello World' -> 'HEllO WOrld'

    Args:
        text: The text to convert.

    Returns:
        The text with uppercase vowels.
    """
    vowels = "aeiou"
    return "".join(
        char.upper() if char.lower() in vowels else char for char in text
    )  # noqa E501
