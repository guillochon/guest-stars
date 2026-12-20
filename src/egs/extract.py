"""Find every passage that may describe a transient star, and date it.

Writes out/passages.csv, one row per hit. Nothing is filtered here; the flags
are for the matching step and for the reader.
"""
import csv
import re
from bisect import bisect_right

from . import CORPUS, OUT
from .eras import CHAPTER_REIGN, PHASES, REIGNS, add_years, load_eras, numeral
from .fetch import load_sources
from .parse import parse

# term class -> pattern
TERMS = {
    "guest": "客星",
    "bo": "星孛|孛星|有孛|孛[于於]",
    "hui": "彗星|有彗|彗[見出]",
    "long": "長星",
    "peng": "蓬星",
    "candle": "燭星",
    "new": "有星[出見入晝]|異星|妖星|祅星|新星|奇星",
    "day": "星晝見|晝見",
    "big": "大星",
    "auspicious": "景星|周伯|含譽|瑞星|德星",
    "named": "國皇|天欃|天槍|蚩尤旗|歸邪|昭明星|司危|旬始|天棓",
}
TERM_RE = re.compile("|".join(f"(?P<{k}>{v})" for k, v in TERMS.items()))

NUM = "元|十有[一二三四五六七八九]|[一二三四五六七八九十廿卅]{1,3}"
PLANET = re.compile("太白|歲星|熒惑|填星|鎮星|辰星|五星")
# 天漢 is also the Milky Way: "至於天漢" is a path, not an era.
PATH_VERB = "至於于入出干歷絕貫抵及經"
METEOR = re.compile("流|隕|墜|奔|有聲|如雷|雨")
OMEN = re.compile("占曰|占|則|主|其國|其下|必有|不出|所謂|者")
MONTH_DAY = re.compile(
    "[正一二三四五六七八九十閏]+月|[甲乙丙丁戊己庚辛壬癸][子丑寅卯辰巳午未申酉戌亥]")
NOT_LU = "齊晉秦楚宋衛鄭陳蔡曹燕吳越虢虞趙魏韓"
HAN_HINT = re.compile("漢|王莽")
OTHER_HINT = re.compile("[晉魏吳蜀宋齊梁陳隋唐周趙燕涼]")
LATER_NAMESAKES = {"文帝", "景帝", "高祖", "惠帝", "高帝"}
DUKES = {k for k in REIGNS if k.endswith("公")}


class Dater:
    """Tracks the current reign or era and year while scanning a text."""

    median = None

    def __init__(self, scope):
        eras = load_eras()
        self.scope = scope
        if scope == "han":
            eras = {k: [e for e in v if e[0] <= 220][:1] for k, v in eras.items()}
            eras = {k: v for k, v in eras.items() if v}
        self.eras = eras
        names = sorted(set(eras) | set(REIGNS), key=len, reverse=True)
        alt = "|".join(map(re.escape, names))
        # "建武三年", and the change formula "改元為建武" (first year, no numeral)
        self.explicit = re.compile(
            f"(?P<name>{alt})(?P<ph>[中後])?元?(?P<n>{NUM})年"
            f"|(?:改元|建元)[為曰]?(?P<name2>{alt})(?!元?(?:{NUM})年)")
        self.bare = re.compile(
            f"(?P<ph>[中後])?元?(?P<n>{NUM})年"
            "(?=[，。]?(?:[春夏秋冬正閏王]|[一二三四五六七八九十]+月))")
        self.chapter = [(re.compile(p), r) for p, r in CHAPTER_REIGN]

    def scan(self, main, heads):
        """Return sorted (offset, state) pairs. state is a dict or None."""
        events = []
        for off, h in heads:
            st = None
            m = self.explicit.search(h)
            if m:
                st = self._explicit(m, h, None, chapter=True)
            if st is None:
                for rx, reign in self.chapter:
                    if rx.search(h):
                        st = dict(label=reign, start=REIGNS[reign], n=None, alts=[],
                                  amb=False, kind="chapter", reign=reign, chapter=reign)
                        break
            events.append((off, -1, st or "reset"))
        for m in self.explicit.finditer(main):
            events.append((m.start(), m.end(), m))
        for m in self.bare.finditer(main):
            events.append((m.start(), m.end(), ("bare", m)))
        events.sort(key=lambda e: (e[0], e[1]))
        # The typical year of this file, from the dates that have one reading.
        # A reused era name is read as the instance nearest to it.
        sure = []
        for m in self.explicit.finditer(main):
            if m.group("name2"):
                continue
            c, n = self.eras.get(m.group("name")), numeral(m.group("n"))
            if c and n and len({s for s, _, _ in c}) == 1:
                sure.append(add_years(c[0][0], n))
        self.median = sorted(sure)[len(sure) // 2] if len(sure) >= 3 else None
        out, cur, last_end, last_sure = [], None, -1, None
        for off, end, ev in events:
            if ev == "reset":
                cur = None
            elif isinstance(ev, dict):
                cur = ev
            elif isinstance(ev, tuple):
                if off < last_end or cur is None:
                    continue            # part of an explicit date, or no context
                cur = self._bare(ev[1], cur)
            else:
                st = self._explicit(ev, main, last_sure, chapter_state=cur)
                if st is None:
                    continue
                cur, last_end = st, end
                if not st["amb"] and st["n"]:
                    last_sure = (end, add_years(st["start"], st["n"]))
            if cur is not None and not isinstance(ev, dict):
                cur = dict(cur, at=end)
            out.append((off, cur))
        return out

    def _explicit(self, m, text, last_sure, chapter=False, chapter_state=None):
        if m.group("name2"):
            name, ph, n = m.group("name2"), None, 1
            if name in REIGNS:
                return None
        else:
            name, ph, n = m.group("name"), m.group("ph"), numeral(m.group("n"))
        if n is None:
            return None
        pre = text[max(0, m.start() - 12):m.start()]
        chap = (chapter_state or {}).get("chapter")
        if name in REIGNS:
            if name in DUKES and pre and pre[-1] in NOT_LU:
                return None
            start = PHASES.get((name, ph), REIGNS[name]) if ph else REIGNS[name]
            if ph and (name, ph) not in PHASES:
                return None
            # In a general compilation 文帝 or 高祖 may be a later emperor.
            if (self.scope == "all" and name in LATER_NAMESAKES
                    and not HAN_HINT.search(pre)):
                return None
            amb = False
            return dict(label=name + (ph or ""), start=start, n=n, alts=[], amb=amb,
                        kind="explicit", reign=name,
                        chapter=name if chapter else chap)
        if ph:
            return None
        if name == "天漢" and pre and pre[-1] in PATH_VERB:
            return None
        # 後元 inside a Wen or Jing chapter is that emperor's later count.
        if name == "後元" and chap in ("孝文", "孝景"):
            return dict(label=chap + "後", start=PHASES[(chap, "後")], n=n, alts=[],
                        amb=False, kind="explicit", reign=chap, chapter=chap)
        cands = self.eras[name]
        if len(cands) > 1:
            if HAN_HINT.search(pre):
                cands = [c for c in cands if "漢" in c[2] or "新朝" in c[2]] or cands
            elif OTHER_HINT.search(pre[-6:]):
                cands = [c for c in cands if "漢" not in c[2]] or cands
        starts = sorted({c[0] for c in cands})
        amb = len(starts) > 1
        start = starts[0]
        if amb and last_sure and m.start() - last_sure[0] < 3000:
            start = min(starts, key=lambda s: abs(s - last_sure[1]))
        elif amb and self.median is not None:
            start = min(starts, key=lambda s: abs(s - self.median))
        return dict(label=name, start=start, n=n, alts=starts if amb else [], amb=amb,
                    kind="explicit", reign=None, chapter=chap)

    def _bare(self, m, cur):
        n, ph = numeral(m.group("n")), m.group("ph")
        if n is None:
            return cur
        reign = cur.get("reign")
        if ph:
            if reign and (reign, ph) in PHASES:
                return dict(cur, label=reign + ph, start=PHASES[(reign, ph)], n=n,
                            kind="bare")
            return cur
        if cur["n"] is not None and n < cur["n"] and cur.get("reign") is None:
            return cur                  # a count going backwards is not this era
        return dict(cur, n=n, kind="bare")


def _state_at(events, offs, pos):
    i = bisect_right(offs, pos) - 1
    return events[i][1] if i >= 0 else None


def scan_file(path, src, dater):
    doc = parse(path.read_text(encoding="utf-8", errors="replace"))
    text, comm = doc.text, doc.comm
    main_idx = [i for i in range(len(text)) if not comm[i]]
    main = "".join(text[i] for i in main_idx)
    # heading offsets are in full-text coordinates; convert to main coordinates
    heads = [(bisect_right(main_idx, off - 1), h) for off, h in doc.heads]
    events = dater.scan(main, heads)
    offs = [e[0] for e in events]
    head_offs = [h[0] for h in heads]
    canon = re.compile(src["canon"]) if src.get("canon") else None
    for m in TERM_RE.finditer(text):
        pos = m.start()
        mpos = bisect_right(main_idx, pos) - 1          # nearest main char before
        st = _state_at(events, offs, mpos)
        hi = bisect_right(head_offs, mpos) - 1
        section = heads[hi][1] if hi >= 0 else heads[0][1]
        year = conf = ""
        if st and st["n"]:
            year = add_years(st["start"], st["n"])
            d = mpos - st.get("at", mpos)
            conf = "chapter" if st["kind"] == "chapter" else (
                "explicit" if d <= 80 and st["kind"] == "explicit" else
                "near" if d <= 400 else "far")
            if src.get("dating") == "strict" and conf != "explicit":
                conf = "far"
        before, after = text[max(0, pos - 30):pos], text[m.end():m.end() + 30]
        cls = m.lastgroup
        yield dict(
            source=src["id"], title=src["title"], file=path.stem, section=section[:40],
            canon=int(bool(canon and canon.search(section))),
            standard=int(bool(src.get("standard"))),
            in_commentary=int(comm[pos]), term=m.group(), cls=cls,
            year=year, era=st["label"] if st else "", n=st["n"] if st and st["n"] else "",
            conf=conf, era_ambiguous=int(bool(st and st["amb"])),
            year_alts=" ".join(str(add_years(s, st["n"])) for s in st["alts"])
            if st and st["n"] else "",
            has_month_day=int(bool(MONTH_DAY.search(before))),
            planet=int(bool(PLANET.search(before[-6:]))),
            meteor=int(bool(METEOR.search(after[:20]))),
            omen=int(bool(OMEN.search(before[-12:] + after[:16]))),
            context=text[max(0, pos - 70):m.end() + 90])


def run():
    OUT.mkdir(exist_ok=True)
    daters = {}
    n = 0
    with open(OUT / "passages.csv", "w", encoding="utf-8-sig", newline="") as f:
        w = None
        for src in load_sources():
            d = CORPUS / src["id"]
            if not d.exists():
                print(f"missing {src['id']} {src['title']}: run `egs fetch`")
                continue
            dater = daters.setdefault(src["scope"], Dater(src["scope"]))
            k = 0
            for path in sorted(d.glob("*.txt")):
                for row in scan_file(path, src, dater):
                    if w is None:
                        w = csv.DictWriter(f, fieldnames=list(row))
                        w.writeheader()
                    w.writerow(row)
                    k += 1
            print(f"{src['id']} {src['title']}: {k} hits", flush=True)
            n += k
    print(f"{n} passages -> out/passages.csv")
