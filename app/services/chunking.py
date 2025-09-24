"""Token-aware chunking with overlap (stub)."""

from __future__ import annotations

from typing import List


def chunk_text(text: str, target_tokens: int = 1200, overlap_tokens: int = 180) -> List[str]:
    """Split text into overlapping chunks.

    This is a stub. For correctness, integrate a tokenizer (e.g., tiktoken) to
    count tokens and perform windowing with the requested overlap.
    """
    # TODO: use tiktoken for accurate token counts
    if not text:
        return []
    # Placeholder: very naive paragraph-based splitting to have something to test against
    paragraphs = [p.strip() for p in text.split("\n\n") if p.strip()]
    return paragraphs[: max(1, len(paragraphs))]


def create_chunk_metadata(chunks: List[str], ticker: str) -> List[dict]:
    """Create simple metadata dicts per chunk (stub).

    Expected metadata in the full implementation:
    {ticker, filing_type, filing_date, section, url, page_or_anchor, snippet}
    """
    # TODO: fill full metadata once pipeline is implemented
    return [
        {
            "ticker": ticker,
            "filing_type": "10-K",
            "filing_date": "",
            "section": "",
            "url": "",
            "page_or_anchor": "",
            "snippet": chunk[:160],
        }
        for chunk in chunks
    ]


