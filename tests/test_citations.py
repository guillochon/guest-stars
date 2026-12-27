"""data/citations.csv: each check names a citation that an entry really has, and an edit to the entry lowers it."""
import csv
import re

from egs import DATA
from egs.citations import LEVELS, check, fingerprint, load

# A paper is cited by page. The text of an excerpt may count in its own way: a book, a column, a folio, a year of a reign.
PAGE = re.compile(r"(PDF )?pp?\. ?(\d|[ivxlc]+\b).*")
PLACE = re.compile(r"(?!.*://).*\d.*|biography of .+")


def test_checks_match_the_catalog():
    with (DATA / "timeline.csv").open(encoding="utf-8", newline="") as f:
        rows = list(csv.DictReader(f))
    cited = {(int(r["year"]), r["when"], r["title"], part.strip()) for r in rows for part in r["source"].split(";")}
    table = load()
    assert table
    for k, c in table.items():
        assert k in cited, f"no entry has this citation: {k}"
        assert c["level"] in LEVELS and c["key"], c
        w = c["where"]
        assert not w or PAGE.fullmatch(w) or c["key"].startswith("excerpt: ") and PLACE.fullmatch(w), c


def test_an_edit_lowers_the_check():
    row = {"year": "837", "when": "Mar 22", "title": "Halley's comet", "detail": "A broom star."}
    edited = row | {"detail": "A bushy star."}
    for level, after in (("matched", ""), ("used", "used"), ("checked", "used")):
        table = {(837, "Mar 22", "Halley's comet", "X"): {"where": "p. 1", "level": level, "print": fingerprint(row)}}
        assert check(row, "X", table) == {"where": "p. 1", "level": level}
        assert check(edited, "X", table) == {"where": "p. 1", "level": after}
    assert check(row, "Y", table) == {}
    assert check(row, "Hasegawa 1980 no. 9", table)["level"] == "trusted" and check(row, "Pingré 1783, p. 9", table) == {}
