"""HTML cleaning and section extraction stubs."""

from __future__ import annotations

from typing import List, Tuple


def extract_sections(raw_html: str) -> List[Tuple[str, str]]:
    """Return list of (section_name, section_text).

    Detect sections such as "Item 1A", "Item 7", etc. This is a stub and
    should be implemented with a robust parser and heuristics.
    """
    # TODO: parse HTML and detect sections reliably
    return []


def clean_text(html: str) -> str:
    """Basic HTML→text cleaning.

    TODO: Use BeautifulSoup/bleach/html5lib to extract readable text and
    remove navigation/boilerplate.
    """
    # TODO: implement robust parser + de-noising
    return ""


