"""Connect document processing with lexical retrieval."""

from src.document_processor import chunk_text
from src.retrieval import rank_chunks


def retrieve_context(
    query: str,
    document: str,
    top_k: int = 5,
    chunk_size: int = 200,
    overlap: int = 30,
) -> list[dict]:
    """Return relevant document chunks for a query."""

    chunks = chunk_text(
        document,
        chunk_size=chunk_size,
        overlap=overlap,
    )

    return rank_chunks(query, chunks, top_k=top_k)
