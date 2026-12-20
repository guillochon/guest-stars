"""Julius Obsequens, Liber prodigiorum: Roman prodigies by consular year.

The Latin is from thelatinlibrary.com, whose headings give the year BC. The
English, used only for reading, is from attalus.org.
"""

from __future__ import annotations

import csv
import html
import re
import subprocess
from pathlib import Path

from . import CORPUS, OUT

DIR = CORPUS / "roman"
URLS = {
    "obsequens_la.html": "https://www.thelatinlibrary.com/obsequens.html",
    "obsequens_en.html": "https://www.attalus.org/translate/obsequens.html",
}

# stem regex -> class
TERMS = [
    (r"comet|stella crinita|crinit", "comet"),
    (r"\bfax\b|\bfaces\b|\bfacem\b|\bface\b", "torch"),
    (r"\bstell[ae]|\bsidus|\bsider", "star"),
    (r"\btrabs|\btrabe", "beam"),
    (r"glob\w+ ign|ign\w* glob|\bbolis", "fireball"),
    (r"caelum arder|caelum arsisse|caelo ard|ardere caelum|caelum visum est ardere", "skyfire"),
    (r"sol\w* noct|nocte? sol|noctu lux|lux noctu|interdiu stella|stella interdiu", "nightsun"),
    (r"clipe|clype", "shield"),
    (r"lapid\w+ pluit|lapidibus pluit|lapis .{0,20}de caelo", "stones"),
]
TERMS = [(re.compile(p, re.I), c) for p, c in TERMS]
_TAG = re.compile(r"<[^>]+>")


def fetch() -> None:
    DIR.mkdir(parents=True, exist_ok=True)
    for name, url in URLS.items():
        dest = DIR / name
        if not dest.exists():
            subprocess.run(["curl", "-sSL", "-m", "120", "-A", "Mozilla/5.0", url, "-o", str(dest)], check=True)


def _clean(s: str) -> str:
    return re.sub(r"\s+", " ", html.unescape(_TAG.sub("", s))).strip()


def sections():
    """Yield (number, year, latin, english). Year is negative for BC."""
    la = (DIR / "obsequens_la.html").read_text(encoding="latin-1")
    en = (DIR / "obsequens_en.html").read_text(encoding="utf-8", errors="replace")
    eng = {}
    for m in re.finditer(r'NAME="(\d+)">\[\d+\]</A>(.*?)(?=<A CLASS="ref" NAME="\d+">|\Z)', en, re.S):
        eng[int(m.group(1))] = _clean(m.group(2))
    for m in re.finditer(r"\[A\.U\.C\. \d+ / (\d+) B\.C\.\]</B>\s*</p>\s*<p>(.*?)</p>", la, re.S | re.I):
        body = _clean(m.group(2))
        n = re.match(r"(\d+)\.", body)
        if n:
            yield int(n.group(1)), -int(m.group(1)), body, eng.get(int(n.group(1)), "")


def extract() -> Path:
    rows = []
    n = 0
    for num, year, la, en in sections():
        n += 1
        for sent in re.split(r"(?<=[.;]) ", la):
            for rx, cls in TERMS:
                if rx.search(sent):
                    rows.append({"section": num, "year": year, "cls": cls, "latin": sent, "english": en})
    OUT.mkdir(exist_ok=True)
    dest = OUT / "roman.csv"
    with dest.open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=["section", "year", "cls", "latin", "english"])
        w.writeheader()
        w.writerows(rows)
    by = {}
    for r in rows:
        by[r["cls"]] = by.get(r["cls"], 0) + 1
    print(f"{n} years, {len(rows)} passages -> {dest}")
    print("  " + ", ".join(f"{k} {v}" for k, v in sorted(by.items())))
    return dest
