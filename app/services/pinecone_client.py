"""Pinecone client stubs."""

from __future__ import annotations

from typing import Dict, List, Optional


def ensure_index(name: str = "sec-rag", dimension: int = 1536, metric: str = "cosine") -> None:
    """Ensure Pinecone index exists (stub).

    TODO: initialize Pinecone client and create index if missing.
    """
    # TODO: implement index creation/check
    return None


def upsert_chunks(namespace: str, vectors: List[dict]) -> None:
    """Upsert chunk vectors (stub).

    Batch size should be 50–200 with retries in a real implementation.
    """
    # TODO: upsert via pinecone client
    return None


def query(
    namespace: str, query_vec: List[float], top_k: int = 8, filter: Optional[Dict] = None
) -> List[Dict]:
    """Return list of hits with metadata + scores (stub)."""
    # TODO: query pinecone index
    return []


