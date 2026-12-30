"""Deterministic text processing for RAG ingestion."""

import re


def normalize_text(text: str) -> str:
    """Normalize whitespace while preserving content."""
    if not isinstance(text, str):
        raise TypeError("Document content must be a string.")

    return re.sub(r"\s+", " ", text).strip()


def chunk_text(
    text: str,
    chunk_size: int = 200,
    overlap: int = 30,
) -> list[str]:
    """Split documents into overlapping word-based chunks."""

    if type(chunk_size) is not int or chunk_size <= 0:
        raise ValueError("Chunk size must be a positive integer.")

    if type(overlap) is not int or not 0 <= overlap < chunk_size:
        raise ValueError("Overlap must be smaller than chunk size.")

    words = normalize_text(text).split()

    if not words:
        return []

    chunks = []
    step = chunk_size - overlap

    for start in range(0, len(words), step):
        end = start + chunk_size
        chunks.append(" ".join(words[start:end]))

        if end >= len(words):
            break

    return chunks
