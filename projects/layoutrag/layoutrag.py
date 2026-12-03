"""layoutrag — cite a caption, footnote, or figure box."""
from __future__ import annotations

KINDS = {"caption", "footnote", "figure", "body"}


def add_region(store: list[dict], doc: str, page: int, box: tuple[float, float, float, float], kind: str, text: str) -> dict:
    if not doc.strip() or not text.strip():
        raise ValueError("doc and text required")
    if page < 1:
        raise ValueError("page must be >= 1")
    if kind not in KINDS:
        raise ValueError("unknown region kind")
    x0, y0, x1, y1 = box
    if x1 <= x0 or y1 <= y0:
        raise ValueError("box must have positive area")
    row = {"doc": doc, "page": page, "box": box, "kind": kind, "text": text.strip()}
    store.append(row)
    return row


def cite(store: list[dict], doc: str, query: str) -> list[dict]:
    if not query.strip():
        raise ValueError("query required")
    needle = query.lower()
    return [row for row in store if row["doc"] == doc and needle in row["text"].lower()]
