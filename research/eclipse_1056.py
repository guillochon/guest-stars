"""Was the Sun eclipsed at Kyoto on the first day of the eighth month of 1056 or of 1057?

The Fuso ryakki puts a comet three days after such an eclipse, under 1057. Needs pyswisseph.
"""
import swisseph as swe

KYOTO = (135.75, 35.0, 50)
for y, m, d in ((1056, 9, 12), (1057, 9, 2)):
    start = swe.julday(y, m, d, 0, swe.JUL_CAL) - 3
    _, times, attr = swe.sol_eclipse_when_loc(start, KYOTO, swe.FLG_MOSEPH)
    print(f"{y}-{m}-{d}: next eclipse at Kyoto on", swe.revjul(times[0], swe.JUL_CAL)[:3], f"magnitude {attr[0]:.2f}")
