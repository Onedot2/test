def reverse_words(text: str) -> str:
    """Reverse the order of words in text."""
    return " ".join(reversed(text.split()))
