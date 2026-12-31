"""data/citations.csv: how the text of an entry was checked against each source that it cites, and on which page.

A row holds the event (year, when, title), the citation as its source field gives it, the text that was used (`key`: the
bibctl key of the paper, a bibcode, the link of an excerpt, or the name of a report in research/), the page, and the level:
- matched: a script found the record that the citation names, and its date agrees with ours;
- used: the text of the source was read for the entry, when it was written or later;
- checked: the finished entry was read against the text of the source.
A citation of a modern catalog of old records (CATALOGS) needs no row: the entry was taken over from the catalog, which vouches
for its own sources, so it counts as checked. Its level is "trusted", to keep it apart from a text that we read again.
A page of the source as printed is "p. N"; "PDF p. N" counts the pages of the file. An excerpt from a work that is not cited
by page gives the place as the work counts it ("book 5, ch. 22", "col. 1022", "folio 20"). `print` is a fingerprint of the
entry's text at the time. After an edit, "matched" no longer counts and "checked" counts as "used", until the entry is
checked again.
"""
import csv
import datetime
import hashlib
import re

from . import DATA

PATH = DATA / "citations.csv"
FIELDS = ["year", "when", "title", "citation", "key", "where", "level", "checked", "print"]
LEVELS = ["matched", "used", "checked"]

# Modern catalogs, lists and surveys of old records, from 1800 on. Older compilers (Pingré, Lubienietzki, Riccioli), papers that
# study a few events, translations and our own calculations are not among them.
CATALOGS = re.compile(r"""(?:
    Ahn\ 2005 | Al-Trabulsy\ 1993 | Angot\ 1897 | Barrett\ 1978 | Basurah\ (?:2006|2010|2012) | Bekli\ &\ Chadou\ 2020 |
    Bielz\ 1862 | Bielz,\ Naturbegebenheiten | Bigot\ de\ Morogues\ 1812 | Botley\ 1964 | Britton\ 1937 | CBAT\ nova\ list |
    Chambers\ (?:1867|1902) | Chen\ Zungui\ 1984 | Chladni\ 1819 | Cook\ 1999 | Dall'Olmo\ (?:1978|1979|1980) | Downes\ &\ Szkody\ 1989 | Duerbeck\ 1987 |
    Farrington\ (?:1900|1915) | Flight\ 1887 | Fritz\ 1873 | GCVS | Greg\ 1860 | Hasegawa\ (?:1980|2002) | Hasegawa\ &\ Nakano\ 2001 |
    Hayakawa\ et\ al\.\ (?:2015|2016|2017) | Hellmann\ 1921 | Ho\ (?:1962|1964) | Imoto\ &\ Hasegawa\ 1958 | Inseki-japan | Jenniskens\ 1995 |
    Kataoka\ et\ al\.\ 2017 | Kirkwood\ 1867 | Kronk\ 1999 | Link\ (?:1962|1964) | Lowe\ 1870 | Lundmark\ 1921 |
    Martínez\ Usó\ &\ Marco\ Castillo\ 2017 | Meteoritical\ Bulletin\ Database | Newton\ 1972 | Nihon\ saiishi\ 1893 | Nihon\ temmon\ shiryo | Okazaki\ 2023 |
    Phipson\ 1867 | Rada\ &\ Stephenson\ 1992 | Ramsey\ (?:2006|2007) | Rico\ Sinobas\ 1855 | Rius\ 1998 | Roupas\ 2010 | Schove\ (?:1955|1984) |
    Seydl\ (?:1954|1955) | Shiryo\ soh?ran | Sicoli\ et\ al\.\ 2023 | Silverman\ 1998 | Simpson\ 2020 | Stephenson\ &\ Green\ 2009 | Stephenson\ (?:2013|2014) |
    Stothers\ 1979 | Tamazawa\ et\ al\.\ 2017 | Vaquero\ et\ al\.\ 2010 | Vyssotsky\ 1949 | Yau\ 1988 | Yau\ &\ Stephenson\ 1988 |
    Yau\ et\ al\.\ 1994
    )\b""", re.X)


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
    """The page and level of one citation of an entry: empty if we have no record of a check and the source is no modern catalog."""
    trusted = "trusted" if CATALOGS.match(citation) else ""
    r = table.get((int(row["year"]), row["when"], row["title"], citation))
    if not r:
        return {"where": "", "level": trusted} if trusted else {}
    level = r["level"] if r["print"] == fingerprint(row) else {"checked": "used", "used": "used"}.get(r["level"], trusted)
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
            if held in LEVELS and LEVELS.index(held) >= LEVELS.index(level):
                continue
        table[_key(new)] = new
    with PATH.open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, FIELDS, lineterminator="\n")
        w.writeheader()
        w.writerows(table[k] for k in sorted(table))
