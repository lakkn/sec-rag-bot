from __future__ import annotations

from app.services.chunking import chunk_text


def test_chunk_text_handles_empty():
    assert chunk_text("") == []


def test_chunk_text_returns_paragraphs():
    text = "para1\n\npara2\n\npara3"
    chunks = chunk_text(text)
    assert len(chunks) == 3
    assert chunks[0] == "para1"


