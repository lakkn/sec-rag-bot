"""HTML cleaning and section extraction stubs."""

from __future__ import annotations

from typing import List, Tuple, Dict, Optional
from bs4 import BeautifulSoup, Tag, NavigableString

from edgar_fetch import get_latest_10k_html

import re

RE_ITEM_START = re.compile(r"^\s*item\s+([0-9]{1,2}[A-Z]?)\s*[.\-–—:]?\s*(.*)$", re.I)
RE_PART_START = re.compile(r"^\s*part\s+([ivx]+)\s*[.\-–—:]?\s*(.*)$", re.I)

CANDIDATE_TAGS = ("h1", "h2", "h3", "h4", "h5", "h6", "p", "div", "center", "span")


def tag_position(tag: Tag) -> int:
    """Return a stable document-order position for a tag.

    We approximate DOM order by counting the number of previous elements
    (including strings). This is robust across varying nesting.
    """
    count = 0
    for _ in tag.previous_elements:
        count += 1
    return count

def normalize_text(s: str) -> str:
    """Collapse whitespace, normalize NBSPs, keep punctuation."""
    s = s.replace("\xa0", " ")
    return " ".join(s.split())

def looks_like_toc(tag: Tag) -> bool:
    """TOC often lives in tables with many links/dot leaders. Reject those."""
    # Inside a table?
    if tag.find_parent("table"):
        return True
    # Link-heavy line? (classic TOC style)
    if tag.find("a"):
        return True
    text = normalize_text(tag.get_text(" ", strip=True))
    if re.search(r"\.{3,}\s*\d+$", text):  # dot leaders ... 12
        return True
    return False

def score_heading(tag: Tag) -> int:
    """
    Higher = more likely a real body heading (vs TOC).
    Heuristic: heading tag + short + not table + followed by dense text.
    """
    if looks_like_toc(tag):
        return -10
    score = 0
    if tag.name in ("h1", "h2", "h3", "h4", "h5", "h6", "center", "span"):
        score += 3
    if tag.find(["b", "strong"]):
        score += 1
    # Anchor id/name nearby is a good sign
    if tag.get("id") or tag.get("name"):
        score += 1

    # Dense text within next few siblings?
    dense_chars = 0
    seen_blocks = 0
    for sib in tag.next_siblings:
        if isinstance(sib, NavigableString):
            dense_chars += len(str(sib))
        elif isinstance(sib, Tag):
            # Skip trivial wrappers
            txt = sib.get_text(" ", strip=True)
            dense_chars += len(txt)
            seen_blocks += 1
        if dense_chars > 500 or seen_blocks >= 5:
            break
    if dense_chars > 400:
        score += 3
    elif dense_chars > 200:
        score += 2
    return score

def match_item_heading(text: str) -> Optional[Tuple[str, str]]:
    """
    Return (code, title) if 'Item X[.:-] Title...' at the start of the line, else None.
    code: '1','1A','7','7A' etc. title may be '' if absent.
    """
    m = RE_ITEM_START.match(text)
    if not m:
        return None
    code = m.group(1).upper()
    title = m.group(2).strip()
    return code, title


def match_part_heading(text: str) -> Optional[Tuple[str, str]]:
    """Return (roman, title) for 'PART I ...' style headings, else None."""
    m = RE_PART_START.match(text)
    if not m:
        return None
    roman = m.group(1).upper()
    title = m.group(2).strip()
    return roman, title

def choose_body_heading_per_code(items: List[Tag]) -> Dict[str, Tag]:
    """
    From possibly duplicated ITEM headings (TOC + body), keep the best-scoring tag per code.
    Returns: { "1": Tag, "1A": Tag, ... }
    """
    best: Dict[str, Tuple[int, Tag]] = {}
    for tag in items:
        text = normalize_text(tag.get_text(" ", strip=True))
        mi = match_item_heading(text)
        if not mi:
            continue
        code, _title = mi
        s = score_heading(tag)
        if (code not in best) or (s > best[code][0]):
            best[code] = (s, tag)
    return {code: tag for code, (s, tag) in best.items()}


def choose_body_part_boundaries(parts: List[Tag]) -> Dict[str, Tag]:
    """
    Keep best PART tag per roman code (I, II, III, IV).
    """
    best: Dict[str, Tuple[int, Tag]] = {}
    for tag in parts:
        text = normalize_text(tag.get_text(" ", strip=True))
        mp = match_part_heading(text)
        if not mp:
            continue
        roman, _title = mp
        s = score_heading(tag)
        if (roman not in best) or (s > best[roman][0]):
            best[roman] = (s, tag)
    return {roman: tag for roman, (s, tag) in best.items()}

def order_boundaries(part_map: Dict[str, Tag], item_map: Dict[str, Tag]) -> List[dict]:
    """
    Combine PART and ITEM body headings into a single ordered boundary list.
    """
    boundaries = []
    for roman, tag in part_map.items():
        text = normalize_text(tag.get_text(" ", strip=True))
        _m = match_part_heading(text)
        title = _m[1] if _m else ""
        boundaries.append({
            "kind": "PART",
            "code": roman,
            "title": title,
            "tag": tag,
            "pos": tag_position(tag)
        })
    for code, tag in item_map.items():
        text = normalize_text(tag.get_text(" ", strip=True))
        _m = match_item_heading(text)
        title = _m[1] if _m else ""
        boundaries.append({
            "kind": "ITEM",
            "code": code,
            "title": title,
            "tag": tag,
            "pos": tag_position(tag)
        })
    boundaries.sort(key=lambda b: b["pos"])
    return boundaries

def get_section_headings(soup: BeautifulSoup):
    """Return lists of raw candidate PART and ITEM tags (TOC + body)."""
    parts, items = [], []
    for tag in soup.find_all(CANDIDATE_TAGS):
        text = normalize_text(tag.get_text(" ", strip=True))
        if match_item_heading(text):
            items.append(tag)
        if match_part_heading(text):
            parts.append(tag)
    return parts, items

def extract_sections(raw_html: str) -> List[Tuple[str, str]]:
    """Return list of (section_name, section_text).

    Detect sections such as "Item 1A", "Item 7", etc. This is a stub and
    should be implemented with a robust parser and heuristics.
    """
    soup = BeautifulSoup(raw_html, 'html.parser')

    for tag in soup.find_all(["script", "style", "nav", "footer"]):
        tag.decompose()

    parts, items = get_section_headings(soup)
    
    part_map = choose_body_part_boundaries(parts)
    item_map = choose_body_heading_per_code(items)

    boundaries = order_boundaries(part_map, item_map)

    def extract_text_between(start_tag: Tag, end_tag: Optional[Tag]) -> str:
        """Extract normalized text between two tags in document order.

        Traverses forward from start_tag (exclusive) until end_tag (exclusive),
        collecting visible text and inserting paragraph breaks on block-ish
        elements. Produces compact paragraphs separated by blank lines.
        """
        block_break_tags = {
            "p",
            "div",
            "li",
            "br",
            "tr",
            "td",
            "th",
            "section",
            "article",
            "ul",
            "ol",
            "h1",
            "h2",
            "h3",
            "h4",
            "h5",
            "h6",
        }

        paragraphs: List[str] = []
        current_tokens: List[str] = []

        for node in start_tag.next_elements:
            if end_tag is not None and node is end_tag:
                break
            if isinstance(node, NavigableString):
                text = normalize_text(str(node))
                if text:
                    current_tokens.append(text)
            elif isinstance(node, Tag):
                # Skip scripts/styles and nav/footer which were decomposed, but be defensive.
                if node.name in {"script", "style", "nav", "footer"}:
                    continue
                if node.name in block_break_tags:
                    if current_tokens:
                        paragraphs.append(" ".join(current_tokens).strip())
                        current_tokens = []

        if current_tokens:
            paragraphs.append(" ".join(current_tokens).strip())

        # Remove accidental duplicates/empties and join with blank lines
        cleaned: List[str] = []
        for para in paragraphs:
            p = para.strip()
            if not p:
                continue
            if not cleaned or cleaned[-1] != p:
                cleaned.append(p)
        return "\n\n".join(cleaned)

    sections: List[Tuple[str, str]] = []

    # Slice content between ordered boundaries; keep only ITEM sections for output
    for idx, boundary in enumerate(boundaries):
        start_tag = boundary["tag"]
        end_tag = boundaries[idx + 1]["tag"] if idx + 1 < len(boundaries) else None

        if boundary["kind"] != "ITEM":
            continue

        code = boundary["code"]
        title = boundary.get("title", "").strip()
        section_name = f"Item {code}" if not title else f"Item {code} - {title}"

        text = extract_text_between(start_tag, end_tag)
        if text:
            sections.append((section_name, text))

    return sections


def clean_text(html: str) -> str:
    """Basic HTML→text cleaning.

    TODO: Use BeautifulSoup/bleach/html5lib to extract readable text and
    remove navigation/boilerplate.
    """
    soup = BeautifulSoup(html, 'html.parser')
    text = soup.get_text()
    print(text)
    return ""

if __name__ == "__main__":
    apple_html, apple_url = get_latest_10k_html("AAPL")
    sections = extract_sections(apple_html)
    print(sections[0])