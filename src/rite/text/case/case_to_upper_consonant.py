def to_consonant_uppercase_case(text: str) -> str:
    """
    Convert all consonants in the text to uppercase.
    Example: 'Hello World' -> 'HeLLo WoRLD'

    Args:
        text: The text to convert.

    Returns:
        The text with uppercase consonants.
    """
    vowels = "aeiou"
    return "".join(
        char.upper() if char.lower() not in vowels else char for char in text
    )  # noqa E501
