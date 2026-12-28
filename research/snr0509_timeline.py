"""Timeline plot: when did the supernova of SNR 0509-67.5 appear, and who could have seen it?

Published ages are turned into years by counting back from the date of the images they rest on (IMAGES below, our choice:
the papers give ages, not years). Writes research/snr0509_timeline.png. See findings 260, 262 and 263.
"""
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch

INK, SOFT, GRID, SURFACE = "#191919", "#666666", "#e7e7e7", "#ffffff"
BLUE, ORANGE, GRAY = "#257de0", "#f47230", "#898781"
LO, HI = 1580, 1760
# label, note, year of the images, best ages, youngest and oldest age, strongly disfavored by its authors
AGES = [
    ("Light echoes", "Rest et al. 2005: 400 ± 120 years", 2004, [400], 280, 520, False),
    ("X-ray spectrum and shock speed", "Badenes et al. 2008: 400; the speed alone allows 250 to 600", 2000, [400], 250, 600, False),
    ("Shock speed, model library", "Kosenko et al. 2014: 360 ± 50", 2007, [360], 310, 410, False),
    ("Hubble images 1 year apart", "Hovey et al. 2015: 310 ± 40", 2007, [310], 270, 350, False),
    ("Hubble images 10 years apart", "Arunachalam et al. 2022: 316; 303 to 330 with energy and mass", 2011.8, [315.5], 303, 330, False),
    ("   with the inner shock added", "same paper: 317 ± 13 or 330 ± 17", 2011.8, [317.2, 329.7], 304.2, 347, False),
    ("   with strongly squeezed gas", "same paper: 289 ± 9 or 294 ± 11; strongly disfavored there", 2011.8, [288.7, 293.8], 279.8, 304.4, True),
]
BEST = (2011.8 - 330, 2011.8 - 303)


def bar(ax, a, b, y, color, fill=True, h=.3):
    a, b = max(a, LO), min(b, HI)
    ax.add_patch(FancyBboxPatch((a, y - h / 2), b - a, h, boxstyle="round,pad=0,rounding_size=.12", mutation_aspect=.1, lw=1.5,
                                fc=color if fill else "none", ec=color if not fill else "none", alpha=.45 if fill else 1, zorder=3))


def label(ax, y, title, note):
    ax.text(-.012, y - .13, title.strip(), transform=ax.get_yaxis_transform(), ha="right", va="center", fontsize=11.5, color=INK)
    ax.text(-.012, y + .2, note, transform=ax.get_yaxis_transform(), ha="right", va="center", fontsize=9, color=SOFT)


def dot(ax, x, y, color, marker="o", s=85, hollow=False):
    ax.scatter([x], [y], s=s, marker=marker, fc=SURFACE if hollow else color, ec=color if hollow else SURFACE, lw=1.8, zorder=5)


def say(ax, x, y, text, ha="left", **kw):
    ax.text(x, y, text, ha=ha, va="center", fontsize=9.5, color=INK, zorder=6, **kw)


def main():
    plt.rcParams["font.family"] = ["Segoe UI", "DejaVu Sans"]
    fig, (a, b) = plt.subplots(2, 1, figsize=(15, 11), sharex=True, facecolor=SURFACE, gridspec_kw={"height_ratios": [7, 6.2], "hspace": .16})
    fig.subplots_adjust(left=.33, right=.975, top=.885, bottom=.105)
    for ax, n, title in ((a, 7, "When it appeared, by published age"), (b, 6, "Who was watching, and what they recorded")):
        ax.set(xlim=(LO, HI), ylim=(n - .45, -.6), yticks=[], facecolor=SURFACE)
        ax.set_title(title, loc="left", fontsize=13, fontweight="bold", color=INK, pad=8)
        ax.axvspan(*BEST, color=BLUE, alpha=.08, lw=0, zorder=0)
        ax.grid(axis="x", color=GRID, lw=.8)
        ax.set_axisbelow(True)
        for s in ax.spines.values():
            s.set_visible(False)
        ax.tick_params(axis="x", length=0, labelsize=11, labelcolor=SOFT, labelbottom=True)
    a.set_xticks(range(1580, 1761, 20))

    for y, (title, note, year, best, young, old, bad) in enumerate(AGES):
        first, last = year - old, year - young
        label(a, y, title, note)
        bar(a, first, last, y, GRAY if bad else BLUE, fill=not bad)
        for age in best:
            dot(a, year - age, y, GRAY if bad else BLUE, hollow=bad)
        if first < LO:
            a.scatter([LO + 1.6], [y], marker="<", s=75, color=INK, zorder=6)
            say(a, LO + 1, y + .33, f"from about {round(first, -1):.0f}")
        ends = ["center"] if len(best) == 1 else ["left", "right"]
        for age, ha in zip(best, ends):
            say(a, year - age + {"left": -1.5, "right": 1.5, "center": 0}[ha], y - .31, f"{year - age:.0f}", ha=ha)
    say(a, sum(BEST) / 2, -.45, "best range, about 1682–1709", ha="center")

    label(b, 0, "Extra star in Noël's catalog", "1.2° from the place, magnitude 6; not in the first list, of 1692")
    bar(b, 1702, 1708.6, 0, ORANGE, fill=False)
    dot(b, 1707.8, 0, ORANGE, "D", 95)
    say(b, 1710, 0, "POSSIBLE BUT UNLIKELY: probably\nrecorded in 1707 or 1708; no date given")
    label(b, 1, "Halley on St Helena", "lists Theta Doradus, 0.6° away, and nothing else so close")
    dot(b, 1677.6, 1, INK, "X", 105)
    say(b, 1674.5, 1, "NOT LISTED, 1677–78", ha="right")
    label(b, 2, "Feuillée at Valparaíso", "a general remark: no star in the Large Cloud, by eye or telescope")
    dot(b, 1709.19, 2, INK, "X", 105)
    say(b, 1712.5, 2, "NO STAR MENTIONED, 1709")
    label(b, 3, "De Houtman's star catalog", "nearest star 4.8° away; published 1603")
    dot(b, 1603, 3, INK, "X", 105)
    say(b, 1606.5, 3, "NOT LISTED, 1603")
    label(b, 4, "Dutch East India Company papers", "Cape journals and letters, and the company archive; machine-read text")
    bar(b, 1662, 1732, 4, GRAY)
    say(b, 1697, 4, "searched, with gaps, 1662–1732: no new star found", ha="center")
    label(b, 5, "Other southern sightings", "the light moved, or was in another part of the sky")
    for x, t, dx, ha in ((1603.3, "Manila 1603", 3, "left"), (1670.8, "Hue 1670", -3, "right"), (1681.7, "Callao 1681", -1, "right"),
                         (1682.9, "Kupang 1682", 1, "left"), (1700.6, "Cuzco 1700", 3, "left")):
        dot(b, x, 5, GRAY, hollow=True, s=70)
        say(b, x + dx, 5 + (.32 if "168" in t else 0), t, ha=ha)
    fig.text(.012, .965, "The supernova of SNR 0509-67.5: published dates and possible sightings", fontsize=18, fontweight="bold", color=INK)
    fig.text(.012, .935, "Years are when the light reached Earth. Dots: best values. Bars: quoted errors or allowed ranges. "
             "Diamond: possible sighting. Crosses: no such star in the record. Open circles: ruled out.", fontsize=10.5, color=SOFT)
    fig.text(.012, .022, "Years are our conversion: the date of the images minus the published age, so they can be off by a few years. Halley's list, if complete,\n"
             "rules out only about the half year before it (our estimate). Feuillée's remark sets no firm limit. Not drawn: Guest et al. 2022, X-ray expansion, less than\nabout 600 years; "
             "the light echoes would give about 250 years if the dust is tilted by 60°.", fontsize=9.5, color=SOFT, linespacing=1.5)
    fig.savefig(Path(__file__).with_suffix(".png"), dpi=140, facecolor=SURFACE)


if __name__ == "__main__":
    main()
