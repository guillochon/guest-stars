"""List the entries that are most worth reading again against their sources, the riskiest first.

An entry scores a point for each of these: a script found another date in a source than ours, and the text of the entry does
not discuss it; no source has a record in data/citations.csv; it rests on one source; its date was converted from an
East Asian or Islamic calendar and no source has confirmed it.

Run:   python research/recheck_list.py            (counts, and the entries with three points or more)
       python research/recheck_list.py --all      (every entry with two points or more)
"""
import collections
import csv
import re
import subprocess
import sys

from egs import DATA, ROOT
from egs.citations import check, load

CONVERTED = {"China", "Korea", "Japan", "Vietnam", "Islamic world", "Arab", "Persia", "Yemen", "Egypt", "Iraq", "Syria"}
NAMES = {"differs": "a source gives another date", "unrecorded": "no source checked", "single": "one source",
         "converted": "converted date not confirmed"}


def main() -> None:
    out = subprocess.run([sys.executable, ROOT / "research/match_citations.py"], capture_output=True, encoding="utf-8", check=True).stdout
    differs = {(p[1], p[2], p[3]): p[0] for p in (l.split(" | ") for l in out.splitlines()) if len(p) == 5}
    table, tally, listed = load(), collections.Counter(), []
    with (DATA / "timeline.csv").open(encoding="utf-8", newline="") as f:
        rows = list(csv.DictReader(f))
    for r in rows:
        cites = [p.strip() for p in r["source"].split(";")]
        levels = [check(r, c, table).get("level", "") for c in cites]
        bad = differs.get((r["year"], r["when"], r["title"]))
        # After 1700 Hasegawa's month is not the month of discovery, so another month there means nothing.
        why = [k for k, on in {
            "differs": bad and int(r["year"]) < 1700 and bad.split(" no")[0].split(",")[0] not in r["detail"] and bad.split()[0] not in r["detail"],
            "unrecorded": not any(levels),
            "single": len(cites) == 1,
            "converted": r["when"] and set(r["cultures"].split("|")) & CONVERTED and not {"matched", "checked"} & set(levels),
        }.items() if on]
        tally.update(why)
        tally[f"{len(why)} points"] += 1
        listed.append((len(why), int(r["year"]), r["when"], r["title"], why, r["source"]))
    print(len(rows), "entries;", ", ".join(f"{NAMES.get(k, k)}: {n}" for k, n in sorted(tally.items())))
    for n, year, when, title, why, source in sorted(listed, key=lambda x: (-x[0], x[1])):
        if n >= (2 if "--all" in sys.argv else 3):
            print(n, year, when, title, ", ".join(NAMES[k] for k in why), source, sep=" | ")


if __name__ == "__main__":
    main()
