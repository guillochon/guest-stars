"""Excerpts of the historical records themselves, shown below the maps of an event.

Each file ``data/excerpts/*.json`` is a list of excerpts, and ``out/timeline/excerpts/<image>.webp`` holds
the images. ``build`` checks the excerpts, writes their words to ``out/timeline/excerpts/<century>.json``,
which the page loads when an event is opened, and gives each event the name of its file.
See ``data/excerpts/README.md`` for the fields and for what may be shown.
"""
from __future__ import annotations

import csv
import json
import sys
from pathlib import Path

from . import DATA, OUT
from .places import CERTAINTY, observers, packed, places, usual_place

NEED = {"year", "when", "title", "rank", "who", "work", "short", "how", "print", "url", "lang", "text"}
MAY = {"at", "gap", "image", "w", "h", "box", "en", "by", "by_url", "map", "note", "held", "whole", "cite"}
# The marker on the world map that an excerpt without `at` belongs to, by the name of its file.
HOME = {"comets-china": "China", "comets-korea": "Korea", "comets-japan": "Japan"}
BOTH = ("text", "en")  # fields in which ==two pairs of equals signs== mark the key words


def rows() -> list[dict]:
    """Every excerpt, best witness first within an event, with the name of its file for messages."""
    out = []
    for f in sorted((DATA / "excerpts").glob("*.json")):
        out += [r | {"file": f.name} for r in json.loads(f.read_text(encoding="utf-8"))]
    return sorted(out, key=lambda r: (r["year"], r["when"], r["title"], r["rank"], r.get("gap", 100), r["short"]))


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


def marker(e: dict, r: dict, table: dict) -> list | str:
    """Latitude and longitude of the marker of an excerpt on the world map, or what is wrong with its `at`.

    `at` names a place of the event's rows in data/observers.csv or one of its cultures. If it is an object,
    it describes an observer of its own, who gets a marker unless there is one for that place.
    """
    if e.get("computed"):
        return [] if "at" not in r else "has an 'at', but its event has no world map"
    own = e.get("obs", [])
    at = r.get("at") or next((c for f, c in HOME.items() if r.get("file", "").startswith(f)), "")
    if isinstance(at, dict):
        if {"place", "lat", "lon", "certainty", "date", "culture"} != set(at) or at["certainty"] not in CERTAINTY:
            return "needs place, lat, lon, certainty, date and culture in 'at'"
        if at["culture"] and at["culture"] not in e["cultures"]:
            return f"names a culture in 'at' that the event does not have: {at['culture']}"
        if not (-60 <= at["lat"] <= 84 and -180 <= at["lon"] <= 180):
            return "has a place in 'at' that is off the map"
        if not any(o[0] == at["place"] for o in own):
            e["obs"] = own = own + packed([at | {"observer": r["who"], "cultures": [at["culture"]] if at["culture"] else []}])
        at = at["place"]
    if not at:
        if own or len(e["cultures"]) > 1:
            return "needs 'at', because the event has several markers"
        at = e["cultures"][0]
    if o := next((o for o in own if o[0] == at), None) or next((o for o in own if at in o[6]), None):
        return o[1:3]
    if at in e["cultures"] and at in table:
        return usual_place(table, at, e["year"])[2:4]
    return f"has an 'at' that is neither a place nor a culture of the event: {at}"


def remnants() -> dict[tuple, dict]:
    """The supernovae that data/remnants.json dates, by the key of an excerpt. Nobody recorded them: their
    excerpts are what observers wrote about that part of the sky, so they need no marker on a map."""
    data = json.loads((DATA / "remnants.json").read_text(encoding="utf-8"))
    return {(r["year"], "", f"Supernova that left {r['name']}"): {"year": r["year"], "cultures": [], "computed": True} for r in data}


def century(year: int) -> str:
    return f"bce{(-year - 1) // 100 + 1}" if year < 0 else f"ce{(year - 1) // 100 + 1}"


def build(events: list[dict], dest: Path) -> int:
    """Write the files of words and mark each event that has excerpts with the name of its file."""
    images = dest / "excerpts"
    images.mkdir(parents=True, exist_ok=True)
    known = {(e["year"], e["when"], e["title"]): e for e in events if not e.get("computed") or e["type"] == "supernova"}
    table = places()
    files, bad, used = {}, [], set()
    all_rows = rows()
    for r in all_rows:
        key = (r["year"], r["when"], r["title"])
        why = check(r, images) if key in known else "matches no event"
        if why:
            bad.append(f"{r.get('file')}: {key} {r.get('short')}: {why}")
            continue
        used.add(r.get("image"))
        if isinstance(spot := marker(known[key], r, table), str):
            bad.append(f"{r['file']}: {key} {r['short']}: {spot}")
            continue
        name = known[key]["x"] = century(r["year"])
        files.setdefault(name, {}).setdefault("|".join(map(str, key)), []).append(
            {k: v for k, v in r.items() if k not in ("file", "year", "when", "title", "rank", "gap", "at", "cite")} | {"at": spot})
    if bad:  # left out of the page; tests/test_site.py refuses them
        print(f"{len(bad)} excerpts to mend, such as", bad[0])
    stray = sorted(p.name for p in images.glob("*.webp") if p.stem not in used)
    if stray:  # tests/test_site.py refuses them
        print(f"{len(stray)} images that no excerpt uses:", *stray[:5])
    for old in images.glob("*.json"):
        if old.stem not in files:
            old.unlink()
    for name, words in files.items():
        (images / f"{name}.json").write_text(json.dumps(words, ensure_ascii=False, separators=(",", ":")), encoding="utf-8", newline="\n")
    return len(all_rows) - len(bad)


def main(names: list[str]) -> int:
    """Check some data files alone, without building the page: python -m egs.excerpts comets-japan.json"""
    with (DATA / "timeline.csv").open(encoding="utf-8", newline="") as f:
        known = {(int(r["year"]), r["when"], r["title"]): {"year": int(r["year"]), "cultures": r["cultures"].split("|")} for r in csv.DictReader(f)}
    known |= remnants()
    for key, rs in observers().items():
        known[key]["obs"] = packed(rs)
    table = places()
    images, bad, seen, used = OUT / "timeline" / "excerpts", [], set(), {}
    mine = [r for r in rows() if r["file"] in names]
    for r in mine:
        key = (r["year"], r["when"], r["title"])
        why = check(r, images) if key in known else "matches no event of data/timeline.csv"
        if not why and isinstance(spot := marker(known[key], r, table), str):
            why = spot
        if not why and (key, r["file"], r["rank"]) in seen:
            why = "has the same rank as another excerpt of its event in this file"
        if not why and r.get("image") in used:
            why = "uses the image of another excerpt"
        seen.add((key, r["file"], r["rank"]))
        if r.get("image"):
            used[r["image"]] = key
        if why:
            bad.append(f"{r['file']}: {key} {r['short']}: {why}")
    print("\n".join(bad))
    print(f"{len(mine)} excerpts for {len({k for k, *_ in seen})} events, {len(used)} with images, {len(bad)} to mend")
    return bool(bad)


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    sys.exit(main([Path(n).name for n in sys.argv[1:]]))
