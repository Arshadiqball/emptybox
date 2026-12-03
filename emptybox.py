"""A layout citation is kept only when a box matches the query."""
from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
for _name in ['layoutrag']:
    sys.path.insert(0, str(ROOT / "projects" / _name))

import layoutrag

def _keep(directory, text: str) -> dict:
    folder = Path(directory)
    folder.mkdir(parents=True, exist_ok=True)
    path = folder / "kept.txt"
    body = text if text.endswith("\n") else text + "\n"
    path.write_text(body, encoding="utf-8")
    return {"status": "kept", "saved": True, "path": str(path)}


def _refuse(reason: str) -> dict:
    return {"status": "refused", "saved": False, "reason": reason}

def ship(directory, query):
    store = []
    layoutrag.add_region(store, "lease", 1, (0, 0, 10, 10), "caption", "renews in March")
    hits = layoutrag.cite(store, "lease", query)
    if not hits:
        return _refuse("no box")
    return _keep(directory, hits[0]["text"])
