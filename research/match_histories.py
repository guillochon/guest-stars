"""Match the citations of the Chinese dynastic histories by date with the chapters that they name.

A chapter gives each record an era name, a year, a month and often a day in the cycle of 60. This walks through the chapter,
keeps the last era, year and month, and converts our date to the Chinese calendar. A citation agrees when the chapter has a
record of something in the sky in the same year and month and, where our date has a day, on that day or the next one. A date
that does not agree is not proof of a mistake: a chapter may carry its year from a heading that this script cannot read.

Texts: corpus/ (Kanripo) and papers/processed/ (Wikisource); corpus/lunar_months.csv holds the first day of every lunar month
from 250 BCE to 1912, made with the sxtwl library.

Run:   python research/match_histories.py            (counts, and the citations that do not agree)
       python research/match_histories.py --write    (record the matches)
"""
import bisect
import collections
import csv
import functools
import re
import sys

from egs import DATA, ROOT
from egs.citations import record
from egs.eras import REIGNS, add_years, load_eras, numeral

MONTHS = "Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec".split()
KANRIPO = {"Hanshu": 7, "Hou Hanshu": 9, "Jinshu": 15, "Songshu": 16, "Nan Qishu": 17, "Chenshu": 19, "Weishu": 20, "Suishu": 23,
           "Nanshi": 24, "Beishi": 25, "Jiu Tangshu": 26, "Xin Tangshu": 27}
WIKISOURCE = {"Songshi": ["songshi*-wikisource/juan{:03d}.txt", "wikisource-auroras/宋史*_卷{:03d}.txt", "wikisource-chapters/*宋史*卷{:03d}.txt"],
              "Xin Tangshu": ["wikisource-auroras/新唐書*_卷{:03d}.txt"], "Jiu Tangshu": ["wikisource-auroras/舊唐書*_卷{}.txt"],
              "Jiu Wudaishi": ["wikisource-auroras/舊五代史*_卷{}.txt"], "Mingshi": ["wikisource-chapters/r_明史_卷{}.txt"]}
STEMS, BRANCHES = "甲乙丙丁戊己庚辛壬癸", "子丑寅卯辰巳午未申酉戌亥"
CYCLE = {STEMS[i % 10] + BRANCHES[i % 12]: i for i in range(60)}
SKY = re.compile("星|彗|孛|[氣气]|隕|流|光|虹|天|[雲云]|日|旗|石|見|见|守|犯|入|出")
# Variant and simplified characters, as the era names of data/eras.csv write them.
SAME = str.maketrans("徳寛夘歴历歷鹹昇寕寜黄戍淸靑乐万统顺庆启啓祯兴龙熈凞", "德寬卯曆曆曆咸升寧寧黃戌清青樂萬統順慶啟啟禎興龍熙熙")


def julian_day(y: int, m: int, d: int) -> int:
    """Of a date as the catalog writes it: the Julian calendar to 4 October 1582, no year 0."""
    y = y + 1 if y < 0 else y
    a = (14 - m) // 12
    y2, m2 = y + 4800 - a, m + 12 * a - 3
    n = d + (153 * m2 + 2) // 5 + 365 * y2 + y2 // 4
    return n - 32083 if (y, m, d) < (1582, 10, 15) else n - y2 // 100 + y2 // 400 - 32045


@functools.cache
def lunar() -> tuple[list[int], list[tuple]]:
    with (ROOT / "corpus/lunar_months.csv").open() as f:
        rows = [tuple(map(int, r)) for r in list(csv.reader(f))[1:]]
    return [r[0] for r in rows], [r[1:] for r in rows]


def month_of(jd: int) -> tuple[int, int, int]:
    """The Chinese year (as the catalog counts), the month, and whether it is a leap month."""
    starts, months = lunar()
    y, m, leap = months[bisect.bisect_right(starts, jd) - 1]
    return (y if y > 0 else y - 1), m, leap


@functools.cache
def chapter(work: str, n: int) -> tuple:
    """The records of a chapter: (years that its era and year can mean, month, leap, day, text).
    The day is its place in the cycle, or minus the day of the month, or None."""
    files = list((ROOT / "corpus").glob(f"KR2a{KANRIPO[work]:04d}/KR2a{KANRIPO[work]:04d}_{n:03d}.txt")) if work in KANRIPO else []
    for pattern in WIKISOURCE.get(work, []):
        files += (ROOT / "papers/processed").glob(pattern.format(n))
    eras = {k.translate(SAME): [s for s, _, _ in v] for k, v in load_eras().items()}
    eras.setdefault("太興", []).append(318)  # the table writes it 大興
    for k, v in REIGNS.items():
        eras.setdefault(k, []).append(v)
    out = []
    for path in files:
        text = path.read_text(encoding="utf-8")
        text = re.sub(r"(?m)^#.*$|<[^>]*>|¶|\s|/", "", text).translate(SAME)
        text = re.sub(r"-\{(.)\}-", r"\1", text)
        text = re.sub(r"景(?=[子寅辰午申戌])", "丙", text)  # the Tang avoided the character of an emperor's name
        token = re.compile("(?P<era>%s)(?=.{0,2}[元一二三四五六七八九十]{1,3}[年載])|(?P<year>元|[一二三四五六七八九十]{1,3})[年載]"
                           "|(?P<leap>閏)?(?P<month>正|十?[一二]|[三四五六七八九十])?月(?!犯|掩|入|食|暈|在|蝕)|(?P<day>[%s][%s])|(?P<nth>[一二三四五六七八九十]{1,3})日(?!中|內|内|乃|而|不|滅|没|沒|始)"
                           % ("|".join(sorted(eras, key=len, reverse=True)), STEMS, BRANCHES))
        starts, year, month, leap = [], None, None, 0
        marks = list(token.finditer(text))
        for m, after in zip(marks, marks[1:] + [None]):
            said = text[m.end():after.start() if after else m.end() + 80][:160]
            if m["era"]:
                starts, month = eras[m["era"]], None
            elif m["year"]:
                year, month = 1 if m["year"] == "元" else numeral(m["year"]), None
            elif m["day"] is None and m["nth"] is None:
                if m["month"]:
                    month = 1 if m["month"] == "正" else numeral(m["month"])
                leap = 1 if m["leap"] else 0
            if month and year:
                years = frozenset(add_years(s, year) for s in starts)
                out.append((years, month, leap, CYCLE.get(m["day"]) if m["day"] else -(numeral(m["nth"]) or 99) if m["nth"] else None, said))
    return tuple(out)


def dates(row: dict) -> tuple[list[tuple], list[int]]:
    """The Chinese months that the date of an entry can mean, and its days, as chapter() writes them."""
    named = re.findall(r"(%s)(?: (\d+))?" % "|".join(MONTHS), row["when"])
    if not named:
        return [], []
    y, m = int(row["year"]), MONTHS.index(named[0][0]) + 1
    if named[0][1]:
        jd = julian_day(y, m, int(named[0][1]))
        nth = jd - lunar()[0][bisect.bisect_right(lunar()[0], jd) - 1] + 1
        return [month_of(jd), month_of(jd - 1), month_of(jd + 1)], [(jd + 49 + k) % 60 for k in (0, -1, 1)] + [-nth, 1 - nth, -1 - nth]
    # "Sep-Oct" is a lunar month that begins in September; "Sep" alone may be one that lies mostly in September.
    first, last = julian_day(y, m, 1), julian_day(y, m, 28)
    return [month_of(last)] if len(named) > 1 else [month_of(first + 14), month_of(last)], []


def main() -> None:
    tally, matched, bad = collections.Counter(), [], []
    with (DATA / "timeline.csv").open(encoding="utf-8", newline="") as f:
        rows = list(csv.DictReader(f))
    works = sorted(set(KANRIPO) | set(WIKISOURCE), key=len, reverse=True)
    for r in rows:
        for part in map(str.strip, r["source"].split(";")):
            m = re.fullmatch(r"(%s) (\d[\d, ]*)" % "|".join(works), part)
            if not m:
                continue
            recs = [x for n in re.findall(r"\d+", m[2]) for x in chapter(m[1], int(n))]
            months, days = dates(r)
            if not recs or not months:
                tally[m[1], "no text here" if not recs else "no month in our date"] += 1
                continue
            hits = [x for x in recs if SKY.search(x[4]) and any(y in x[0] and (x[1], x[2]) == (mo, lp) for y, mo, lp in months)
                    and (not days or x[3] in days)]
            tally[m[1], "agrees" if hits else "not found"] += 1
            if hits:
                matched.append((r, part, "corpus" if m[1] in KANRIPO else "wikisource", "", "matched"))
            else:
                bad.append((part, r["year"], r["when"], r["title"], months[0]))
    for k, n in sorted(tally.items()):
        print(*k, n, sep=" | ")
    for b in bad:
        print(*b, sep=" | ")
    if "--write" in sys.argv:
        record(matched)


if __name__ == "__main__":
    main()
