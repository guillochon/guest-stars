"""The register on the page and the downloadable CSV must hold the same records."""

import csv
import json
import re

from egs.timeline import CSV_FIELDS, TYPE_LABEL, build, unpack


def test_csv_matches_register():
    page_path = build()
    page = page_path.read_text(encoding="utf-8")
    events = unpack(json.loads(re.search(r'<script type="application/json" id="data">(.*?)</script>', page, re.S).group(1)))
    records = [e for e in events if not e.get("computed")]
    with (page_path.parent / "guest-stars.csv").open(encoding="utf-8", newline="") as f:
        reader = csv.DictReader(f)
        assert reader.fieldnames == CSV_FIELDS
        rows = list(reader)
    assert len(rows) == len(records)
    for e, r in zip(records, rows):
        # These are the fields the register shows: year, type, event and name, cultures, and the linked sources.
        assert r["year"] == str(e["year"]) and r["year_label"] == e["year_label"]
        assert r["type"] == e["type"] and r["type_label"] == e["type_label"] == TYPE_LABEL[e["type"]]
        assert (r["event"], r["common_name"], r["date"]) == (e["title"], e["name"], e["when"])
        assert r["recorded_in"].split("; ") == e["cultures"]
        assert r["sources"] == "; ".join(c["text"] for c in e["cites"])
        assert r["source_urls"].split(" ; ") == [c["url"] for c in e["cites"]]
        # Every source is linked: add a pattern to CITATIONS in src/egs/timeline.py for a new one.
        assert all(c["url"].startswith("http") for c in e["cites"]), (e["year"], e["title"], e["source"])
        assert (r["trust"], r["description"]) == (e["grade"], e["detail"])
    # The page takes its type names, lanes and regions from the same Python definitions.
    assert "const TYPES = " + json.dumps(TYPE_LABEL) + ";" in page
    assert "__" + "LANES__" not in page and "__" + "REGIONS__" not in page


def test_tcrb_projection():
    """T CrB's projected eruptions fill the 1217-1787 gap and reach back only while the uncertainty stays small."""
    from egs.timeline import TCRB_MAX, tcrb_projection
    p = tcrb_projection()
    assert len(p) == 10 and all(0 < s <= TCRB_MAX for _, s in p)
    gaps = [b - a for (a, _), (b, _) in zip(p, p[1:])]
    assert all(80 < g < 82 for g in gaps if g < 100)  # one cycle apart, except across 1217
    assert round(p[0][0]) == 894 and round(p[-1][0]) == 1706


def test_requests_are_still_wanted():
    """The page asks only for works still on the wanted list: when one is read, drop it from both."""
    from egs import DATA, ROOT
    from egs.timeline import requests_html
    wanted = " ".join((ROOT / "research" / "sources_wanted.md").read_text(encoding="utf-8").split())
    with (DATA / "requests.csv").open(encoding="utf-8", newline="") as f:
        rows = list(csv.DictReader(f))
    for r in rows:
        assert None not in r and None not in r.values(), r
        assert r["kind"] in ("article", "book") and r["title"] and r["need"], r
        assert r["key"].replace("**", "") in wanted.replace("**", ""), f"{r['key']} is not in sources_wanted.md"
        assert not r["url"] or r["url"].startswith("https://"), r
    assert requests_html().count("<li>") == len(rows)
