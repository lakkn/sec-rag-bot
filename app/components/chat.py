"""Chat UI wrapper: input, history, and message rendering.

This module renders a simple chat history view. Input handling and pipeline
calls are performed in `app.main`.
"""

from __future__ import annotations

from typing import Dict, List

import streamlit as st


def render_chat(chat_history: List[Dict[str, str]]) -> None:
    """Render the chat history.

    Parameters
    ----------
    chat_history
        List of messages, each with keys: "role" ("user"|"assistant") and "content" (str).
    """
    st.subheader("Conversation")
    if not chat_history:
        st.info("Ask a question to get started. This is a scaffold; answers are mocked.")
        return

    for message in chat_history:
        role = message.get("role", "assistant")
        content = message.get("content", "")
        with st.chat_message(role):
            st.write(content)


