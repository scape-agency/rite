# Import | Local Modules
from ..slug.slugify import slugify


def to_slug_case(text: str) -> str:
    """
    Convert the text to slug case (URL-friendly format), as ``slugify``.
    Example: 'Hello World!' -> 'hello-world'

    Args:
        text: The text to convert to slug case.

    Returns:
        The text in slug case.
    """
    return slugify(text)
