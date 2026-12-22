"""Sky checks for FINDINGS nos. 93-97: Chinese "auspicious", "great" and "guest" stars of 370, 398, 971 and 1138-1140.

Star places are J2000 positions precessed without proper motion (good to about 0.2 degree). Same conventions as ephemeris.py.
Needs: pip install pyswisseph.   Run: python research/auspicious_stars.py   (a few seconds)
"""
import swisseph as swe
from ephemeris import jd, position, magnitude, separation, height

STARS = {"gamma Eri": (59.51, -13.51), "eta Eri": (44.11, -8.90), "tau5 Eri": (53.45, -21.63), "kappa Vir": (213.22, -10.27),
         "beta Ari": (28.66, 20.81), "Canopus": (95.99, -52.70), "gamma Sgr": (271.45, -30.42), "phi Sgr": (281.41, -26.99)}
STEMS, BRANCHES = "甲乙丙丁戊己庚辛壬癸", "子丑寅卯辰巳午未申酉戌亥"


def star(name, J):
    lon, lat, _ = swe.cotrans((*STARS[name], 1), 23.4392911)
    T = (J - 2451545) / 36525
    return (lon + 1.396971 * T + 0.000309 * T * T) % 360, lat


def star_height(name, J, place):
    return swe.azalt(J, swe.ECL2HOR, (*place, 50), 0, 10, (*star(name, J), 1))[1]


def best(name, y, m, d, place, dark=-12):
    """Greatest height of a star while the Sun is below `dark` degrees, on the night after noon of the date."""
    hs = [star_height(name, J, place) for J in (jd(y, m, d, 12 + i / 6, place[0]) for i in range(144))
          if height("Sun", J, place)[0] < dark]
    return max(hs)


def day_name(J):
    n = int(J + 0.5 + 8 / 24) + 49
    return STEMS[n % 10] + BRANCHES[n % 12]


if __name__ == "__main__":
    changan, huatai, kaifeng, jin = (109.0, 34.3), (114.5, 35.5), (114.3, 34.8), (125.0, 45.5)
    print("93. Tianyuan (Eridanus) from Chang'an in the 4th month of 370: greatest height in the dark")
    for s in ("eta Eri", "gamma Eri", "tau5 Eri"):
        print("  ", s, [round(best(s, *d, changan)) for d in ((370, 5, 12), (370, 5, 25), (370, 6, 9))])
    for d in ((370, 5, 12), (370, 6, 9)):
        J = jd(*d, 20, 109)
        print("   Venus", d, "longitude %.0f, magnitude %.1f" % (position("Venus", J)[0], magnitude("Venus", J)))
    print("94. Before dawn at Huatai, January 398; the Basket runs from %.1f to %.1f"
          % (star("gamma Sgr", jd(398, 1, 14))[0], star("phi Sgr", jd(398, 1, 14))[0]))
    for d in (12, 13, 14, 15, 16):
        J = jd(398, 1, d, 6, 114.5)
        print("  ", d, "Venus %.1f Saturn %.1f apart %.1f" % (position("Venus", J)[0], position("Saturn", J)[0],
                                                            separation("Venus", "Saturn", J)))
    print("96. Days on which the Song court saw the Old Man Star (Canopus) in autumn, and the auspicious star of 971")
    for y, g in ((965, "辛酉"), (966, "乙卯"), (971, "辛卯"), (979, "乙亥"), (980, "己卯"), (981, "己卯"), (983, "辛卯"), (986, "己酉"),
                 (987, "辛亥"), (989, "癸亥"), (990, "丁卯"), (991, "辛未"), (992, "戊寅"), (993, "辛巳"), (994, "己丑")):
        for i in range(45):
            J = jd(y, 9, 1, 12, 120) + i
            if day_name(J) == g:
                print("  ", y, g, "%d-%d" % swe.revjul(J, swe.JUL_CAL)[1:3],
                      "Canopus at best %.1f" % best("Canopus", *map(int, swe.revjul(J - 1, swe.JUL_CAL)[:3]), kaifeng, -8))
                break
    print("97. Kang (kappa Vir) from the Jin capital: greatest height in the dark")
    for d in ((1139, 3, 23), (1139, 8, 15), (1139, 10, 10), (1140, 10, 13), (1140, 11, 3)):
        print("  ", d, round(best("kappa Vir", *d, jin, -10)))
    for d in ((1138, 6, 10), (1138, 6, 24), (1138, 7, 8)):
        J = jd(*d, 2, 114)
        print("   Mars", d, "%.0f, magnitude %.1f; beta Ari at %.0f" % (position("Mars", J)[0], magnitude("Mars", J), star("beta Ari", J)[0]))
