"""Right panel: source cards and filter chips (placeholders).

Renders a simple set of filter chips and a list of source hits. All data is
provided by the caller; this module does not query or compute anything.
"""

from __future__ import annotations

from typing import Dict, List

import streamlit as st


def _render_filter_chips(active_filters: Dict[str, bool]) -> None:
    st.markdown("**Filters**")
    cols = st.columns(len(active_filters))
    for idx, (label, is_on) in enumerate(active_filters.items()):
        with cols[idx]:
            # Update in place; the state is owned by the caller via st.session_state
            new_val = st.toggle(label, value=is_on, key=f"filter_{label}")
            active_filters[label] = new_val


def render_sources_panel(sources: List[Dict], active_filters: Dict[str, bool]) -> None:
    """Render the right panel with filters and source cards.

    Parameters
    ----------
    sources
        List of dictionaries with keys like: doc_type, section, url, score
    active_filters
        Mapping of doc type label to whether it is active.
    """
    st.subheader("Sources")
    _render_filter_chips(active_filters)

    if not sources:
        st.caption("No sources yet. Ask a question to see mocked citations.")
        return

    # Apply simple filter client-side
    enabled_types = {k for k, v in active_filters.items() if v}
    for hit in sources:
        doc_type = hit.get("doc_type", "")
        if doc_type and doc_type not in enabled_types:
            continue
        with st.container(border=True):
            st.markdown(f"**{hit.get('doc_type', 'Doc')} – {hit.get('section', 'Section')}**")
            st.write(hit.get("snippet", ""))
            url = hit.get("url")
            score = hit.get("score")
            if url:
                st.markdown(f"[Open source]({url})")
            if score is not None:
                st.caption(f"score: {score:.2f}")


