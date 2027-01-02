"""The star at noon that named Estrella Bay (Solomon Islands, 9 February 1568), and the Moon before Pizarro's death (1541).

Sources: Amherst & Thomson 1901, The Discovery of the Solomon Islands, vol. 1, pp. 19, 146, 164-165, and vol. 2, p. 196;
Cieza de Leon, The War of Chupas (Markham 1918), pp. 109-110. Dates are in the Julian calendar.

Run: uv run -q --no-project --with pyswisseph python research/star_at_noon_1568.py
"""
import swisseph as s

LAT, LON = -7.8, 159.7


def venus(y, m, d, hour):
    t = s.julday(y, m, d, hour - LON / 15, s.JUL_CAL)
    p = s.calc_ut(t, s.VENUS, s.FLG_MOSEPH)[0]
    az, alt, _ = s.azalt(t, s.ECL2HOR, (LON, LAT, 0), 0, 10, p[:3])
    ph = s.pheno_ut(t, s.VENUS, s.FLG_MOSEPH)
    return alt, (az + 180) % 360, ph[2], ph[4]


if __name__ == "__main__":
    for day in ((1568, 2, 9), (1568, 4, 18)):
        for h in (8, 10, 12, 13):
            print("%d-%02d-%02d %d h: Venus height %.0f, azimuth %.0f, %.0f degrees from the Sun, magnitude %.1f" % (*day, h, *venus(*day, h)))
    t, end = s.julday(1540, 6, 1, 0, s.JUL_CAL), s.julday(1541, 6, 26, 0, s.JUL_CAL)
    while True:
        a = s.lun_eclipse_when(t, s.FLG_MOSEPH, 0)[1]
        if a[0] > end:
            break
        local = [round((s.revjul(x, s.JUL_CAL)[3] - 77.03 / 15) % 24, 1) for x in a[2:6] if x]
        print("eclipse of the Moon at Lima", s.revjul(a[0] - 77.03 / 360, s.JUL_CAL)[:3], "size %.2f" % s.lun_eclipse_how(a[0], (-77.03, -12.05, 0), s.FLG_MOSEPH)[1][0],
              "partial from, to, total from, to (local hours):", local)
        t = a[0] + 20
