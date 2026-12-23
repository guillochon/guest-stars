"""Where each event was seen from, for the world map in the event panel.

- ``data/places.csv`` (culture, from, place, lat, lon) gives every culture a usual place, such as its
  capital, from a given year on. It stands in for observers whose place we do not know.
- ``data/observers.csv`` lists the observers that the text of an event names, one per row, keyed by
  the event's year, when and title. ``cultures`` are those whose usual place the row replaces
  (empty if the observer belongs to none in the event's list). ``certainty`` is ``named`` when the text gives
  the place, ``inferred`` when we worked it out from who the observer was, and ``region`` when only
  the culture is known, in which case the place is the culture's usual one. ``date`` is the observer's
  own first date as the text gives it, and empty when it gives none.
"""
from __future__ import annotations

import csv
import json

from . import DATA

CERTAINTY = ("named", "inferred", "region")


def places() -> dict[str, list[list]]:
    """For each culture its usual places, [from year, place, latitude, longitude], in order of time."""
    out: dict[str, list[list]] = {}
    with (DATA / "places.csv").open(encoding="utf-8", newline="") as f:
        for r in csv.DictReader(f):
            out.setdefault(r["culture"], []).append([int(r["from"]), r["place"], float(r["lat"]), float(r["lon"])])
    return {c: sorted(rows) for c, rows in out.items()}


def usual_place(table: dict[str, list[list]], culture: str, year: int) -> list:
    """The usual place of a culture in a year, as the page's script finds it."""
    return [p for p in table[culture] if p[0] <= year][-1]


def observers() -> dict[tuple[int, str, str], list[dict]]:
    """The rows of data/observers.csv by event: (year, when, title)."""
    out: dict[tuple[int, str, str], list[dict]] = {}
    with (DATA / "observers.csv").open(encoding="utf-8", newline="") as f:
        for r in csv.DictReader(f):
            r["cultures"] = [c for c in r["cultures"].split("|") if c]
            r["lat"], r["lon"] = float(r["lat"]), float(r["lon"])
            out.setdefault((int(r["year"]), r["when"], r["title"]), []).append(r)
    return out


def packed(rows: list[dict]) -> list[list]:
    """An event's observers as the page stores them."""
    return [[r["place"], r["lat"], r["lon"], CERTAINTY.index(r["certainty"]), r["date"], r["observer"], r["cultures"]] for r in rows]


def land() -> str:
    """The coastlines, as an SVG path in tenths of a degree from 180 W, 90 N."""
    return json.loads((DATA / "land.json").read_text(encoding="utf-8"))["path"]
