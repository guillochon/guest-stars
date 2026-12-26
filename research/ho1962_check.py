"""Match every citation of Ho Peng Yoke's 1962 catalog of comets and novae with the numbered record that it names.

The text comes from the bibctl library (Ho:1962a). For each citation "Ho 1962 no. N" in data/timeline.csv this finds record N,
the printed page where it starts, and whether the year and the month (and the day, if both give one) agree. A date may be off
by a day, because the night of a record spans two civil dates. The result goes to data/citations.csv through egs.citations.

Run:   python research/ho1962_check.py                 (print the citations whose dates do not agree)
       python research/ho1962_check.py --write         (record the matches; a citation that was checked keeps its level)
       python research/ho1962_check.py --json FILE     (the entries beside Ho's text, for a reader)
"""
import csv
import json
import re
import subprocess
import sys

from egs import DATA
from egs.citations import record

KEY, LAST = "Ho:1962a", 581  # his numbers skip 308
FIRST_PAGE = 127  # the printed page of page 1 of the PDF
MONTHS = "Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec".split()
# Numbers that the scan or the printer got wrong: what the text has, and the record it is.
MISREAD = {"168) 13th March, 39": 68, "{511) 25th March, 1439": 510, "(544) 8th March, 1537": 554}
CITED = re.compile(r"Ho 1962 nos?\.? (.+)")


def records() -> dict[int, tuple[int, str]]:
    """Ho's records by number: the printed page where each starts, and its text."""
    text = subprocess.run(["bibctl", "read", KEY, "1-200"], capture_output=True, encoding="utf-8", check=True).stdout
    for wrong, n in MISREAD.items():
        assert text.count(wrong) == 1, wrong
        text = text.replace(wrong, f"({n}) " + wrong.split(") ", 1)[1])
    pages = [(m.start(), int(m[1])) for m in re.finditer(r"(?m)^--- page (\d+) ---$", text)]
    starts, want = [], 1
    for m in re.finditer(r"(?m)^\s*[({\[]\s*([\dIlO]{1,3})[)}\]]", text):
        n = int(m[1].translate(str.maketrans("IlO", "110")))
        if want <= n <= want + 8:
            starts.append((n, m.start(), m.end()))
            want = n + 1
    out = {}
    for (n, a, b), (_, end, _) in zip(starts, starts[1:] + [(0, starts[-1][2] + 1500, 0)]):
        page = max(p for at, p in pages if at <= a)
        body = re.sub(r"--- page \d+ ---\n.*\n", "", text[b:end])
        out[n] = page + FIRST_PAGE - 1, body.strip()
    return out


def agrees(row: dict, text: str) -> bool:
    """Whether the date at the head of Ho's record fits the entry."""
    head = re.split(r'["\u201c]|\. The ', text[:110])[0].replace("\n", " ")
    head = re.sub(r"\bl\s?l?(?=\d|th|st)", lambda m: "1" * m[0].count("l"), head)
    year, near = abs(int(row["year"])), lambda a, b: a in (b, b + 1, b - 1)
    nums = [int(x) for x in re.findall(r"\d+", head)]
    if year not in nums and not (int(row["year"]) < 0 and any(near(year, x) for x in nums)):
        return False
    said, ours = [m for m in MONTHS if m in head], [m for m in MONTHS if m in row["when"]]
    if said and ours and not set(said) & set(ours):
        return False
    d, e = re.match(r"\D{0,3}(\d{1,2})\s?(?:st|nd|rd|th)", head), re.match(r"[A-Z][a-z]{2} (\d+)", row["when"])
    return not (d and e and said[:1] == ours[:1]) or near(int(d[1]), int(e[1]))


def main() -> None:
    ho, found, packs = records(), [], []
    print(len(ho), "records; not found:", [n for n in range(1, LAST + 1) if n not in ho and n != 308])
    with (DATA / "timeline.csv").open(encoding="utf-8", newline="") as f:
        rows = list(csv.DictReader(f))
    for i, r in enumerate(rows):
        for part in map(str.strip, r["source"].split(";")):
            if not (m := CITED.fullmatch(part)):
                continue
            ns = [int(x) for x in re.findall(r"\d+", m[1])]
            have = [n for n in ns if n in ho]
            pages = sorted({ho[n][0] for n in have})
            where = "" if not pages else f"p. {pages[0]}" if len(pages) == 1 else "pp. " + ", ".join(map(str, pages))
            ok = have == ns and all(agrees(r, ho[n][1]) for n in ns)
            found.append((r, part, where, ok))
            packs.append({"row": i, **{k: r[k] for k in ("year", "when", "title", "detail", "source")}, "citation": part,
                          "dates_agree": ok, "ho": {n: ho[n][1] for n in have}})
    odd = [(r["year"], r["when"], part, ho.get(int(re.search(r"\d+", part[7:])[0]), (0, "-"))[1][:45]) for r, part, _, ok in found if not ok]
    print(len(found), "citations,", len(odd), "without agreement")
    if "--json" in sys.argv:
        with open(sys.argv[sys.argv.index("--json") + 1], "w", encoding="utf-8") as f:
            json.dump(packs, f, ensure_ascii=False, indent=1)
    elif "--write" in sys.argv:
        record([(r, part, KEY, where, "matched") for r, part, where, ok in found if ok])
    else:
        for o in odd:
            print(*o, sep=" | ")


if __name__ == "__main__":
    main()
