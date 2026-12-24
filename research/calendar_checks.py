"""Dates behind eight records: the eclipse of 418, the comet of 947, the red star of 925, the pillar of light of 1034, the comet of 1389,
the eclipse of 1433, the comet of 1618 and the eclipse of 1825.

Julian dates before 15 October 1582. The Islamic dates use the tabular calendar, whose months can begin a day earlier or later
than the month that people saw. Needs pyswisseph (its built-in Moshier ephemeris).

Run:   python research/calendar_checks.py        (a second)
"""
import swisseph as swe

DAYS = "Monday Tuesday Wednesday Thursday Friday Saturday Sunday".split()


def day(jd, cal=swe.JUL_CAL):
    y, m, d, h = swe.revjul(jd, cal)
    return f"{DAYS[int(jd + 0.5) % 7]} {y}-{m:02d}-{d:02d} {h:04.1f}h UT"


def islamic(y, m, d):
    """Julian day at noon of the daytime of a tabular Islamic date (epoch 16 July 622)."""
    return d + (59 * (m - 1) + 1) // 2 + (y - 1) * 354 + (3 + 11 * y) // 30 + 1948439


def phase(jd, target):
    """The next time after jd when the Moon stands `target` degrees east of the Sun."""
    e = lambda t: (swe.calc_ut(t, swe.MOON, swe.FLG_MOSEPH)[0][0] - swe.calc_ut(t, swe.SUN, swe.FLG_MOSEPH)[0][0] - target) % 360
    t = jd + (360 - e(jd)) / 12.19
    for _ in range(20):
        t -= ((e(t) + 180) % 360 - 180) / 12.19
    return t


def main():
    sura = (44.3, 32.05, 30)
    _, t, a = swe.sol_eclipse_when_loc(swe.julday(418, 7, 1, 0, swe.JUL_CAL), sura, swe.FLG_MOSEPH)
    print("eclipse of 418 in Babylonia:", day(t[0] + 44.3 / 360).replace("UT", "local"), f"{a[0]:.0%} of the Sun's diameter covered")
    print("10 September 947:", day(swe.julday(947, 9, 10, 12, swe.JUL_CAL)), " 20 Safar 336:", day(islamic(336, 2, 20)))
    print("5 Rabi' II 313:", day(islamic(313, 4, 5)), "(the day begins at the sunset before)")
    print("23 Dhu al-Qa'da 425:", day(islamic(425, 11, 23)))
    for m in (1, 9):
        n = phase(swe.julday(1034, m, 10, 0, swe.JUL_CAL), 0)
        print("1034 new Moon", day(n), " full Moon", day(phase(n, 180)))
    print("29 Shawwal 836:", day(islamic(836, 10, 29)))
    edirne = (26.56, 41.68, 40)
    _, t, a = swe.sol_eclipse_when_loc(swe.julday(1433, 6, 1, 0, swe.JUL_CAL), edirne, swe.FLG_MOSEPH)
    print("eclipse at Edirne: greatest", day(t[0] + 26.56 / 360).replace("UT", "local"), f"magnitude {a[0]:.3f};",
          f"total for {(t[3] - t[2]) * 1440:.1f} minutes" if t[2] else "not total")
    # the 60-day count is at jiazi when (Julian day number - 11) % 60 is 0; xinsi is 17 days later. The day is that of Nanjing.
    m0, m1 = (int(phase(swe.julday(1389, m, 15, 0, swe.JUL_CAL), 0) + 118.8 / 360 + 0.5) for m in (6, 7))
    x = next(n for n in range(m0, m0 + 60) if (n - 11) % 60 == 17)
    print("1389, 6th Chinese month:", day(m0), "to", day(m1 - 1), " day xinsi:", day(x))
    _, t = swe.lun_eclipse_when(swe.julday(1825, 7, 1, 0), swe.FLG_MOSEPH)
    print("eclipse of the Moon in late 1825:", day(t[0] + 100.5 / 360, swe.GREG_CAL).replace("UT", "at Bangkok"))
    # the old Armenian year has 365 days; 1 Nawasard of year 1 was 11 July 552
    n = swe.julday(552, 7, 11, 12, swe.JUL_CAL) + 365 * 1067
    print("Nawasard 1068:", day(n, swe.GREG_CAL), "to", day(n + 29, swe.GREG_CAL))


if __name__ == "__main__":
    main()
