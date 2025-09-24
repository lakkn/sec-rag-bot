"""EDGAR fetch utilities (stub).

Per spec, we only define signatures and TODOs. No live network calls.
"""

from __future__ import annotations


def get_latest_10k_html(ticker: str) -> tuple[str, str]:
    """Return (raw_html, source_url) for the latest 10-K for `ticker`.

    TODO: Implement EDGAR primary 10-K HTML discovery and respectful fetching
    using a custom User-Agent per SEC guidelines.
    """
    # TODO: implement EDGAR primary 10-K HTML discovery
    raise NotImplementedError


