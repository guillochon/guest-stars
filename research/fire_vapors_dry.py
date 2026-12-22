"""Were Korea's nights of "vapor like fire light" preceded by drier days than other clear nights?

Data: day pages of the Royal Secretariat diary (Seungjeongwon ilgi, https://sjw.history.go.kr), which give a word
for the weather of the day and what the night watch saw. Two random samples of lunar months 1-4 with 3 to 9 vapor
records in the list of Wang et al. (2021): 24 months, then 40 others as a repeat with the design fixed beforehand.
Test: within each month, among days marked clear (no cloud, rain or snow), compare the share of wet days in the
three days before for vapor nights and for the rest, by shuffling nights within months. Meteor nights are the control:
nights that were also dark, clear and watched.
Fire predicts drier days before; an aurora does not care. Finding 72.

Pages are kept in papers/processed/sjw-days/<sample>/ (not in the repository) and fetched if missing (about 20 minutes).
Run: python research/fire_vapors_dry.py
"""
import collections
import html
import random
import re
import sys
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

DIR = Path(__file__).resolve().parent.parent / "papers" / "processed" / "sjw-days"
SAMPLES = {
    "first": ("A04030 A11020 A12030 A13010 A16030 A17030 A18020 A21020 A22020 A24020 A25010 A27010 C04020 C05020 "
        "C09020 C13010 C13020 C15020 D08020 D11020 D12030 D20020 E01030 F40030"),
    "repeat": ("A03020 A04010 A07020 A09020 A12020 A13020 A14010 A17020 A18010 A18011 A19030 A21030 A22030 A25030 "
        "A26030 B01010 B02010 B04010 B08010 B08040 B10010 C04010 C04030 C05030 C06030 C07030 C08040 C14010 "
        "C15010 D05020 D09020 D10020 D11030 F16030 F20020 F24030 F26030 F28040 F34030 F37020"),
}


def fetch(job):
    path, month, day = job
    if path.exists():
        return
    url = f"https://sjw.history.go.kr/id/SJW-{month}{day:02d}0"
    raw = urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": "reading-script/1.0"}), timeout=40).read()
    text = re.sub(r"(?s)<(script|style).*?</\1>", "", raw.decode("utf8", "replace"))
    text = html.unescape(re.sub(r"\s+", " ", re.sub("<[^>]+>", " ", text)))
    i = text.find("승정원일기", text.find("전체왕대"))
    path.write_text(text[i:text.find("한자목록", i)], encoding="utf8")


def load(sample):
    folder = DIR / sample
    folder.mkdir(parents=True, exist_ok=True)
    with ThreadPoolExecutor(3) as ex:
        list(ex.map(fetch, [(folder / f"{m}{d:02d}.txt", m, d) for m in SAMPLES[sample].split() for d in range(1, 31)]))
    months = collections.defaultdict(dict)
    for f in folder.glob("*.txt"):
        t = f.read_text(encoding="utf8")
        m = re.search(r"([^\s가-힣]{1,30}(?:\s[^\s가-힣]{1,12})?)\s+座目", t)
        sky = m[1] if m and re.search("[晴陰雨雪]", m[1]) else None
        months[f"{sample} {f.stem[:6]}"][int(f.stem[6:])] = (sky, bool(re.search("氣.{0,2}如火光", t)), "流星" in t)
    return months


def test(months, col, span=3, keep=lambda d: True, without=None, after=False, trials=10000):
    wet = lambda s: bool(re.search("[雨雪]", s))
    groups = []
    for M in months.values():
        g = []
        for d, day in M.items():
            near = [M[k][0] for k in (range(d + 1, d + span + 1) if after else range(d - span, d)) if k in M and M[k][0]]
            if day[0] and "晴" in day[0] and not re.search("[雨雪陰]", day[0]) and keep(d) and len(near) == span and not (without and day[without]):
                g.append((sum(map(wet, near)) / span, day[col]))
        if any(b for _, b in g) and not all(b for _, b in g):
            groups.append(([a for a, _ in g], sum(b for _, b in g), sum(a for a, b in g if b)))
    n = sum(k for _, k, _ in groups)
    seen = sum(s for *_, s in groups)
    rng = random.Random(1)
    low = sum(sum(sum(rng.sample(a, k)) for a, k, _ in groups) <= seen + 1e-9 for _ in range(trials))
    expected = sum(sum(a) / len(a) * k for a, k, _ in groups)
    return f"{n:4} nights in {len(groups)} months: {seen / n:.1%} wet, {expected / n:.1%} expected, p (as dry) {low / trials:.4f}"


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf8")
    data = {s: load(s) for s in SAMPLES}
    data["both"] = data["first"] | data["repeat"]
    for name, months in data.items():
        print(name, sum(map(len, months.values())), "days")
        print("  vapors, 3 days before (the test)", test(months, 1))
        print("  the same, Moon out of the way   ", test(months, 1, keep=lambda d: d <= 10 or d >= 20))
        print("  meteors, 3 days before (control)", test(months, 2))
        print("  meteors on nights without vapor ", test(months, 2, without=1))
        print("  vapors, 5 days before           ", test(months, 1, span=5))
        print("  vapors, 3 days after            ", test(months, 1, after=True))
