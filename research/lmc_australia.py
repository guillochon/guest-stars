"""Could the ships off Australia in 1696-97 (De Vlamingh) and 1699 (Dampier), Beauchesne's ships in 1699-1701, Funnell in 1703-06, Feuillée and Cooke in 1708-11, or before them the buccaneers of 1680-81 and Forbin in 1685, have seen the supernova of SNR 0509-67.5?

How high its place in the Large Magellanic Cloud stood on nights when the crews were awake and the sky was fair, how bright the
Moon was, and how bright a supernova of a given age would have been. Dates are Gregorian; Dampier's, Ringrose's and Sharp's are ten days earlier in their books, Funnell's
and Cooke's eleven; Feuillée's and Beauchesne's are the same as in the book.
"""
import math

from lmc_1700 import DUST, MODULUS, PEAK_ABS, SN, altaz, precess, sun_ra

# What, latitude, Gregorian day, hours of local solar time
NIGHTS = [("Ringrose and Sharp: see both Clouds, off Peru (20 and 21 September)", -20.1, (1680, 9, 30), (0, 2, 4)),
          ("Ringrose: measures both Clouds, southern Chile (night to 2 November)", -50.7, (1681, 11, 11), (21, 24, 3)),
          ("Forbin: the White Cloud in telescopes, Atlantic (about this day)", -15, (1685, 4, 20), (19, 20, 21)),
          ("Vlamingh: light wind, sounding all night off Rottnest", -31.7, (1696, 12, 28), (21, 24, 3)),
          ("Vlamingh: 40 men rowing up the Swan River until 2", -31.9, (1697, 1, 10), (21, 24, 2)),
          ("Vlamingh: back on the river before dawn", -31.9, (1697, 1, 12), (2, 3.5)),
          ("Vlamingh: fires along the whole coast after dark", -30.2, (1697, 1, 15), (21, 24, 3)),
          ("Vlamingh: fires on the land, last nights on the coast", -21.5, (1697, 2, 19), (20, 22, 24)),
          ("Dampier: sounding through the night at the Abrolhos (31 July)", -27.6, (1699, 8, 11), (0, 3, 5)),
          ("Dampier: whales around the ship, fair weather (18 August)", -22.4, (1699, 8, 28), (0, 3, 5)),
          ("Dampier: eclipse of the Moon (30 August)", -18.35, (1699, 9, 9), (20, 24, 4)),
          ("Beauchesne's ensign: alarm at midnight, land ahead, very fair", -42.5, (1699, 6, 1), (24, 2, 4)),
          ("Beauchesne's ensign: slept outdoors, left by moonlight, Patagonia", -48.3, (1699, 6, 14), (19, 24, 5)),
          ("Beauchesne's ensign: round Cape Froward before dawn, very fair", -53.9, (1699, 8, 21), (1, 3, 5)),
          ("Beauchesne's ensign: eclipse of the Moon, Copiapó", -27.1, (1700, 3, 5), (0, 2, 3)),
          ("Beauchesne's ensign: fair all night, off Chile", -26.2, (1700, 8, 22), (22, 24, 4)),
          ("Beauchesne's ensign: midnight masses at sea, very fair", -33.8, (1700, 12, 24), (21, 24, 3)),
          ("Beauchesne's ensign: very fair night, South Atlantic", -41, (1701, 1, 30), (21, 24, 3)),
          ("Funnell: 60°51' south, west of Cape Horn (20 January); too light a sky", -60.85, (1704, 1, 31), (22, 24, 3)),
          ("Funnell: at Juan Fernández (10 February)", -33.8, (1704, 2, 21), (20, 22, 24)),
          ("Funnell: chasing a ship until eleven at night (29 February)", -33.8, (1704, 3, 11), (20, 22, 24)),
          ("Funnell: at the Cape of Good Hope", -33.9, (1706, 3, 20), (20, 22, 24)),
          ("Feuillée: both Clouds seen for the first time, at sea", -20.5, (1708, 7, 13), (20, 24, 4, 5)),
          ("Feuillée: Small Cloud measured at Concepción", -36.7, (1709, 2, 13), (20, 22, 24)),
          ("Cooke: sees the Clouds, off northern Chile (26 February)", -20.5, (1709, 3, 9), (19.5, 20, 22)),
          ("Feuillée: Large Cloud, no star in it, Valparaíso", -33.0, (1709, 3, 10), (19.5, 20, 22)),
          ("Cooke: sees the Clouds again, two white and one black (3 March)", -17.2, (1709, 3, 14), (19.5, 20, 22)),
          ("Feuillée: Canopus, both Clouds and the dark patches, Concepción", -36.7, (1710, 2, 22), (20, 22, 24))]
# V magnitude of a normal Type Ia below its peak, by days after the peak (rounded; Leibundgut 1988 template, late fall 1.4 mag per 100 d)
FADE = [(0, 0), (15, .6), (30, 1.4), (60, 2.6), (100, 3.6), (150, 4.5), (200, 5.2), (300, 6.6)]


def jd(y, m, d):
    a = (14 - m) // 12
    yy, mm = y + 4800 - a, m + 12 * a - 3
    return d + (153 * mm + 2) // 5 + 365 * yy + yy // 4 - yy // 100 + yy // 400 - 32045


def moon_phase(day):                  # days since new moon, mean lunation, good to about half a day
    return (jd(*day) - 2451550.1) % 29.530589


def main():
    for what, lat, day, hours in NIGHTS:
        ra, de = precess(*SN, day[0])
        sun = sun_ra(*day)
        alts = ["%g h: %.0f°" % (h, altaz(ra, de, lat, (sun + 15 * (h - 12)) % 360)[0]) for h in hours]
        print(f"{day[0]}-{day[1]:02}-{day[2]:02} {what}; Moon {moon_phase(day):.0f} d old; altitude " + ", ".join(alts))
    peak = PEAK_ABS + MODULUS + DUST
    print("magnitude by days after the peak: " + ", ".join(f"{d}: {peak + f:+.1f}" for d, f in FADE))


if __name__ == "__main__":
    main()
