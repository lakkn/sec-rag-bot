"""Bootstrap a sample ticker end-to-end with mocks (skeleton).

This script demonstrates the flow without performing real network calls or
Pinecone operations. Replace stubs with real implementations as you build.
"""

from __future__ import annotations

from app.models.constants import EMBEDDING_DIM, PINECONE_INDEX
from app.services.embeddings import embed_texts, ensure_dimension
from app.services.pinecone_client import ensure_index, upsert_chunks


def main() -> None:
    ticker = "AAPL"
    ensure_index(name=PINECONE_INDEX, dimension=EMBEDDING_DIM)

    # Mocked document
    mock_texts = [
        "Item 1A. Risk Factors: Supply chain risks and market dynamics.",
        "Item 7. MD&A: Revenue growth driven by new product categories.",
    ]

    vecs = embed_texts(mock_texts)
    ensure_dimension(vecs, expected=EMBEDDING_DIM)

    vectors_payload = [
        {
            "id": f"{ticker}-chunk-{i}",
            "values": vec,
            "metadata": {"ticker": ticker, "filing_type": "10-K", "section": "mock"},
        }
        for i, vec in enumerate(vecs)
    ]

    upsert_chunks(namespace=ticker, vectors=vectors_payload)
    print("Bootstrap complete (mock). Replace stubs with real logic as you build.")


if __name__ == "__main__":
    main()


