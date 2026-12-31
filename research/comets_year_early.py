"""Is the "comet in Pisces" of October 1467 the comet of autumn 1468, entered a year early? And is Littara's year 1527 sound?

The orbit of C/1468 S1 is Hasegawa's, as JPL's Small-Body Database gives it: a parabola, no planets' pull. Longitudes and
declinations are for the equinox of the date, days are Julian. Littara (1593, p. 156) puts a swarm of locusts on Saturday 5 June
of the year of the sack of Rome (1527), one page before his comet of "the next year". See finding 280.

Needs: pip install pyswisseph
Run:   python research/comets_year_early.py        (about a second)
"""
import swisseph as swe

from comets_year_late import place

C1468 = (0.85, 138, 107, 91, 2257524.8)  # q (AU), inclination, node, argument of perihelion (J2000), day of perihelion
SIGNS = "Ari Tau Gem Can Leo Vir Lib Sco Sgr Cap Aqr Psc".split()
DAYS = "Mon Tue Wed Thu Fri Sat Sun".split()

if __name__ == "__main__":
    print("C/1468 S1")
    for d in [(1468, 9, 18), (1468, 9, 29), (1468, 10, 5), (1468, 10, 12), (1468, 10, 20), (1468, 11, 1), (1468, 12, 1), (1468, 12, 8)]:
        lon, lat, ra, dec, _ = place(C1468, swe.julday(*d, 18, swe.JUL_CAL))
        print("  %d-%02d-%02d  longitude %5.1f (%s) latitude %+5.1f | RA %5.1f Dec %+5.1f" % (*d, lon, SIGNS[int(lon // 30)], lat, ra, dec))
    print("5 June:", ", ".join(f"{y} {DAYS[swe.day_of_week(swe.julday(y, 6, 5, 12, swe.JUL_CAL))]}" for y in range(1515, 1537)))
