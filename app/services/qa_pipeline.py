"""QA pipeline stubs: retrieve → (optional rerank) → assemble context → answer.

Currently returns mocked data to enable end-to-end UI flow without external
dependencies.
"""

from __future__ import annotations

from typing import Dict, List


def assemble_context(hits: List[Dict], max_tokens: int = 2000) -> str:
    """Concatenate top chunks into context window with separators.

    Include short quotes as needed. This is a stub.
    """
    # TODO: assemble citations and quotes based on hits
    return "\n\n".join(h.get("snippet", "") for h in hits)[: max_tokens * 4]


def answer(question: str, ticker: str, use_reranker: bool = False) -> Dict:
    """
    Returns structured response:
    {
      "answer": str,  # If missing context → 'not found' per spec
      "quotes": [str, ...],
      "sources": [  # doc_type – section – link
        {"doc_type": "10-K", "section": "Item 1A", "url": "...", "score": 0.87}
      ],
      "confidence": float
    }

    TODO: wire actual retrieval/embedding later; mock for now.
    """
    # Mocked response to demonstrate UI wiring; replace with real pipeline later
    mocked_sources = [
        {
            "doc_type": "10-K",
            "section": "Item 1A",
            "url": "https://www.sec.gov/ixviewer/doc/",
            "snippet": "Risk factors include supply chain and market dynamics...",
            "score": 0.87,
        },
        {
            "doc_type": "10-K",
            "section": "Item 7",
            "url": "https://www.sec.gov/ixviewer/doc/",
            "snippet": "Management's Discussion and Analysis highlights revenue growth...",
            "score": 0.81,
        },
    ]

    quotes = [
        "\"Risk factors include supply chain and market dynamics\"",
        "\"Revenue growth driven by new product categories\"",
    ]

    response = {
        "answer": "This is a scaffolded, mocked answer. Implement retrieval to ground answers in context.",
        "quotes": quotes[:2],
        "sources": mocked_sources,
        "confidence": 0.4,
    }
    return response


