def to_spongebob_meme_case(text: str) -> str:
    """
    Alternates the case of each character in a mocking manner, starting with
    lowercase.
    Example: 'spongebob case' -> 'sPoNgEbOb cAsE'

    Args:
        text: The text to convert.

    Returns:
        The text in Spongebob Meme case.
    """
    return "".join(
        char.upper() if i % 2 else char.lower() for i, char in enumerate(text)
    )  # noqa E501
