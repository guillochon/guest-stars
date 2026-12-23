"""Date of the Venur (Enuru) Bahubali inscription: Saka 1525 expired, Sobhakrit, Phalguna bright 10, Thursday, Moon in Pushya.
Needs pyswisseph (Moshier ephemeris, no data files). Which Thursday fits, and is it before the supernova of 9 October 1604?"""
import swisseph as swe
DAYS = "Mon Tue Wed Thu Fri Sat Sun".split()
NAK = "Asvini Bharani Krttika Rohini Mrgasira Ardra Punarvasu Pushya Aslesha Magha P.Phalguni U.Phalguni Hasta Citra Svati Visakha Anuradha Jyestha Mula P.Asadha U.Asadha Sravana Dhanistha Satabhisaj P.Bhadrapada U.Bhadrapada Revati".split()
swe.set_sid_mode(swe.SIDM_LAHIRI)
def pos(J, b): return swe.calc_ut(J, b, swe.FLG_MOSEPH | swe.FLG_SIDEREAL)[0][0]
def show(J, note=""):
    s, m = pos(J, swe.SUN), pos(J, swe.MOON); t = (m - s) % 360 / 12
    g, j = swe.revjul(J, swe.GREG_CAL)[:3], swe.revjul(J, swe.JUL_CAL)[:3]
    print("Gregorian %d-%02d-%02d (Julian %d-%02d-%02d) %s  tithi %4.1f  Moon %-12s Sun sidereal %5.1f %s" % (*g, *j, DAYS[swe.day_of_week(J)], t + 1, NAK[int(m / (360 / 27))], s, note))
print("Thursdays with the 10th bright tithi running at 07:00 local, February to April, 1603-1606:")
for y in (1603, 1604, 1605, 1606):
    J = swe.julday(y, 2, 1, 2.0, swe.GREG_CAL)   # 02 UT, about 07 local
    for k in range(89):
        t = (pos(J + k, swe.MOON) - pos(J + k, swe.SUN)) % 360 / 12
        if DAYS[swe.day_of_week(J + k)] == "Thu" and 8.7 <= t < 10.3: show(J + k)
print("Shylaja's date, in both calendars:")
show(swe.julday(1605, 3, 17, 2.0, swe.GREG_CAL)); show(swe.julday(1605, 3, 17, 2.0, swe.JUL_CAL))
