"""Neo-Assyrian scholars' reports and letters (State Archives of Assyria 8, 10).

The texts come from Oracc as lemmatised JSON (CC0). There is no running
translation in the JSON, so a passage is found by its Akkadian lemmas and
printed as a gloss line: citation form and guide word of each word.
"""

from __future__ import annotations

import csv
import json
import re
import subprocess
import sys
import zipfile
from pathlib import Path

from . import CORPUS, OUT

BASE = "https://oracc.museum.upenn.edu"
# name -> (zip stem, path inside the zip, url path, output stem)
SETS = {
    "assyrian": [("saao-saa08", "saao/saa08"), ("saao-saa10", "saao/saa10")],
    "diaries": [("adsd-adart1", "adsd/adart1"), ("adsd-adart2", "adsd/adart2"),
                ("adsd-adart3", "adsd/adart3"), ("adsd-adart5", "adsd/adart5"),
                ("adsd-adart6", "adsd/adart6")],
}
DIR = CORPUS / "oracc"

# citation form -> class. A star word alone is not a hit; see PAIRS.
TERMS = {
    "ṣallummû": "comet",
    "ṣallumû": "comet",
    "ṣirhu": "flash",
    "nablu": "flash",
    "mišḫu": "flash",
    "kakkabu-rabû": "meteor",
    "mišhu": "flash",
    "ṣerhu": "flash",
    "dipāru": "torch",
    "gizillû": "torch",
    "zīqtu": "torch",
    "akukūtu": "glow",
    "anqullu": "glow",
    "kurkurru": "other",
    "kakkabu-ṣalmu": "other",
}
# a star word with one of these in the same line
STAR = {"kakkabu", "kakkab-šamê"}
PAIRS = {
    "ṣarāru": "flash",
    "mašāhu": "flash",
    "maqātu": "fall",
    "ahû": "strange",
}
# An omen quotation opens with the sign DIŠ ("if"), which Oracc leaves
# unlemmatised and writes as the form "1".
# Sign spellings, tried on every word whether lemmatised or not, so that a
# broken or unlemmatised word is still found.
FORMS = [
    (re.compile(r"ṣal-l[au]m|ṣal-lu"), "comet"),
    (re.compile(r"MUL₂?\.GAL|\{mul₂?\}GAL"), "meteor?"),
    (re.compile(r"^SUR(-|$)|iṣ-ru-ur|i-ṣar-ru-ur|iṣ-ṣa-ru-ur"), "flash"),
    (re.compile(r"mi-ši?-?i[hḫ]|me-ši-i[hḫ]|im-šu-u[hḫ]"), "flash"),
    (re.compile(r"IZI\.GAR|di-pa-r|GI\.IZI\.LA₂"), "torch"),
]
SEEN = {"amāru", "naṭālu", "naṣāru"}  # see, look, watch


def fetch() -> None:
    """Download the JSON archives. The Windows curl is used because the
    server's certificate chain needs the system store."""
    DIR.mkdir(parents=True, exist_ok=True)
    curl = "C:/Windows/System32/curl.exe" if sys.platform == "win32" else "curl"
    for stem, _ in [x for v in SETS.values() for x in v]:
        dest = DIR / f"{stem}.zip"
        if dest.exists():
            continue
        subprocess.run(
            [curl, "-sSL", "-m", "600", f"{BASE}/json/{stem}.zip", "-o", str(dest)],
            check=True,
        )
        print(f"fetched {dest.name}")


def _lines(node, cur, out):
    """Flatten the cdl tree into lines of (cf, gw, form)."""
    if isinstance(node, list):
        for c in node:
            cur = _lines(c, cur, out)
        return cur
    if not isinstance(node, dict):
        return cur
    if node.get("node") == "d" and node.get("type") == "line-start":
        cur = {"label": node.get("label", ""), "words": []}
        out.append(cur)
    elif node.get("node") == "l" and "f" in node:
        if cur is None:
            cur = {"label": "", "words": []}
            out.append(cur)
        f = node["f"]
        cur["words"].append((f.get("cf") or "", f.get("gw") or "", f.get("form") or "",
                             node.get("frag") or ""))
    for c in node.get("cdl", []):
        cur = _lines(c, cur, out)
    return cur


def _gloss(line) -> str:
    parts = []
    for cf, gw, form, _frag in line["words"]:
        parts.append(f"{cf}[{gw}]" if cf else form)
    return " ".join(parts)


def texts(name="assyrian"):
    """Yield (project path, P-number, catalogue entry, lines) for every text."""
    for stem, v in SETS[name]:
        z = zipfile.ZipFile(DIR / f"{stem}.zip")
        cat = json.load(z.open(f"{v}/catalogue.json"))["members"]
        for name in sorted(z.namelist()):
            if "/corpusjson/" not in name or not name.endswith(".json"):
                continue
            pid = Path(name).stem
            try:
                doc = json.load(z.open(name))
            except ValueError:
                continue  # two files in saa10 are not valid JSON
            out: list = []
            _lines(doc.get("cdl", []), None, out)
            yield v, pid, cat.get(pid, {}), out


_ADYEAR = re.compile(r"AD (-\d+)")


def extract(name="assyrian") -> Path:
    rows = []
    n_texts = 0
    seen_texts = set()
    for v, pid, meta, lines in texts(name):
        if pid in seen_texts:
            continue
        seen_texts.add(pid)
        n_texts += 1
        for i, line in enumerate(lines):
            cfs = [w[0] for w in line["words"]]
            hits = [(c, TERMS[c]) for c in cfs if c in TERMS]
            if STAR & set(cfs):
                hits += [(f"kakkabu+{c}", PAIRS[c]) for c in cfs if c in PAIRS]
            got = {c for _, c in hits}
            for w in line["words"]:
                for rx, cls in FORMS:
                    if cls.rstrip("?") in got or (w[0] and w[0] in TERMS):
                        continue
                    if rx.search(w[2]) and (not w[0] or "[" in w[3] or "⸢" in w[3]):
                        hits.append((f"sign:{w[3] or w[2]}", cls))
            if not hits:
                continue
            ctx = lines[max(0, i - 3): i + 4]
            near = {w[0] for ln in ctx for w in ln["words"]}
            # the omen runs on from the last line that opens with DIŠ
            omen = 0
            for ln in reversed(lines[max(0, i - 2): i + 1]):
                if ln["words"] and ln["words"][0][2] in ("1", "DIŠ") and not ln["words"][0][0]:
                    omen = 1
                    break
            for term, cls in hits:
                rows.append({
                    "volume": v,
                    "text": pid,
                    "designation": meta.get("designation", ""),
                    "author": meta.get("ancient_author", ""),
                    "date": meta.get("date", ""),
                    "astron_date": meta.get("astron_date", "") or
                                   (_ADYEAR.search(meta.get("designation", "")) or [""])[0],
                    "museum_no": meta.get("museum_no", ""),
                    "line": line["label"],
                    "term": term,
                    "cls": cls,
                    "omen": omen,
                    "seen_near": int(bool(SEEN & near)),
                    "gloss": " / ".join(_gloss(ln) for ln in ctx),
                    "url": f"{BASE}/{v}/{pid}",
                })
    OUT.mkdir(exist_ok=True)
    dest = OUT / f"{name}.csv"
    with dest.open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]))
        w.writeheader()
        w.writerows(rows)
    by = {}
    for r in rows:
        by[r["cls"]] = by.get(r["cls"], 0) + 1
    print(f"{n_texts} texts, {len(rows)} passages -> {dest}")
    print("  " + ", ".join(f"{k} {n}" for k, n in sorted(by.items())))
    return dest


_TAG = re.compile(r"<[^>]+>")
_KEY = re.compile(r"comet|meteor|flash|flar|torch|star which|glow|fireball", re.I)


def translation(volume: str, pid: str) -> str:
    """English translation of one text, scraped from its Oracc page."""
    cache = DIR / "html" / f"{pid}.html"
    if not cache.exists():
        cache.parent.mkdir(parents=True, exist_ok=True)
        curl = "C:/Windows/System32/curl.exe" if sys.platform == "win32" else "curl"
        subprocess.run(
            [curl, "-sSL", "-m", "120", f"{BASE}/{volume}/{pid}/html", "-o", str(cache)],
            check=True,
        )
    html = cache.read_text(encoding="utf-8", errors="replace")
    cells = re.findall(r'<td[^>]*class="[^"]*\bt1\b[^"]*"[^>]*>(.*?)</td>', html, re.S)
    text = " ".join(_TAG.sub("", c) for c in cells)
    return re.sub(r"\s+", " ", text).strip()


def report(name="assyrian") -> Path:
    """Write out/<name>.md: one entry per tablet, with its translation."""
    rows = list(csv.DictReader((OUT / f"{name}.csv").open(encoding="utf-8")))
    by: dict = {}
    for r in rows:
        by.setdefault((r["volume"], r["text"]), []).append(r)
    out = [f"# {name}: transient vocabulary", "",
           "One entry per tablet. `omen` 1 means the line is an omen quotation;",
           "0 means it may be a statement of what was seen.", ""]
    order = sorted(by.items(), key=lambda kv: (min(int(r["omen"]) for r in kv[1]), kv[1][0]["designation"]))
    for (v, pid), rs in order:
        r0 = rs[0]
        out.append(f"## {r0['designation']} ({r0['author']})")
        out.append("")
        out.append(f"date: {r0['date'] or '-'} {r0['astron_date']}  |  {r0['url']}")
        out.append("")
        for r in rs:
            out.append(f"- {r['line']}: {r['term']} ({r['cls']}), omen {r['omen']}")
        out.append("")
        tr = translation(v, pid)
        if len(tr) > 6000:  # a long diary: keep the sentences around a key word
            segs = [x for x in re.split(r"(?<=[.;]) ", tr) if _KEY.search(x)]
            tr = " [...] ".join(segs)[:6000]
        out.append("> " + tr)
        out.append("")
    dest = OUT / f"{name}.md"
    dest.write_text("\n".join(out), encoding="utf-8", newline="\n")
    print(f"{len(by)} tablets -> {dest}")
    return dest
