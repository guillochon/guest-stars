"""Do the official lists of strange Suns in China and Korea follow eruptions dated in polar ice? 2026-12-25.

research/dim_suns.py used the Suns that happened to be in our register. The lists here are complete for their source, in the years of
eruptions and in the quiet years alike, so that searching harder near eruptions cannot make a match.
  CHINA   Wenxian tongkao 284 (to 1224) and Qinding xu Wenxian tongkao 212 (1224-1644): every year from 400 CE with a Sun that was
          without light, blood-red, ochre, pale or blue in itself. Left out: haloes, spots, eclipses, and Suns "scattered like gold".
  KOREA   Goryeosa 47, the same rule, 1105-1392.
Match: an eruption of at least 5 Tg of sulfur in the years Y-2 to Y+1 of a Sun of year Y, the rule of dim_suns.py.
Chance: the whole list is shifted around its own span by 5 years or more (the spacing is kept) and matched again.
The blue Suns and the three springs of 1109-1111 were looked at after the lists had been read: they are no test, only a description.
Data: HolVol 1.1, Sigl & Toohey 2024, https://doi.org/10.1594/PANGAEA.971971. Run: python research/strange_suns.py FILE
"""
import sys
from math import comb

CHINA = [405, 452, 463, 479, 480, 482, 487, 501, 506, 512, 516, 520, 531, 566, 604, 618, 649, 670, 675, 682, 684, 704, 709, 727, 741, 790, 794,
         816, 825, 828, 835, 837, 844, 859, 880, 888, 1006, 1007, 1039, 1048, 1103, 1120, 1122, 1127, 1155, 1203, 1204, 1215, 1231, 1234,
         1311, 1313, 1315, 1316, 1333, 1335, 1336, 1337, 1338, 1339, 1341, 1355, 1358, 1456, 1458, 1459, 1462, 1463, 1464, 1468, 1469,
         1475, 1477, 1478, 1480, 1481, 1482, 1484, 1505, 1522, 1549, 1581, 1602, 1608, 1614, 1618, 1621, 1624, 1631, 1639, 1641, 1644]
KOREA = [1105, 1109, 1110, 1111, 1124, 1126, 1128, 1148, 1158, 1176, 1177, 1185, 1187, 1217, 1258, 1260, 1353, 1356, 1376]
BLUE = {604: "China", 1258: "Korea", 1522: "China", 1641: "China"}  # "blue, without light"; "pale, then blue, without light" in 1522

E = []
for line in open(sys.argv[1], encoding="utf-8").read().split("*/\n", 1)[1].split("\n")[1:]:
    c = line.split("\t")
    if len(c) > 9 and c[3] and 380 <= int(float(c[3])) <= 1900:
        E.append((int(float(c[3])), float(c[9])))
BIG = [y for y, s in E if s >= 5]
near = lambda y, back=2, on=1: [b for b in BIG if y - back <= b <= y + on]


def test(name, ys, a, b, back=2, on=1):
    n = sum(bool(near(y, back, on)) for y in ys)
    c = [sum(bool(near(a + (y - a + d) % (b - a + 1), back, on)) for y in ys) for d in range(5, b - a - 3)]
    print("%-28s %2d of %2d Suns match, by chance %.1f; %2.0f%% of the shifts do as well" % (
        name, n, len(ys), sum(c) / len(c), 100 * sum(k >= n for k in c) / len(c)))


if __name__ == "__main__":
    test("China, 400-1644", CHINA, 400, 1644)
    test("China, 1006-1644", [y for y in CHINA if y > 1000], 1000, 1644)
    test("Korea, 1105-1392", KOREA, 1105, 1392)
    test("Both, Y-3 to Y+3", CHINA + KOREA, 400, 1644, 3, 3)
    print("Suns in the years from 1 before to 3 after each eruption of 5 Tg (an average year has %.2f in China, %.2f in Korea):" % (
        len(CHINA) / 1245, len(KOREA) / 288))
    for b in sorted(BIG):
        if 400 < b < 1645:
            print("  %d: China %s; Korea %s" % (b, [y for y in CHINA if b - 1 <= y <= b + 3] or "-", [y for y in KOREA if b - 1 <= y <= b + 3] or ("-" if 1105 <= b <= 1392 else "no list")))
    runs = [y for y in range(1105, 1391) if all(z in KOREA for z in (y, y + 1, y + 2))]
    p = len(KOREA) / 288
    print("Three springs in a row in Korea:", runs, "; for independent years, expected %.2f in the whole list" % (286 * p**3))
    share = sum(bool(near(y)) for y in range(400, 1645)) / 1245
    k = sum(bool(near(y)) for y in BLUE)
    print("Blue Suns: %d of %d match (%s); a year chosen at random matches with a chance of %.2f, so by chance %.2f" % (
        k, len(BLUE), ", ".join("%d %s" % (y, near(y) or "none") for y in BLUE), share,
        sum(comb(len(BLUE), i) * share**i * (1 - share) ** (len(BLUE) - i) for i in range(k, len(BLUE) + 1))))
