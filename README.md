# SEC RAG Bot (Scaffold)

Minimal, production-ready scaffolding for a Streamlit-based RAG app over SEC EDGAR 10-K HTML. Core logic is intentionally left as TODO for learning.

## Quickstart

1. Create venv and install deps:

```bash
make setup
```

2. Run the UI:

```bash
make run
```

3. Run tests:

```bash
make test
```

## Notes

- Do not commit secrets. See `.env.example` and create your own `.env` locally.
- Real network calls (EDGAR, OpenAI, Pinecone) are stubbed. Wire them up under `app/services/*`.
- UI is left/right: chat on the left, sources on the right with filter chips.

## Tech

- Python 3.11+
- Streamlit UI
- Pinecone for vector DB (stubs)
- OpenAI `text-embedding-3-small` (1536 dims) (stubs)

## Acceptance

- `streamlit run app/main.py` shows the two-column layout and mocked answers.
- Unit tests run locally without network calls.
- All modules have typed signatures and TODO markers to guide implementation.
