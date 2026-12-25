"""The numbers in the picture for social posts must be those of the downloadable CSV."""

import csv
import datetime
import re

from egs import ROOT
from egs.infographic import alt_text, century, findings, highlights, is_new, ordinal, sheet, stats
from egs.timeline import build


def test_numbers_match_the_csv():
    path = build()
    s = stats(path.read_text(encoding="utf-8"))
    with (path.parent / "guest-stars.csv").open(encoding="utf-8", newline="") as f:
        rows = list(csv.DictReader(f))
    assert s["records"] == len(rows) == sum(s["types"].values()) == sum(s["events_in"].values())
    assert s["cultures"] == len({c for r in rows for c in r["recorded_in"].split("; ")})
    assert s["shared"] == sum("; " in r["regions"] for r in rows)
    assert s["citations"] == sum(len(r["source_urls"].split(" ; ")) for r in rows)
    assert sum(s["regions"].values()) == sum(len(r["regions"].split("; ")) for r in rows)
    assert s["halley"][-1] == 1835 and {1054, 1572, 1604} <= set(s["supernovae"])
    page = sheet(s, datetime.date(2026, 1, 2))
    assert f"{len(rows):,}" in page and "2 January 2026" in page
    # Every icon that the sheet uses is defined in it, and every color too.
    assert set(re.findall(r'href="#([\w-]+)"', page)) <= set(re.findall(r' id="([\w-]+)"', page))
    assert set(re.findall(r"var\((--[\w-]+)\)", page)) <= set(re.findall(r"(--[\w-]+):", page))
    assert len(alt_text(s)) <= 1000  # the limit on X


def test_centuries_and_ordinals():
    assert [century(y) for y in (-700, -601, -600, -100, -1, 1, 100, 101, 1900)] == [-7, -7, -6, -1, -1, 1, 1, 2, 19]
    assert [ordinal(n) for n in (1, 2, 3, 4, 11, 12, 13, 21)] == ["1st", "2nd", "3rd", "4th", "11th", "12th", "13th", "21st"]


def test_highlights_keep_the_grade_of_their_finding():
    """The picture names only findings that stand, and keeps the doubt of those that are only likely."""
    status = findings()
    text = (ROOT / "FINDINGS.md").read_text(encoding="utf-8")
    assert len(status) == len(re.findall(r"^### \d+\. ", text, re.M))
    for h in highlights():
        s = status[int(h["finding"])]
        assert re.search(r"\b(strong|firm|likely)\b", s, re.I) and not re.match(r"\*+(Known|Open|Null|Possible|Suggestive)", s), h
        if re.match(r"\*+Likely", s):
            assert re.search(r"\b(probably|may|perhaps)\b", h["text"]), h
    assert is_new("*Strong. Not found in SciX.*") and is_new("*Likely. Not searched.*")
    assert not any(map(is_new, ("*Known: Harrington (2026).*", "*Open.*", "*Strong. Known in the main (A 2019).*", "*Suggestive.*")))
