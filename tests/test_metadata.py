from __future__ import annotations

from app.services.chunking import create_chunk_metadata


def test_metadata_contains_required_keys():
    chunks = ["one", "two"]
    metas = create_chunk_metadata(chunks, ticker="AAPL")
    for m in metas:
        assert set(
            [
                "ticker",
                "filing_type",
                "filing_date",
                "section",
                "url",
                "page_or_anchor",
                "snippet",
            ]
        ).issubset(m.keys())


