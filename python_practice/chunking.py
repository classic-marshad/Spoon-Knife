def split_text(text: str, chunk_size: int) -> list[str]:
    """Split text into fixed-size chunks.

    Raises:
        ValueError: If chunk_size is not greater than zero.
    """
    if chunk_size <= 0:
        raise ValueError("chunk_size must be greater than zero")

    return [
        text[i:i + chunk_size]
        for i in range(0, len(text), chunk_size)
    ]


if __name__ == "__main__":
    document = "Retrieval-Augmented Generation"
    print(split_text(document, 10))