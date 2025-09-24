"""Small status line: index status, ticker loaded, etc."""

from __future__ import annotations

import streamlit as st


def render_status_bar(index_status: str, ticker: str) -> None:
    """Render a concise status bar showing index and ticker state.

    Parameters
    ----------
    index_status
        Human-readable index status, e.g., "ready", "building", or "stub".
    ticker
        Current ticker loaded in the UI.
    """
    st.caption(f"Index: {index_status} · Ticker: {ticker}")


