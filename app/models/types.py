"""Pydantic models for Chunk, Meta, SourceHit, QARequest, QAResponse."""

from __future__ import annotations

from typing import List, Optional

from pydantic import BaseModel, Field


class Meta(BaseModel):
    ticker: str
    filing_type: str = Field(default="10-K")
    filing_date: str = Field(default="")
    section: str = Field(default="")
    url: str = Field(default="")
    page_or_anchor: str = Field(default="")
    snippet: str = Field(default="")


class Chunk(BaseModel):
    id: str
    text: str
    metadata: Meta


class SourceHit(BaseModel):
    doc_type: str
    section: str
    url: str
    score: float
    snippet: Optional[str] = None


class QARequest(BaseModel):
    question: str
    ticker: str
    use_reranker: bool = False


class QAResponse(BaseModel):
    answer: str
    quotes: List[str]
    sources: List[SourceHit]
    confidence: float


