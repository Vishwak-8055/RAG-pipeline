"""Lightweight lexical retrieval for RAG documents."""

import math
import re
from collections import Counter


def tokenize(text: str) -> list[str]:
    if not isinstance(text, str):
        raise TypeError("Expected text as a string.")
    return re.findall(r"\w+", text.casefold())


def rank_chunks(
    query: str,
    chunks: list[str],
    top_k: int = 5,
) -> list[dict]:
    """Rank document chunks using cosine similarity."""

    if type(top_k) is not int or top_k <= 0:
        raise ValueError("top_k must be a positive integer.")

    query_terms = Counter(tokenize(query))

    if not query_terms:
        return []

    query_norm = math.sqrt(
        sum(v * v for v in query_terms.values())
    )

    results = []

    for index, chunk in enumerate(chunks):
        terms = Counter(tokenize(chunk))

        if not terms:
            continue

        dot = sum(
            count * terms.get(word, 0)
            for word, count in query_terms.items()
        )

        if not dot:
            continue

        norm = math.sqrt(sum(v * v for v in terms.values()))
        score = min(1.0, dot / (query_norm * norm))

        results.append({
            "index": index,
            "text": chunk,
            "score": score,
        })

    results.sort(key=lambda item: (-item["score"], item["index"]))

    return results[:top_k]
