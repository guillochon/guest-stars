"""Do dimmed or colored Suns follow eruptions dated in polar ice? 2026-12-25.

THE RULE WAS WRITTEN BEFORE THE ERUPTION LIST WAS OPENED.
Records: every row of data/timeline.csv, 500 BCE to 1900 CE, whose text reports a Sun that was dim, without light, blue or blood-red
in itself. Left out: eclipses, haloes and mock suns, red skies without the Sun, and rows whose own text gives another cause (the forest
fires of 1365, 1371 and 1780, the dust of 744).
  KNOWN  a study already ties the row to an eruption; these only check the method.
  OPEN   all others. LONG means that the source gives a week or more, "many days" or "many times"; SHORT means less, or no length.
         A row whose year is nominal (180, reign of Ling) is left out of the count.
Match: an eruption of at least 1 Tg of sulfur (and, apart, at least 5 Tg) in the years Y-2 to Y+1 of a Sun of year Y.
Y+1 allows for the error of the ice dates, Y-2 for a veil that lasts.
Chance: all the open Suns together are shifted by 5 to 100 years either way (their spacing is kept) and matched again.
Data: HolVol 1.1, Sigl & Toohey 2024, https://doi.org/10.1594/PANGAEA.971971 (tab-separated text). Run: python research/dim_suns.py FILE
Changed after the first draft of the list, before any match was run: 306, 311, 566, 851, 1608 and 1625 added (the first text search missed
them), and the pale Sun of 44 BCE moved to KNOWN with Okmok. The years 180-800 overlap with test 19, so they are not a fresh test.
The lists are kept as they were tested. The rows added to the register later the same day come from a search near eruptions; the fair test
of complete lists is strange_suns.py.
"""
import sys
from math import comb

KNOWN = [-44, -43, 536, 626, 797, 939, 1256, 1465, 1783, 1815, 1831, 1883]
LONG = [463, 604, 1217, 1590, 1625]
SHORT = [-200, -28, 306, 311, 352, 499, 501, 566, 640, 682, 837, 841, 843, 851, 863, 872, 874, 875, 989, 1095, 1145, 1264, 1270, 1322, 1356,
         1603, 1608, 1624, 1720, 1732, 1839]

E = []
body = open(sys.argv[1], encoding="utf-8").read().split("*/\n", 1)[1].split("\n")[1:]
for line in body:
    c = line.split("\t")
    if len(c) > 9 and c[3] and -520 <= int(float(c[3])) <= 1900:
        E.append((int(float(c[3])), float(c[9]), c[6], c[12]))  # astronomical year, Tg of sulfur, latitude, name
astro = lambda y: y + 1 if y < 0 else y


def near(y, tg, back=2, on=1):
    return [e for e in E if y - back <= e[0] <= y + on and e[1] >= tg]


def test(name, years, tg, back=2, on=1):
    ys = [astro(y) for y in years]
    n = sum(bool(near(y, tg, back, on)) for y in ys)
    years_hit = {y for y in range(-420, 1801) if near(y, tg, back, on)}
    sh = [d for d in range(-100, 101) if abs(d) >= 5]
    c = [sum(min(y + d, 2 * 1897 - y - d) in years_hit or bool(near(y + d, tg, back, on)) for y in ys) for d in sh]
    print("  %-26s >= %d Tg: %2d of %2d, by chance %.1f; %2.0f%% of the shifts do as well" % (
        name, tg, n, len(ys), sum(c) / len(c), 100 * sum(k >= n for k in c) / len(c)))


if __name__ == "__main__":
    print(len(E), "eruptions, 520 BCE to 1900 CE;", sum(e[1] >= 1 for e in E), "of 1 Tg or more,", sum(e[1] >= 5 for e in E), "of 5 or more")
    for tg in (1, 5):
        test("KNOWN", KNOWN, tg)
        test("KNOWN and OPEN together", KNOWN + LONG + SHORT, tg)
        test("OPEN, all", LONG + SHORT, tg)
        test("OPEN, long", LONG, tg)
        test("OPEN, short", SHORT, tg)
        test("OPEN, after 800", [y for y in LONG + SHORT if y > 800], tg)
        test("OPEN, 180-800 (test 19)", [y for y in LONG + SHORT if 0 < y <= 800], tg)
    print("Wider and narrower windows, looked at afterwards:")
    test("OPEN, Y-1 to Y", LONG + SHORT, 1, 1, 0)
    test("OPEN, Y-3 to Y+3", LONG + SHORT, 1, 3, 3)
    k, n, base = 2, 36, 3.4 / 36  # open Suns after eruptions of 5 Tg; how many more could be hidden?
    for m in range(1, 200):
        q = m / 200 + (1 - m / 200) * base
        if sum(comb(n, i) * q**i * (1 - q) ** (n - i) for i in range(k + 1)) < 0.05:
            print("Upper limit (95%%): %.0f%% of the open Suns follow an eruption of 5 Tg" % (m / 2))
            break
    suns = {astro(y) for y in KNOWN + LONG + SHORT}
    big = [e for e in E if e[1] >= 5 and e[0] <= 1890 and e[2] and float(e[2]) > -30]
    miss = [e for e in big if not any(e[0] - 1 <= s <= e[0] + 2 for s in suns)]
    print("%d eruptions of 5 Tg or more in the tropics or the north; %d have a dim Sun in the register. Without one:" % (len(big), len(big) - len(miss)))
    print("  " + ", ".join("%d:%.0f@%s" % (e[0] if e[0] > 0 else e[0] - 1, e[1], e[2]) for e in sorted(miss)))
    print("Each Sun, eruptions from 5 years before to 4 after (year:Tg@latitude):")
    for y in sorted(KNOWN + LONG + SHORT):
        a = astro(y)
        print("  %5d %-5s %-5s %s" % (y, "KNOWN" if y in KNOWN else "LONG" if y in LONG else "", "MATCH" if near(a, 1) else "",
              ", ".join("%d:%.1f@%s %s" % (e[0] if e[0] > 0 else e[0] - 1, e[1], e[2], "" if e[3] == "N/A" else e[3]) for e in E if a - 5 <= e[0] <= a + 4)))
