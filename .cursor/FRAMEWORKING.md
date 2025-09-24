You are a senior Python engineer. Read the repository’s context.md and create a minimal but production-ready PROJECT SCAFFOLD (framework only) for a Streamlit-based SEC RAG bot that ingests EDGAR 10-K HTML, chunks, embeds to Pinecone, retrieves, and answers with citations. DO NOT implement the heavy logic; leave TODOs and function stubs with clear docstrings and typed signatures. I will write the core code myself.

## Languages & stack

- Python 3.11+
- Streamlit for UI
- Pinecone for vector DB
- OpenAI `text-embedding-3-small` embeddings (1536 dims)
- Optional local reranker placeholder (do not ship model weights)
- No hidden magic; keep everything explicit & modular

## Deliverables

Create the following directory structure and files. Keep functions small, typed, documented, and mostly unimplemented (stubs with TODOs). Include minimal placeholder code so the app runs end-to-end with mock paths (no network calls unless explicitly marked as TODO).

.
├── app/
│ ├── **init**.py
│ ├── main.py # Streamlit entrypoint with left chat/right sources layout
│ ├── components/
│ │ ├── **init**.py
│ │ ├── chat.py # Chat UI wrapper: input, history, message rendering
│ │ ├── source_cards.py # Right panel: source cards, filter chips [10-K][10-Q][Call]
│ │ └── status_bar.py # Small status line: index status, ticker loaded, etc.
│ ├── services/
│ │ ├── **init**.py
│ │ ├── edgar_fetch.py # Fetch latest 10-K HTML by ticker (HTML, not PDF)
│ │ ├── html_clean.py # Clean HTML → text; section detection ("Item 1A", "Item 7", etc.)
│ │ ├── chunking.py # Token-aware chunking (~1,000–1,500) with ~150–200 overlap
│ │ ├── embeddings.py # OpenAI embedding client; batching; local cache
│ │ ├── pinecone_client.py # Index creation, upsert/query, metadata filters, namespaces per ticker
│ │ ├── rerank.py # Optional local cross-encoder reranker placeholder
│ │ ├── qa_pipeline.py # Retrieve → (optional rerank) → assemble context → LLM prompt (stub only)
│ │ └── caching.py # Simple file-based cache for raw HTML, cleaned text, and embeddings
│ ├── models/
│ │ ├── **init**.py
│ │ ├── types.py # Pydantic models for Chunk, Meta, SourceHit, QARequest, QAResponse
│ │ └── constants.py # Model names, chunk sizes, defaults (e.g., top_k=8)
│ └── utils/
│ ├── **init**.py
│ ├── logging.py # Logger setup
│ └── timing.py # Simple timing decorator for profiling
├── scripts/
│ ├── bootstrap_sample.py # Bootstrap a sample ticker end-to-end with mocks
│ └── smoke_questions.txt # 10–15 smoke-test questions (placeholders)
├── tests/
│ ├── **init**.py
│ ├── test_chunking.py # Unit tests for windowing/overlap math (no external calls)
│ ├── test_metadata.py # Ensures metadata schema present on chunks
│ └── test_pinecone_shape.py # Validates embedding dimension vs index config (mock)
├── .env.example # Placeholders for OPENAI_API_KEY, PINECONE_API_KEY, USER_AGENT
├── requirements.txt # streamlit, pydantic, pinecone-client, openai, tiktoken, beautifulsoup4, html5lib, requests, tenacity
├── Makefile # make setup / make run / make test / make fmt
├── README.md # Minimal run instructions; warns that core logic is TODO
└── context.md # (already present; do not modify)

## Core specifications from context.md (encode as comments/TODOs)

- Scope: 1 company; latest 10-K required; optional earnings call
- Chunking: ~1,000–1,500 tokens; ~150–200 overlap
- Metadata per chunk:
  {ticker, filing_type, filing_date, section, url, page_or_anchor, snippet}
- Embeddings: text-embedding-3-small (1536 dims); cosine; namespace per ticker
- Pinecone: index name `sec-rag`, metric cosine, dim 1536, starter pod
- Retrieval: top_k=8; optional rerank to 3–4
- Answering: “answer only from context; if missing, say not found”
- Output: 1–2 short quotes + Sources list (doc_type – section – link)
- Refuse if low confidence
- UI: Left chat, right sources; filter chips [10-K] [10-Q] [Call]
- Polish: cache embeddings; only embed new chunks; smoke tests; README bootstrap

## File content requirements (high level)

- app/main.py

  - Sets Streamlit page config; two-column layout
  - Left: chat input, message history in session_state
  - Right: source cards placeholder with filter chips (wired to session_state filters)
  - Wires up a minimal “Ask” button that calls qa_pipeline.answer() with MOCK data
  - DO NOT call OpenAI or Pinecone here; rely on services stubs

- services/edgar_fetch.py

  - def get_latest_10k_html(ticker: str) -> tuple[str, str]:
    """Return (raw_html, source_url). TODO: Implement EDGAR lookup with respectful User-Agent."""
    # TODO: implement EDGAR primary 10-K HTML discovery
    raise NotImplementedError

- services/html_clean.py

  - def extract_sections(raw_html: str) -> list[tuple[str, str]]:
    """Return list of (section_name, section_text). Detect 'Item 1A', 'Item 7', etc. TODO."""
  - def clean_text(html: str) -> str:
    """Basic HTML→text cleaning. TODO: robust parser + de-noising."""

- services/chunking.py

  - def chunk_text(text: str, target_tokens: int = 1200, overlap_tokens: int = 180) -> list[str]:
    """Token-aware chunking with overlap. TODO: use tiktoken for accurate counts."""
  - Include helper to create metadata objects per chunk.

- services/embeddings.py

  - def embed_texts(texts: list[str]) -> list[list[float]]:
    """Batch-embed texts with OpenAI; cache locally; respect rate limits. TODO."""
  - def ensure_dimension(vecs: list[list[float]], expected: int = 1536) -> None:
    """Validate embedding dims. Raise on mismatch."""

- services/pinecone_client.py

  - def ensure_index(name: str = "sec-rag", dimension: int = 1536, metric: str = "cosine") -> None: # TODO
  - def upsert_chunks(namespace: str, vectors: list[dict]) -> None: # TODO: batch size 50–200; retries
  - def query(namespace: str, query_vec: list[float], top_k: int = 8, filter: dict | None = None) -> list[dict]:
    """Return list of hits with metadata + scores. TODO."""

- services/rerank.py (optional)

  - def rerank(query: str, hits: list[dict], top_n: int = 4) -> list[dict]:
    """Placeholder for local cross-encoder reranker (e.g., bge-reranker-base). TODO: no model code now."""

- services/qa_pipeline.py

  - def assemble_context(hits: list[dict], max_tokens: int = 2000) -> str:
    """Concatenate top chunks into context window with separators; include short quotes. TODO."""
  - def answer(question: str, ticker: str, use_reranker: bool = False) -> dict:
    """
    Returns structured response:
    {
    "answer": str, # If missing context → 'not found' per spec
    "quotes": [str, ...], # 1–2 short quotes
    "sources": [ # doc_type – section – link
    {"doc_type": "10-K", "section": "Item 1A", "url": "...", "score": 0.87}
    ],
    "confidence": float
    }
    TODO: wire actual retrieval/embedding later; mock for now.
    """

- services/caching.py

  - Local disk cache helpers:
    - get/set raw HTML by ticker+date
    - get/set cleaned text and section splits
    - get/set embeddings by chunk hash
    - Use JSONL/Parquet simple approach; TODOs only

- models/types.py

  - Pydantic models: Chunk, Meta, SourceHit, QARequest, QAResponse

- components/\*

  - Minimal Streamlit elements with placeholders only. No business logic.

- scripts/bootstrap_sample.py

  - Skeleton script that:
    - Creates/ensures Pinecone index (stub)
    - Writes a MOCK 10-K HTML file to cache and runs the parse→chunk→embed→upsert flow with TODOs/mocks

- tests/\*

  - Focus on pure local logic (chunk window math, metadata completeness, dim checks). No network.

- README.md

  - One-command bootstrap section (mock-only)
  - Clear note: “Core logic intentionally left as TODO for learning”

- Makefile
  - setup: create venv, install requirements
  - run: streamlit run app/main.py
  - test: pytest -q
  - fmt: ruff/black if included (optional)

## Constraints

- NO heavy implementation. Use `raise NotImplementedError` or `TODO` comments.
- DO NOT include real API keys or secrets. Provide `.env.example` only.
- Keep all network/IO behind service boundaries; main.py must run even if services are stubs.
- Idempotent scaffolding: re-running shouldn’t overwrite user code without warning.

## Acceptance criteria

- `streamlit run app/main.py` starts and shows the two-column layout, with placeholder chat and empty sources cards.
- Unit tests run (even if trivial/mocked).
- Pinecone/OpenAI references exist but are NOT executed by default.
- All files contain typed function signatures, docstrings, and TODO markers guiding me where to implement.
