"""Excerpts of the historical records themselves, shown below the maps of an event.

Each file ``data/excerpts/*.json`` is a list of excerpts, and ``out/timeline/excerpts/<image>.webp`` holds
the images. ``build`` checks the excerpts, writes their words to ``out/timeline/excerpts/<century>.json``,
which the page loads when an event is opened, and gives each event the name of its file.
See ``data/excerpts/README.md`` for the fields and for what may be shown.
"""
from __future__ import annotations

import json
from pathlib import Path

from . import DATA

NEED = {"year", "when", "title", "rank", "who", "work", "short", "how", "print", "url", "lang", "text"}
MAY = {"image", "w", "h", "box", "en", "by", "by_url", "map", "note", "held", "whole"}
BOTH = ("text", "en")  # fields in which ==two pairs of equals signs== mark the key words


def rows() -> list[dict]:
    """Every excerpt, best witness first within an event, with the name of its file for messages."""
    out = []
    for f in sorted((DATA / "excerpts").glob("*.json")):
        out += [r | {"file": f.name} for r in json.loads(f.read_text(encoding="utf-8"))]
    return sorted(out, key=lambda r: (r["year"], r["when"], r["title"], r["rank"], r["short"]))


def check(r: dict, images: Path) -> str:
    """What is wrong with an excerpt, or nothing."""
    keys = set(r) - {"file"}
    if missing := NEED - keys:
        return f"lacks {sorted(missing)}"
    if extra := keys - NEED - MAY:
        return f"has unknown fields {sorted(extra)}"
    if not r["url"].startswith("https://") and not r["url"].endswith((".jpg", ".webp")):
        return "needs a link to the whole page"
    if any(r.get(k, "").count("==") % 2 for k in BOTH):
        return "has an open == mark"
    if r.get("image"):
        if not (images / f"{r['image']}.webp").exists():
            return f"names an image that is not there: {r['image']}.webp"
        if not (r.get("w") and r.get("h") and "box" in r) or "held" in r:
            return "needs w, h and box, and no held, for its image"
        if any(not (0 <= x < 1 and 0 <= y < 1 and 0 < w <= 1.001 - x and 0 < h <= 1.001 - y) for x, y, w, h in r["box"]):
            return "has a box outside its image"
    elif not r.get("held"):
        return "has no image and does not say in 'held' why"
    if not r.get("en") and r["lang"] != "en":
        return "needs a translation"
    if r.get("by") and not r.get("by_url", "").startswith("https://"):
        return "needs a link to the published translation"
    return ""


def century(year: int) -> str:
    return f"bce{(-year - 1) // 100 + 1}" if year < 0 else f"ce{(year - 1) // 100 + 1}"


def build(events: list[dict], dest: Path) -> int:
    """Write the files of words and mark each event that has excerpts with the name of its file."""
    images = dest / "excerpts"
    images.mkdir(parents=True, exist_ok=True)
    known = {(e["year"], e["when"], e["title"]): e for e in events if not e.get("computed")}
    files, bad, used = {}, [], set()
    all_rows = rows()
    for r in all_rows:
        key = (r["year"], r["when"], r["title"])
        why = check(r, images) if key in known else "matches no event"
        if why:
            bad.append(f"{r.get('file')}: {key} {r.get('short')}: {why}")
            continue
        used.add(r.get("image"))
        name = known[key]["x"] = century(r["year"])
        files.setdefault(name, {}).setdefault("|".join(map(str, key)), []).append(
            {k: v for k, v in r.items() if k not in ("file", "year", "when", "title", "rank")})
    assert not bad, "data/excerpts:\n" + "\n".join(bad)
    stray = sorted(p.name for p in images.glob("*.webp") if p.stem not in used)
    assert not stray, f"images that no excerpt uses: {stray}"
    for old in images.glob("*.json"):
        if old.stem not in files:
            old.unlink()
    for name, words in files.items():
        (images / f"{name}.json").write_text(json.dumps(words, ensure_ascii=False, separators=(",", ":")), encoding="utf-8", newline="\n")
    return len(all_rows)
