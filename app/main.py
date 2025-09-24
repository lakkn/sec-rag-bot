"""Streamlit entrypoint for the SEC RAG bot (scaffold only).

This file wires a minimal two-column layout with a left chat panel and a
right sources panel. It uses a mocked QA pipeline so the app can run without
network calls or heavy logic.

Per spec, DO NOT implement real retrieval, embedding, or EDGAR fetch here.
"""

from __future__ import annotations

import streamlit as st

from components.chat import render_chat
from components.source_cards import render_sources_panel
from components.status_bar import render_status_bar
from services import qa_pipeline


def _init_session_state() -> None:
    """Initialize Streamlit session state keys used by the UI."""
    if "chat_history" not in st.session_state:
        # Each message: {"role": "user"|"assistant", "content": str}
        st.session_state.chat_history = []
    if "sources" not in st.session_state:
        # List of source dicts as returned by qa_pipeline.answer
        st.session_state.sources = []
    if "filters" not in st.session_state:
        # Right-panel filter chips; all enabled by default
        st.session_state.filters = {"10-K": True, "10-Q": True, "Call": True}
    if "ticker" not in st.session_state:
        st.session_state.ticker = "AAPL"


def main() -> None:
    st.set_page_config(page_title="SEC RAG Bot (Scaffold)", layout="wide")
    _init_session_state()

    left_col, right_col = st.columns([2, 1], gap="large")

    with left_col:
        st.title("SEC RAG Bot")
        st.caption("Scaffold UI – core logic intentionally left as TODO")

        # Ticker input kept simple. No validation or network calls here.
        st.session_state.ticker = st.text_input("Ticker", value=st.session_state.ticker, max_chars=10)

        # Chat input and Ask button
        user_input = st.text_input("Ask a question", value="", placeholder="e.g., What are key risk factors?", key="chat_input")
        ask_col1, ask_col2 = st.columns([1, 6])
        with ask_col1:
            ask_clicked = st.button("Ask", type="primary")
        with ask_col2:
            use_reranker = st.toggle("Use reranker (mock)", value=False)

        if ask_clicked and user_input.strip():
            st.session_state.chat_history.append({"role": "user", "content": user_input.strip()})
            # Call mocked QA pipeline; no network or external dependencies.
            response = qa_pipeline.answer(
                question=user_input.strip(), ticker=st.session_state.ticker, use_reranker=use_reranker
            )
            st.session_state.chat_history.append({"role": "assistant", "content": response.get("answer", "")})
            st.session_state.sources = response.get("sources", [])

        render_chat(st.session_state.chat_history)

    with right_col:
        render_status_bar(index_status="stub", ticker=st.session_state.ticker)
        render_sources_panel(sources=st.session_state.sources, active_filters=st.session_state.filters)


if __name__ == "__main__":
    main()


