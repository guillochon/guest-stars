"""Era names and reign names, and the conversion from (name, year-in-era) to a
year of the Common Era. Years BCE are negative with no year zero: -134 is 134 BCE.

data/eras.csv is built from the zh.wikipedia era-name list by `egs build-eras`.
The reigns that predate era names (Lu dukes, Qin, early Western Han) are below.
"""
import csv
import re
import urllib.parse
import urllib.request

from . import DATA
from .parse import VARIANTS

WIKI_PAGE = "中国年号列表"

# Reigns counted by ruler, with the BCE year of "first year" (元年).
# 中 and 後 are the restarted counts of Wen and Jing.
REIGNS = {
    # Lu dukes of the Chunqiu.
    "隱公": -722, "桓公": -711, "莊公": -693, "閔公": -661, "僖公": -659,
    "釐公": -659, "文公": -626, "宣公": -608, "成公": -590, "襄公": -572,
    "昭公": -541, "定公": -509, "哀公": -494,
    # Qin.
    "始皇帝": -246, "始皇": -246, "二世": -209,
    # Western Han before era names.
    "高帝": -206, "高祖": -206, "孝惠": -194, "惠帝": -194, "高后": -187,
    "孝文": -179, "文帝": -179, "孝景": -156, "景帝": -156,
}
PHASES = {("孝文", "後"): -163, ("文帝", "後"): -163,
          ("孝景", "中"): -149, ("景帝", "中"): -149,
          ("孝景", "後"): -143, ("景帝", "後"): -143}

# A chapter heading that names one of these fixes the reign for bare "N年".
CHAPTER_REIGN = [
    ("高帝紀|高祖本紀", "高帝"), ("惠帝紀", "孝惠"), ("高后紀|呂太后本紀|呂后本紀", "高后"),
    ("文帝紀|孝文本紀", "孝文"), ("景帝紀|孝景本紀", "孝景"), ("秦始皇本紀", "始皇"),
] + [(d, d) for d in ("隱公", "桓公", "莊公", "閔公", "僖公", "文公", "宣公",
                      "成公", "襄公", "昭公", "定公", "哀公")]

_DIGITS = {c: i for i, c in enumerate("〇一二三四五六七八九")}


def numeral(s):
    """元 -> 1, 十七 -> 17, 二十三 -> 23, 廿一 -> 21. None if not a numeral."""
    if s == "元":
        return 1
    s = s.replace("有", "")
    s = s.replace("廿", "二十").replace("卅", "三十")
    if not s or any(c not in _DIGITS and c != "十" for c in s):
        return None
    if "十" in s:
        tens, _, ones = s.partition("十")
        if len(tens) > 1 or len(ones) > 1:
            return None
        return (_DIGITS[tens] if tens else 1) * 10 + (_DIGITS[ones] if ones else 0)
    return _DIGITS[s] if len(s) == 1 else None


def add_years(start, n):
    """Year n of a count whose first year is `start`."""
    y = start + n - 1
    return y + 1 if start < 0 <= y else y


# The simplified names of the source, converted to traditional characters, come out with the wrong one of two.
RESPELL = {"鹹": "咸", "歷": "曆", "啓": "啟", "昇平": "升平", "徵和": "征和"}
# Second spellings that the texts use for the same era.
ALIASES = {"升平": "昇平", "太興": "大興"}


def respell(name, start):
    """The standard spelling of an era name."""
    for a, b in RESPELL.items():
        name = name.replace(a, b)
    return "太興" if (name, start) == ("大興", 318) else name


def load_eras():
    """name -> list of (start, end, dynasty). Names are written as parse.py writes the texts, with their variants."""
    eras = {}
    with open(DATA / "eras.csv", encoding="utf-8") as f:
        for r in csv.DictReader(f):
            era = (int(r["start"]), int(r["end"]), r["dynasty"])
            for name in {r["name"], ALIASES.get(r["name"], r["name"])}:
                eras.setdefault(name.translate(VARIANTS), []).append(era)
    return eras


def _year(s):
    m = re.search(r"(前)?(\d+)年", s)
    if not m:
        return None
    return -int(m.group(2)) if m.group(1) else int(m.group(2))


def build():
    """Parse the Wikipedia era list into data/eras.csv."""
    from opencc import OpenCC
    cc = OpenCC("s2t")
    url = ("https://zh.wikipedia.org/w/index.php?action=raw&title="
           + urllib.parse.quote(WIKI_PAGE))
    req = urllib.request.Request(url, headers={"User-Agent": "research-script/0.1"})
    text = urllib.request.urlopen(req, timeout=60).read().decode("utf-8")
    rows, dynasty = [], ""
    for line in text.splitlines():
        h = re.match(r"=+\s*(.*?)\s*=+$", line)
        if h:
            dynasty = cc.convert(re.sub(r"\{\{.*?\}\}|\[\[|\]\]", "", h.group(1)))
            continue
        if not line.startswith("|[["):
            continue
        cells = line[1:].split("||")
        if len(cells) < 2:
            continue
        m = re.match(r"\[\[(?:[^\]|]*\|)?([^\]]+)\]\]", cells[0])
        if not m:
            continue
        span = re.split(r"[－—–\-~至]", cells[1], maxsplit=1)
        start = _year(span[0])
        if start is None:
            continue
        end = _year(span[1]) if len(span) > 1 else None
        name = respell(cc.convert(re.sub(r"-\{(.+?)\}-", r"\1", m.group(1))), start)
        rows.append((name, start, end if end is not None else start, dynasty))
    with open(DATA / "eras.csv", "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f)
        w.writerow(["name", "start", "end", "dynasty"])
        w.writerows(rows)
    print(f"wrote {len(rows)} eras")
