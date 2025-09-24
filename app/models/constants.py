"""Constants for model names, chunk sizes, and defaults."""

from __future__ import annotations

EMBEDDING_MODEL = "text-embedding-3-small"
EMBEDDING_DIM = 1536

CHUNK_TARGET_TOKENS = 1200
CHUNK_OVERLAP_TOKENS = 180

PINECONE_INDEX = "sec-rag"
PINECONE_METRIC = "cosine"

RETRIEVAL_TOP_K = 8
RERANK_TOP_N = 4


