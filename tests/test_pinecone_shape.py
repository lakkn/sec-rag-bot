from __future__ import annotations

from app.models.constants import EMBEDDING_DIM
from app.services.embeddings import embed_texts, ensure_dimension


def test_embedding_dimension_matches_constant():
    vecs = embed_texts(["hello", "world"])
    ensure_dimension(vecs, expected=EMBEDDING_DIM)


