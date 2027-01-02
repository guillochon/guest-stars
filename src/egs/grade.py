"""Grade how far each record can be trusted to describe a real event in the sky.

Four grades, from most to least trusted:

- ``confirmed``: independent observers in different regions saw it, or physical evidence
  ties it down (a supernova remnant, a computed return of a periodic comet, a known meteor
  stream, a recovered meteorite, a volcanic layer in the ice).
- ``record``: a dated observation in a contemporary chronicle, diary or catalog.
- ``uncertain``: vague, second-hand or late; a catalog entry with no text; a reading that
  the sources or scholars dispute; an event whose kind is unclear.
- ``story``: legend, oracle, literary portent, later tradition, or a modern proposal that
  an image shows the event.

Rules give a first grade; ``data/grades.csv`` (year, title, grade, reason) overrides it.
"""
from __future__ import annotations

import csv
import re
from pathlib import Path

GRADES = ("confirmed", "record", "uncertain", "story")

LANE = {}
for lane, cs in {
    "near": ["Assyria", "Babylonia", "Hittites", "Judah", "Islamic world", "Syria", "Armenia", "Georgia", "Persia", "Egypt", "India", "Sri Lanka", "West Africa", "South Africa", "East Africa", "Ethiopia"],
    "china": ["China", "Vietnam", "Burma", "Java", "Philippines", "Siam", "Laos", "Cambodia", "Makassar", "Timor", "Moluccas", "Malacca", "Mongolia"], "korea": ["Korea"], "japan": ["Japan", "Ryukyu"],
    "west": ["Greece", "Rome", "Judea", "Byzantium", "Europe", "Ireland", "Iceland", "England", "Francia", "Rus"],
    "oceania": ["Aboriginal Australia", "Boorong", "Ngarrindjeri", "Bindal", "Whadjuk", "Dieri", "Aboriginal Tasmania",
                "Society Islands", "Māori", "Australia"],
}.items():
    for c in cs:
        LANE[c] = lane

STORY = re.compile(
    r"\b(legend|legendary|myth|tradition says|later tradition|oracle|Sibylline|proposal|proposed that|"
    r"pictograph|petroglyph|rock art|painted (?:star|on a cliff)|Mimbres|Star of Bethlehem|omen(?:s)? before|"
    r"prophec|foretold|portents? before the (?:conquest|arrival))", re.I)
STORY_SRC = re.compile(r"\b(Sibylline|Lycosthenes|Garcilaso|Durán|Tezozómoc|Cotterill|Tankersley|HAO n\.d\.|"
                       r"Brandt & Williamson|Barentine|Robbins & Westmoreland|Miller 1955)\b")
VAGUE = re.compile(r"(No description is available|Known only from Pingré|listed by Pingré|"
                   r"Pingré \(p\. \d+\) lists|milk rain|rained milk|blood rain|rained blood|armies? (?:in|fighting in) the sky|"
                   r"battle in the sky|arms seen|fighting in the sky|may have been a halo|probably hail)", re.I)
PHYSICAL_TITLE = re.compile(r"(Halley|Swift.Tuttle|Tempel.Tuttle|Pons.Brooks|Biela|Encke|Leonid|Perseid|Lyrid|"
                            r"Eta Aquariid|Draconid|Geminid|Andromedid|meteorite|Tambora|Laki|Krakatoa|Carrington)", re.I)
PHYSICAL = re.compile(r"(Its remnant is|ice cores?|sulfate layer|magnetic storm|magnetometer)", re.I)
# a firm identification with a periodic comet or meteor stream in the text, not a passing comparison
IDENT = re.compile(r"(?<!not )(?<!thought it )(?<!may be )(?<!probably )(?<!perhaps )(?<!possibly )"
                   r"\b(?:is|was|were|are|return of|passage of|perihelion of|identif\w+ (?:it )?with) "
                   r"(?:comet )?(?:Halley|Swift.Tuttle|Tempel.Tuttle|Pons.Brooks|the Leonid|the Perseid|the Lyrid)", re.I)


def overrides(path: Path) -> dict[tuple[int, str], tuple[str, str]]:
    if not path.exists():
        return {}
    with path.open(encoding="utf-8") as f:
        return {(int(r["year"]), r["title"]): (r["grade"], r["reason"]) for r in csv.DictReader(f)}


def grade(e: dict, over: dict) -> tuple[str, str]:
    """Return (grade, reason) for one timeline row."""
    key = (e["year"], e["title"])
    if key in over:
        return over[key]
    text = f'{e["title"]} {e["detail"]}'
    lanes = {LANE.get(c, "americas") for c in e["cultures"]}
    if PHYSICAL_TITLE.search(e["title"]) or PHYSICAL.search(text) or IDENT.search(e["detail"]):
        return "confirmed", "Physical evidence ties it down: a remnant, a known comet orbit or meteor stream, a meteorite, or a volcanic or magnetic record."
    if len(lanes) > 1 and e["type"] != "uncertain":
        return "confirmed", "Observers in more than one region recorded it independently."
    if e["type"] == "variable":
        return "confirmed", "The star still varies and is studied today, so its changes are physically confirmed."
    if e["year"] >= 1600 and e["type"] in ("comet", "nova", "supernova") and re.search(r"\b(Comet \d{4}|Great comet|telescop|orbit)", text, re.I):
        return "confirmed", "Followed by astronomers whose positions fix an orbit or a light curve."
    # a comet that Hasegawa lists is not a tale because the omen book of Lycosthenes has it too
    source = e["source"].replace("Lycosthenes", "") if "Hasegawa" in e["source"] else e["source"]
    if STORY.search(text) or STORY_SRC.search(source):
        return "story", "A legend, portent story, later tradition or proposed reading of an image, not a dated observation."
    if e["source"].strip() in ("Greg 1860",):  # an old, uncritical compilation with no text of its own
        return "uncertain", "Listed only in Greg's 1860 catalog of fireballs and meteorites, an uncritical compilation."
    if e["type"] == "uncertain" or VAGUE.search(text):
        return "uncertain", "The record is vague, second-hand or without text, or what was seen is disputed."
    return "record", "A dated observation in a contemporary record."
