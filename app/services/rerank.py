"""Optional local cross-encoder reranker placeholder."""

from __future__ import annotations

from typing import Dict, List


def rerank(query: str, hits: List[Dict], top_n: int = 4) -> List[Dict]:
    """Placeholder reranker.

    TODO: Integrate a local cross-encoder (e.g., bge-reranker-base) without
    shipping model weights here.
    """
    # TODO: implement local reranking
    return hits[:top_n]


