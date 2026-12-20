"""Cross-match dated passages against what is already known.

Known years come from two places:
  canon   a transient record in one of the treatise chapters from which the
          traditional catalogues were compiled (sources.toml, `canon`);
  modern  data/known_events.csv, entries taken from published catalogues.

A candidate is a dated passage before the cutoff, outside the canon chapters,
whose year has no known event within TOLERANCE years. Candidates are leads for
close reading, not detections.

Writes out/years.csv (every year, with what supports it) and out/candidates.md.
"""
import csv
from collections import defaultdict

from . import CUTOFF_YEAR, DATA, OUT

TOLERANCE = 1                     # years; covers civil-year and calendar offsets
GOOD_CONF = {"explicit", "near"}
CLASS_RANK = ["guest", "bo", "new", "peng", "candle", "long", "hui", "auspicious",
              "day", "big", "named"]


def label(y):
    return f"{-y} BCE" if y < 0 else f"{y} CE"


def usable(r):
    """A hit that plausibly reports an observation in a known year."""
    if not r["year"] or r["conf"] not in GOOD_CONF:
        return False
    if r["cls"] == "day" and r["planet"] == "1":
        return False                                   # Venus or Jupiter by day
    if r["cls"] == "big" and r["meteor"] == "1":
        return False
    if r["cls"] == "named" and r["has_month_day"] == "0":
        return False                                   # star-type lore, not a record
    return True


def run():
    with open(OUT / "passages.csv", encoding="utf-8-sig") as f:
        rows = list(csv.DictReader(f))
    modern = {}
    with open(DATA / "known_events.csv", encoding="utf-8") as f:
        for r in csv.DictReader(f):
            modern[int(r["year"])] = r

    canon_years, std_years, by_year = (defaultdict(list) for _ in range(3))
    for r in rows:
        if not usable(r):
            continue
        y = int(r["year"])
        if y > CUTOFF_YEAR + TOLERANCE:
            continue
        (canon_years if r["canon"] == "1" else
         std_years if r["standard"] == "1" else by_year)[y].append(r)

    def near(y, table):
        return sorted(k for k in table if abs(k - y) <= TOLERANCE)

    years = sorted(set(by_year) | set(canon_years) | set(std_years))
    outside, histories = [], []
    with open(OUT / "years.csv", "w", encoding="utf-8-sig", newline="") as f:
        w = csv.writer(f)
        w.writerow(["year", "label", "canon_hits", "standard_hits", "other_hits",
                    "other_sources", "classes", "known_canon", "known_modern",
                    "status"])
        for y in years:
            others, std = by_year.get(y, []), std_years.get(y, [])
            kc, km = near(y, canon_years), near(y, modern)
            if kc or km:
                status = "known"
            elif near(y, std_years):
                status = "histories"
            else:
                status = "outside"
            if y < CUTOFF_YEAR and status == "outside":
                outside.append(y)
            elif y < CUTOFF_YEAR and status == "histories":
                histories.append(y)
            every = others + std + canon_years.get(y, [])
            w.writerow([
                y, label(y), len(canon_years.get(y, [])), len(std), len(others),
                " ".join(sorted({r["title"] for r in others})),
                " ".join(sorted({r["cls"] for r in every})),
                " ".join(map(str, kc)), " ".join(map(str, km)), status])

    def passages(y):
        return by_year.get(y, []) + std_years.get(y, [])

    def score(y):
        rs = passages(y)
        best = min(CLASS_RANK.index(r["cls"]) for r in rs)
        sure = any(r["era_ambiguous"] == "0" and r["conf"] == "explicit"
                   and r["has_month_day"] == "1" and r["omen"] == "0" for r in rs)
        return (not sure, best, -len({r["source"] for r in rs}), y)

    def write(f, ys):
        for y in sorted(ys, key=score):
            f.write(f"\n### {label(y)}\n\n")
            seen = set()
            for r in sorted(passages(y),
                            key=lambda r: (CLASS_RANK.index(r["cls"]), r["source"])):
                key = (r["file"], r["cls"])     # one passage per chapter and class
                if key in seen:
                    continue
                seen.add(key)
                flags = [k for k in ("in_commentary", "era_ambiguous", "omen",
                                     "meteor", "planet") if r[k] == "1"]
                if r["has_month_day"] == "0":
                    flags.append("no_month_day")
                alts = f", or {r['year_alts']}" if r["year_alts"] else ""
                f.write(f"- **{r['term']}** ({r['cls']}), {r['title']} "
                        f"`{r['file']}` {r['section'][:24]}; {r['era']}{r['n']}年, "
                        f"{r['conf']}{alts}"
                        + (f"; flags: {', '.join(flags)}" if flags else "")
                        + f"\n  > {r['context']}\n")

    with open(OUT / "candidates.md", "w", encoding="utf-8", newline="\n") as f:
        f.write("# Candidate years\n\n"
                f"Years before {CUTOFF_YEAR} CE with a dated transient-star passage "
                f"and no known event within {TOLERANCE} year. Known means a record "
                "in a treatise chapter (sources.toml, `canon`) or an entry in "
                "data/known_events.csv. Every entry needs a close reading: the date "
                "is assigned by rule, and the term may be a comet, a planet, a "
                "meteor or omen lore.\n\n"
                f"From {len(rows)} passages in the corpus.\n\n"
                f"## A. Outside the standard histories ({len(outside)} years)\n\n"
                "No record in the Shiji, Hanshu, Hou Hanshu or the Chunqiu classics "
                "within the tolerance. These are the leads worth the most.\n")
        write(f, outside)
        f.write(f"\n## B. In the standard histories, outside the treatises "
                f"({len(histories)} years)\n\n"
                "Recorded in an annal or biography. The modern catalogues read "
                "these chapters, so most of these are probably catalogued; check "
                "against Ho (1962) and Xu, Pankenier & Jiang (2000).\n")
        write(f, histories)
    print(f"{len(years)} years with usable passages; candidates: {len(outside)} "
          f"outside the standard histories, {len(histories)} in them "
          "-> out/candidates.md, out/years.csv")
