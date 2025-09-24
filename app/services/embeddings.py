"""Embeddings client stubs (OpenAI) with local caching hooks."""

from __future__ import annotations

from typing import List


def embed_texts(texts: List[str]) -> List[List[float]]:
    """Batch-embed texts with OpenAI; cache locally; respect rate limits.

    This is a stub function. In the full implementation, use the
    `text-embedding-3-small` model (1536 dims) and only embed new chunks.
    """
    # TODO: implement OpenAI embedding calls with caching and retries
    # Return deterministic fake vectors for now to satisfy tests
    return [[0.0] * 1536 for _ in texts]


def ensure_dimension(vecs: List[List[float]], expected: int = 1536) -> None:
    """Validate embedding dims. Raise on mismatch."""
    for vec in vecs:
        if len(vec) != expected:
            raise ValueError(f"Embedding dimension {len(vec)} != expected {expected}")


