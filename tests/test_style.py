"""The mechanical part of writing-style.md, for the text of the events."""
from __future__ import annotations

import csv
import json
import re

from egs import DATA, lightcurves
from egs.excerpts import rows

LISTS = r"(?:catalogs?|lists?|annals?|chronicles?|Chronicles?|Annals|Pingré|Fritz|Link|Goryeosa|sillok|Songshi|Mingshi|records?|diary|gazettes?)"
RULES = {
    "rule 2: a source reports, it does not 'have'": rf"\b{LISTS}(?: \([^)]*\))?(?: also)? (?:has|have) (?:an?|the|it|some|stars|signs|two|three)\b(?! (?:date|row|name|tail)\b)",
    "rule 3: write a whole sentence": r"(?:^|\. )(?:First seen|Brightest (?:near|in|on)|Seen in|Also recorded|Known (?:only )?from)\b",
    "American spelling": r"\b(?:colour|grey|centred?|catalogue|favour|neighbour|metre)(?:s|d|ed|ing)?\b",
    "a word to avoid": r"\b(?:honestly|delve|tapestry|crucially|notably|seamlessly|groundbreaking)\b",
    "no em-dashes": "\u2014",
    "a doubled word": r"\b(?!that\b|had\b|Cao\b|Bora\b|dhu\b)(?<!-)([A-Za-z]+) \1\b",
    "a doubled verb": r"\bwas seen (?:was|it was)\b|\bIt was it\b",
    "spacing": r"  | [,;.](?!\d)|\s$",
}


def test_descriptions_follow_the_writing_rules():
    with (DATA / "timeline.csv").open(encoding="utf-8", newline="") as f:
        texts = [(f"{r['year']} {r['title']}", r["detail"]) for r in csv.DictReader(f)]
    texts += [(f"summary of {r['year']} {r['title']}", r.get("summary", ""))
              for r in json.loads((DATA / "paragraphs.json").read_text(encoding="utf-8"))]
    # In an excerpt, our own words: not the record, and not a translation that somebody published.
    texts += [(f"{k} of the excerpt {r['short']} ({r['year']})", r[k].replace("==", "")) for r in rows()
              for k in ("how", "print", "note", "held", "en") if r.get(k) and not (k == "en" and r.get("by"))]
    texts += [(f"note of the light curve of {r['year']} {r['title']}", r["note"]) for r in lightcurves.rows()]
    found = [f"{where}: {rule}: ...{text[max(0, m.start() - 30):m.end() + 30]}..."
             for where, text in texts for rule, pattern in RULES.items() for m in re.finditer(pattern, text)]
    assert not found, "see writing-style.md\n" + "\n".join(found)
