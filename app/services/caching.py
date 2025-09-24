"""Simple file-based cache helpers (stubs).

Use JSONL/Parquet or simple files to store raw HTML, cleaned text, sections,
and embeddings. These are only signatures and TODO notes for now.
"""

from __future__ import annotations

from typing import Any, Dict, List, Optional, Tuple


def get_raw_html(ticker: str, filing_date: str) -> Optional[Tuple[str, str]]:
    """Return cached (raw_html, source_url) if available."""
    # TODO: implement cache lookup
    return None


def set_raw_html(ticker: str, filing_date: str, raw_html: str, source_url: str) -> None:
    """Persist raw HTML and source URL to cache."""
    # TODO: implement cache write
    return None


def get_cleaned_text(ticker: str, filing_date: str) -> Optional[str]:
    """Return cleaned text if available."""
    # TODO: implement cache lookup
    return None


def set_cleaned_text(ticker: str, filing_date: str, text: str) -> None:
    """Persist cleaned text to cache."""
    # TODO: implement cache write
    return None


def get_sections(ticker: str, filing_date: str) -> Optional[List[Tuple[str, str]]]:
    """Return section splits if available."""
    # TODO: implement cache lookup
    return None


def set_sections(ticker: str, filing_date: str, sections: List[Tuple[str, str]]) -> None:
    """Persist section splits to cache."""
    # TODO: implement cache write
    return None


def get_embedding(chunk_hash: str) -> Optional[List[float]]:
    """Return embedding vector if cached."""
    # TODO: implement cache lookup
    return None


def set_embedding(chunk_hash: str, vector: List[float]) -> None:
    """Persist embedding vector to cache."""
    # TODO: implement cache write
    return None


