"""data/citations.csv: how the text of an entry was checked against each source that it cites, and on which page.

A row holds the event (year, when, title), the citation as its source field gives it, the text that was used (`key`: the
bibctl key of the paper, a bibcode, the link of an excerpt, or the name of a report in research/), the page, and the level:
- matched: a script found the record that the citation names, and its date agrees with ours;
- used: the text of the source was read for the entry, when it was written or later;
- checked: the finished entry was read against the text of the source.
A page of the source as printed is "p. N"; "PDF p. N" counts the pages of the file. `print` is a fingerprint of the
entry's text at the time. After an edit, "matched" no longer counts and "checked" counts as "used", until the entry is
checked again.
"""
import csv
import datetime
import hashlib

from . import DATA

PATH = DATA / "citations.csv"
FIELDS = ["year", "when", "title", "citation", "key", "where", "level", "checked", "print"]
LEVELS = ["matched", "used", "checked"]


def fingerprint(row: dict) -> str:
    """Of what a check vouches for: the date, the title and the description."""
    return hashlib.sha256("\n".join((str(row["year"]), row["when"], row["title"], row["detail"])).encode()).hexdigest()[:10]


def _key(r: dict) -> tuple:
    return int(r["year"]), r["when"], r["title"], r["citation"]


def load() -> dict[tuple, dict]:
    """The rows by (year, when, title, citation)."""
    if not PATH.exists():
        return {}
    with PATH.open(encoding="utf-8", newline="") as f:
        return {_key(r): r for r in csv.DictReader(f)}


def check(row: dict, citation: str, table: dict[tuple, dict]) -> dict:
    """The page and level of one citation of an entry: empty if we have no record of a check."""
    r = table.get((int(row["year"]), row["when"], row["title"], citation))
    if not r:
        return {}
    level = r["level"] if r["print"] == fingerprint(row) else {"checked": "used", "used": "used"}.get(r["level"], "")
    return {"where": r["where"], "level": level}


def record(found: list[tuple[dict, str, str, str, str]]) -> None:
    """Add checks: (entry, citation, key, page, level). A level is not lowered while the entry's text is the same, and a
    printed page that is known stays with its key."""
    table, today = load(), datetime.date.today().isoformat()
    for row, citation, key, where, level in found:
        new = {"year": int(row["year"]), "when": row["when"], "title": row["title"], "citation": citation, "key": key,
               "where": where, "level": level, "checked": today, "print": fingerprint(row)}
        if old := table.get(_key(new)):
            if old["where"].startswith("p") and not where.startswith("p"):
                new |= {"key": old["key"], "where": old["where"]}
            elif where.startswith("p") and not old["where"].startswith("p"):
                old |= {"key": key, "where": where}
            held = check(row, citation, table)["level"]
            if held and LEVELS.index(held) >= LEVELS.index(level):
                continue
        table[_key(new)] = new
    with PATH.open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, FIELDS, lineterminator="\n")
        w.writeheader()
        w.writerows(table[k] for k in sorted(table))
