"""Tests the date in Yoshizumi's memorial on the guest star of 1006.

The court scholar Yoshizumi wrote that the hexagram Guai rules the days from the 23rd to the 28th of the third month,
one line of the hexagram a day, and that the star first entered on the 28th, the top line. In the calendars of the Tang,
which Japan still used, the ruler's hexagram of the third month begins 6.087 days after the mean solar term Guyu, and lasts as
long. This script works out when that was, and which day of the month each date is. Needs pyswisseph.
"""
import swisseph as swe
G, Z = "甲乙丙丁戊己庚辛壬癸", "子丑寅卯辰巳午未申酉戌亥"
KYOTO = 135.75 / 360
YEAR = 365.2446                                  # the Xuanming calendar's year (3068055 / 8400 days)


def sun(j): return swe.calc_ut(j, swe.SUN)[0][0]


# true winter solstice of December 1005, by bisection
a, b = swe.julday(1005, 12, 10, 0, 0), swe.julday(1005, 12, 21, 0, 0)
while b - a > 1e-5:
    m = (a + b) / 2
    a, b = (m, b) if sun(m) < 270 else (a, m)


def show(label, j):
    y, mo, d, h = swe.revjul(j + KYOTO, 0)
    k = int(swe.julday(y, mo, d, 12, 0) + 49.5) % 60
    print(f"{label:34s} {y}-{mo:02d}-{d:02d} {h:4.1f}h Kyoto, day {G[k % 10]}{Z[k % 12]}")


for err in (0.0, 0.5, 1.0):                      # the calendar's solstice may run late against the sky
    s = a + err
    guyu = s + YEAR / 24 * 8
    print(f"\ncalendar solstice {err} days after the true one")
    show("winter solstice", s)
    show("Guyu (mean)", guyu)
    show("Guai begins", guyu + YEAR / 60)
    show("Guai ends", guyu + YEAR / 30)
print()
j = swe.julday(1006, 4, 1, 0, 0)                 # new Moon that opens the third month
while (swe.calc_ut(j, 1)[0][0] - sun(j)) % 360 < 180: j -= 0.05
while (swe.calc_ut(j, 1)[0][0] - sun(j)) % 360 > 180: j += 0.01
show("new Moon", j)
first = swe.revjul(j + KYOTO, 0)
j1 = swe.julday(first[0], first[1], first[2], 12, 0)
for n in (23, 28): show(f"day {n} of the third month", j1 - KYOTO + n - 1)
