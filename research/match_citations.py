"""Match the citations of numbered catalogs, and of the Goryeosa by day, with the records that they name.

For each citation this finds the record and its page, and checks that the year, the month and the day (where both give one)
agree. A date may be off by a day, because the night of a record spans two civil dates. The result goes to
data/citations.csv through egs.citations, with the level "matched". Ho (1962) has a script of its own, ho1962_check.py.

Texts: Hasegawa (1980), Yau & Stephenson (1988) and Ramsey (2007) from the bibctl library; Yau's thesis (1988), which the
library lacks, from scix_fulltext/; the Goryeosa's dated records from papers/processed/goryeosa-wikisource/dated.txt.

Run:   python research/match_citations.py            (print the citations that do not agree)
       python research/match_citations.py --write    (record the matches)
"""
import collections
import csv
import datetime
import re
import subprocess
import sys

from egs import DATA, ROOT
from egs.citations import record

MONTHS = "Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec".split()
SLIPPED = {67: (180, 222), 68: (223, 265), 69: (266, 307)}  # the numbers on three pages of Hasegawa, read from the page image
THESIS = "1988PhDT........52Y"
Record = tuple[int, str]  # the printed page, and the text from the date on


def library(key: str) -> list[tuple[int, str]]:
    """The pages of a paper in the bibctl library: number in the PDF, and text."""
    text = subprocess.run(["bibctl", "read", key, "1-200"], capture_output=True, encoding="utf-8", check=True).stdout
    parts = re.split(r"(?m)^--- page (\d+) ---$", text)
    return [(int(n), body) for n, body in zip(parts[1::2], parts[2::2])]


def hasegawa() -> dict[int, tuple[int, int, list[str]]]:
    """Table I by page: the first and last number, and the dates. In the scan's text the column of numbers has slipped
    against the dates, so a citation is matched when its date stands on the page that holds its number."""
    text = subprocess.run(["pdftotext", "-layout", "Y:/BibDesk/Hasegawa1980a-00.pdf", "-"], capture_output=True,
                          encoding="utf-8", errors="replace", check=True).stdout
    out, last, fix = {}, 0, str.maketrans("Il|];O", "111110")
    for page, body in enumerate(text.split("\f"), 59):
        if not 63 <= page <= 90:  # the introduction, and the notes, which repeat the numbers
            continue
        numbers, dates = [], []
        for line in body.splitlines():
            if m := re.match(r"\s{0,8}(\d{1,4})[*'\" ]", line):
                numbers.append(int(m[1]))
            m = re.match(r"\s{0,8}(?:[\dIl|]{1,4}\s?[*'\"]?\s+)?(-?\s?[\dIl|;\]]{1,4})(?=\s)(.{0,30})", line)
            if m and re.fullmatch(r"-?\d+", y := re.sub(r"\s", "", m[1]).translate(fix)):
                dates.append(f"{int(y) if int(y) > 0 else 1 - int(y)} {'BC ' if int(y) <= 0 else ''}{m[2]}")
        numbers = [n for n in numbers if last < n <= last + 90]
        # a stray number must not stretch the page: keep those that have a neighbor
        numbers = [n for n in numbers if {n - 1, n + 1, n - 2, n + 2} & set(numbers)]
        if numbers:
            low, high = SLIPPED.get(page, (min(numbers), max(numbers)))
            out[page] = low, high, dates
            last = high
    return out


def yau(first: str, last: str, count: int) -> dict[str, Record]:
    """An appendix of the thesis: between two headings, the numbered entries in order."""
    text = (ROOT / "scix_fulltext" / THESIS / "fulltext.txt").read_text(encoding="utf-8")
    text = text[text.index(first):]
    text = text[:text.index(last)] if last else text
    out, want = {}, 1
    for body in re.split(r"=====PAGE \d+=====", text):
        printed = re.findall(r"(?m)^(\d{3}) *$", body)
        for m in re.finditer(r"(?m)^(\d{1,3})\. (.{0,60})", body):
            if want <= int(m[1]) <= min(want + 6, count) and re.search(r"\d{2,4}", m[2]):
                out[m[1]] = int(printed[-1]) if printed else 0, m[2]
                want = int(m[1]) + 1
    return out


def yau_stephenson() -> dict[str, Record]:
    out = {}
    for page, body in library("Yau:1988a"):
        for m in re.finditer(r"(?m)^\s*(\d{1,3})\. (.{0,60})", body):
            if int(m[1]) <= 235 and re.match(r"\W*(?:AD )?\d{2,4}\b", m[2]):  # the scan mixes the columns of a page
                out.setdefault(m[1], (page + 174, m[2]))
    return out


def ramsey() -> dict[str, Record]:
    """The table of all objects, pp. 178-182, which gives the date and the number."""
    out = {}
    for page, body in library("Ramsey:2007a"):
        if 4 <= page <= 8:
            for m in re.finditer(r"(?m)^\s*(\d{2,3}(?:/\d+)?\b.{0,40}?)\s(\d{1,2}a?)(?: App\.)? [A-Z]", body):
                out.setdefault(m[2], (page + 174, m[1]))
    return out


def agrees(row: dict, head: str) -> bool:
    """Whether the date at the head of a record fits the entry."""
    year, near = abs(int(row["year"])), lambda a, b: abs(a - b) <= 1
    head = re.sub(r"(?<=\d)l|l(?=\d)", "1", re.sub(r"\(.*", "", head))
    if year not in [int(x) for x in re.findall(r"\d+", head)]:
        return False
    if (int(row["year"]) < 0) != (" BC" in head) and "AD" in head + "AD" and " BC" in head:
        return False
    said, ours = [m for m in re.findall("|".join(MONTHS), head)], re.findall("|".join(MONTHS), row["when"])
    if said and ours and not set(said) & set(ours):
        return False
    d, e = re.search(r"(?:%s)[a-z]*\.? ?(\d{1,2})(?!\d)" % "|".join(MONTHS), head), re.match(r"[A-Z][a-z]{2} (\d+)", row["when"])
    return not (d and e and said[0] == ours[0]) or near(int(d[1]), int(e[1]))


def goryeosa() -> dict[tuple, str]:
    """(chapter, date) of each dated record, and its text."""
    out = collections.defaultdict(str)
    for line in (ROOT / "papers/processed/goryeosa-wikisource/dated.txt").read_text(encoding="utf-8").splitlines():
        juan = line.split("|", 1)[0]
        for y, m, d in re.findall(r"\(\d+, (\d+), (\d+), (\d+), '", line):
            out[juan, datetime.date(int(y), int(m), int(d))] += line.rsplit("|", 1)[1]
    return out


def main() -> None:
    catalogs = {
        "Yau 1988, App. III": (THESIS, yau("Appendix III \n", "APPENDIX IV", 100)),
        "Yau 1988, App. V": (THESIS, yau("Appendix V \n", "", 847)),
        "Yau & Stephenson 1988": ("Yau:1988a", yau_stephenson()),
        "Ramsey 2007": ("Ramsey:2007a", ramsey()),
    }
    for name, (_, recs) in catalogs.items():
        print(name, len(recs), "records found")
    table = hasegawa()
    print("Hasegawa 1980", {p: (a, b, len(d)) for p, (a, b, d) in table.items()})
    korea, tally, matched, bad = goryeosa(), collections.Counter(), [], []
    with (DATA / "timeline.csv").open(encoding="utf-8", newline="") as f:
        rows = list(csv.DictReader(f))
    for r in rows:
        for part in map(str.strip, r["source"].split(";")):
            if m := re.fullmatch(r"(Hasegawa 1980) nos?\. ([\d, ]+)", part):
                ns = [int(n) for n in re.findall(r"\d+", m[2])]
                pages = sorted({p for n in ns for p, (a, b, _) in table.items() if a <= n <= b})
                if len(ns) == 1 and not any(agrees(r, d) for p in pages for d in table[p][2]):
                    # the numbers near a page break can have slipped to the next page
                    pages = [p for p, (a, b, dates) in table.items() if a - 12 <= ns[0] <= b + 12
                             and any(agrees(r, d) for d in dates)] or pages
                if not pages:
                    tally[m[1], "page not found"] += 1
                    continue
                key, where = "Hasegawa:1980a", f"p. {pages[0]}" if len(pages) == 1 else f"pp. {pages[0]}-{pages[-1]}"
                ok = any(agrees(r, d) for p in pages for d in table[p][2])
                have = [(0, "")]
            elif m := re.fullmatch(r"(.+?),? (?:nos?\.?|app\.) (\d[\da-z, -]*)", part):
                if m[1] not in catalogs:
                    continue
                key, recs = catalogs[m[1]]
                ns = [n for a, b in re.findall(r"(\d+a?)(?:-(\d+))?", m[2]) for n in (map(str, range(int(a), int(b) + 1)) if b else [a])]
                have = [recs[n] for n in ns if n in recs]
                if len(have) < len(ns):
                    tally[m[1], "record not found"] += 1
                    continue
                ok = all(agrees(r, h) for _, h in have) if len(have) == 1 else agrees(r, have[0][1])
                pages = sorted({p for p, _ in have if p})
                where = "" if not pages else f"p. {pages[0]}" if len(pages) == 1 else f"pp. {pages[0]}-{pages[-1]}"
            elif m := re.fullmatch(r"Goryeosa ([\d, ]+)", part):
                when = re.match(r"([A-Z][a-z]{2}) (\d+)", r["when"])
                if not when:
                    tally["Goryeosa", "no day in our date"] += 1
                    continue
                day = datetime.date(int(r["year"]), MONTHS.index(when[1]) + 1, int(when[2]))
                texts = [korea[j, day + datetime.timedelta(k)] for j in re.findall(r"\d+", m[1]) for k in (0, -1, 1)
                         if (j, day + datetime.timedelta(k)) in korea]
                if not texts:
                    tally["Goryeosa", "day not found"] += 1
                    continue
                key, where, have, ok = "goryeosa-wikisource", "", [(0, texts[0])], True
                m = re.fullmatch(r"(Goryeosa) .+", part)
            else:
                continue
            tally[m[1], "agrees" if ok else "DATE DIFFERS"] += 1
            matched.append((r, part, key, where, "matched")) if ok else bad.append((part, r["year"], r["when"], r["title"], have[0][1]))
    for k, n in sorted(tally.items()):
        print(*k, n, sep=" | ")
    for b in bad:
        print(*b, sep=" | ")
    if "--write" in sys.argv:
        record(matched)


if __name__ == "__main__":
    main()
