# Context: SEC RAG Bot (Pinecone Version)

## Scope

- 1 company at a time
- Data sources:
  - Latest 10-K (required)
  - Earnings call transcript (optional)
- Workflow:
  - Ask questions → grounded answers w/ citations in Streamlit

---

## Milestones

### Ingest (EDGAR)

- Fetch latest 10-K HTML by ticker → save raw HTML + source URL.
- Parse sections (e.g., “Item 1A”, “Item 7”) into clean text blocks.
- Chunk text: ~1,000–1,500 tokens, ~150–200 token overlap.
- Attach metadata:
  ```json
  {
    "ticker": "...",
    "filing_type": "...",
    "filing_date": "...",
    "section": "...",
    "url": "...",
    "page_or_anchor": "..."
  }
  ```

### Embed → Pinecone

- Model: `text-embedding-3-small` (1536 dims).
- Pinecone index:
  - metric: cosine
  - dimension: 1536
  - pods: 1 (starter)
  - name: `sec-rag`
- Upsert per chunk:
  - `id`
  - `values` (embedding)
  - `metadata` (fields + snippet)

### Retrieve → Rerank (optional)

- Query embedding → top_k=8 from Pinecone.
- (Optional) Local cross-encoder reranker (e.g., `bge-reranker-base`) → keep best 3–4.

### Answer w/ Citations

- Prompt LLM:
  > “Answer only from context; if missing, say not found.”
- Include:
  - 1–2 short quotes
  - Sources list: `doc_type – section – link`
- Refuse if context confidence low.

### Streamlit UI

- Left panel: Chat (Q → A).
- Right panel: Sources cards (section, score, open link).
- Filter chips: `[10-K] [10-Q] [Call]`.

### Polish

- Cache embeddings; only embed new chunks.
- Add 10–15 smoke-test questions.
- `README.md` with one-command bootstrap for a sample ticker.

---

## Practical Track: What You Need to Learn

### Must-Know (to ship MVP)

#### EDGAR basics (HTML over PDF)

- Locate primary 10-K document
- Respectful User-Agent
- Basic HTML parsing

#### Text processing & chunking

- Clean HTML → text
- Section detection (via headings)
- Token-aware chunking w/ overlap

#### Embeddings 101

- Concept: semantic vector space
- Cosine similarity
- Matching model dimension ↔ index
- Cost control: cache locally, batch embed

#### Pinecone essentials

- Create index (metric, dimension)
- Upsert/query with metadata filters
- Namespaces per ticker
- Handle rate limits + pagination (batch size ~50–200 vectors)

#### RAG prompting

- Use strict instruction: “Answer from context only”
- Output with quotes + explicit source list
- Graceful fallback: “not found”

#### Streamlit basics

- Inputs + session state for chat history
- Layout columns/expanders

---

## Repo Naming

- Recommended GitHub repo: **`sec-rag-streamlit`**
- Purpose: professional, descriptive, recruiter-friendly
