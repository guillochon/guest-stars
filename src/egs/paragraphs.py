"""Split the long descriptions into paragraphs: a summary, one for each region, and later study.

The text itself stays as data/timeline.csv has it. Each sentence is given to a region by the first
name in it that tells one (``CUES``); a sentence with no such name follows the one before it, so that
"He gives no year" stays with its author. ``data/paragraphs.json`` corrects this by hand, event by
event: ``summary`` is a short opening of our own, drawn from the text, and ``move`` gives the group
of a sentence by its first words. The page gets positions in the text, not a second copy of it.
"""
from __future__ import annotations

import json
import re

from . import DATA

LONG = 1000  # characters; a shorter description stays in one paragraph
FULL = 900   # characters; a longer paragraph is cut again
# The groups, in the order in which they are shown, with their headings.
GROUPS = {"summary": "", "china": "China and Southeast Asia", "korea": "Korea", "japan": "Japan",
          "meso": "Near East, Africa and India", "rome": "Europe", "americas": "The Americas",
          "oceania": "Oceania", "study": "Later study"}

# Names that tell where a report comes from.
CUES = {k: re.compile(r"(?<![\w-])(?:" + v + r")(?![\w-])") for k, v in {
    "summary": r"It was first seen in|Its remnant is",
    "china": r"China|Chinese|Songshi|Songshu|Mingshi|Ming shilu|Jinshu|Jinshi|Liaoshi|Yuanshi|Weishu|Suishu|Hanshu|Hou Hanshu|Xin Tangshu|Jiu Tangshu|"
             r"Jiu Wudaishi|Nan Tangshu|Tang huiyao|Qing|Qingshi gao|Wenxian tongkao|Peking|Shanghai|Changsha|Zhangzhou|Vietnam|Vietnamese|Toan thu|"
             r"Viet su luoc|Dai Nam thuc luc|Manila|Java|Cambodia|Siam|Laos|Mongolia|Makassar",
    "korea": r"Korea|Koreans?|Goryeosa|sillok|Sejong|Silla|Paekche|Samguk sagi|Jeungbo munheon bigo",
    "japan": r"Japan|Japanese|Dai Nihon shiryo|Dainihonshi|Azuma kagami|Kyoto|Nara|Kamakura|Meigetsuki|Nihon shoki|Shoku Nihongi|Ryukyu|Kanda",
    "meso": r"Egypt|Egyptian|Cairo|Iraq|Baghdad|Syria|Syrian|Syriac|Damascus|Yemen|Yemeni|San'a|Persian?|Iranian|Istanbul|Ottoman|Edirne|Mecca|Muslim|Arabic|"
            r"India|Indian|Manipur|Kashmir|Kashmiri|Sanskrit|Mughal|Akbar|Akbarnama|Assam|Goa|Jahangir|Iqbalnama-i|Morocco|Moroccan|Armenian?|Timbuktu|Ethiopia|Cape of Good Hope|"
            r"Ibn(?: \w+| al-[\w']+)?|[Aa]l-[A-Z][\w']+|Al-Trabulsy|Tarikh|Junabadi|Safed|Matthew of Edessa|Kirakos|Samuel of Ani|Stephen of Taron|Arakel|Bar Hebraeus|Agapius|"
            r"Rawd al-qirtas|Modi|Kapoor|Alfi|Herat|Bombay",
    "rome": r"Europe|European|Transylvania|Pomeranian?|Bohemia|Antwerp|Switzerland|Spanish|Winterthur|Roman?|Rome|Ital(?:y|ian)|German[sy]?|France|French|Frankish|England|English|Anglo-Saxon|Irish|Ireland|Annals of (?:Ulster|Clonmacnoise|Loch Cé|Xanten)|"
            r"Byzantine|Constantinople|Greek|Pingré|Tycho|Kepler|Galileo|Russian|Novgorod|Pskov|Hypatian|Laurentian|Gustyn|Nikon|Moscow|Serbian|Skylitzes|Scylitzes|"
            r"Cedrenus|Zonaras|Glycas|Theophanes|Leo the Deacon|Pachymeres|Gregoras|annals of|Paris|London|Athens|Danzig",
    "americas": r"Mexico|America|American|Nahua|Tecamachalco|Codex|Chimalpahin|Maya|Puebla-Tlaxcala|Quebec|Boston|New England|Cuzco|Lima|Peru|Brazil|Hohokam|Mimbres|Chaco|Peñasco Blanco|"
                r"petroglyph|Lakota|Dakota|Kiowa|Blackfoot|Mandan|Hidatsa|Pima|Arizona|Harvard|Creek|Muscogee|Atahualpa|Bolivia",
    "oceania": r"Māori|New Zealand|Australian?|Aboriginal|Ngarrindjeri|Boorong|Polynesians?|Society Islands|Victoria",
    "study": r"[Bb]y our(?: own)? calculation|Our own integration|orbit|sungrazer|Kreutz|Hasegawa and Nakano|Meyer and Kronk|Schaefer|Shipley|Neuhäuser|Hoffmann|Shara|"
             r"Sicoli|[Tt]ree[- ]rings?|ice core|radio telescopes?|companion star|we compute|They compute",
}.items()}
ABBREV = re.compile(r"(?:^|[\s(])(?:al|Mr|Mrs|St|Dr|no|nos|p|pp|vol|ch|b|c|d|Jan|Feb|Mar|Apr|Jun|Jul|Aug|Sep|Sept|Oct|Nov|Dec|[A-Z]|i\.e|e\.g)\.$")


def sentences(text: str) -> list[tuple[int, int]]:
    """Where each sentence of a text starts and ends, leaving abbreviations and initials alone."""
    out, start = [], 0
    for m in re.finditer(r"[.?!][\"')]?(\s+)(?=[\"'(]?[^\W\d_a-z])", text):
        if not ABBREV.search(text[start:m.start() + 1]):
            out.append((start, m.start(1)))
            start = m.end()
    return out + [(start, len(text.rstrip()))]


def arrangements() -> dict[tuple[int, str, str], dict]:
    """data/paragraphs.json by event: (year, when, title)."""
    rows = json.loads((DATA / "paragraphs.json").read_text(encoding="utf-8"))
    return {(r["year"], r["when"], r["title"]): r for r in rows}


def group(sentence: str) -> str:
    """The group whose name comes first in a sentence, or "" if it holds none."""
    hits = [(m.start(), k) for k, cue in CUES.items() if (m := cue.search(sentence))]
    return min(hits)[1] if hits else ""


def paragraphs(text: str, by_hand: dict | None = None) -> list[list]:
    """The paragraphs of a long description, and none for a short one: the number of the group, then
    the start and end in the text of each run of sentences."""
    if len(text) <= LONG:
        return []
    moves, parts, last = (by_hand or {}).get("move", {}), {k: [] for k in GROUPS}, "summary"
    for a, b in sentences(text):
        s = text[a:b]
        moved = next((g for start, g in moves.items() if s.startswith(start)), "")
        own = moved or group(s)
        k = own or last
        parts[k].append((a, b, bool(own)))
        # "It was first seen in Leo." stands alone: what follows it belongs with what came before.
        if k != "summary" or moved:
            last = k
    out = []
    for n, rows in enumerate(parts.values()):
        # A region with much to tell gets more than one paragraph, each starting with a name of its own.
        while rows:
            size, cut = 0, len(rows)
            for i, (a, b, own) in enumerate(rows):
                if own and size > FULL * .6 and sum(d - c for c, d, _ in rows[i:]) > FULL * .4 and sum(d - c for c, d, _ in rows) > FULL:
                    cut = i
                    break
                size += b - a
            runs = []
            for a, b, _ in rows[:cut]:
                if runs and a - runs[-1] == 1:
                    runs[-1] = b
                else:
                    runs += [a, b]
            out.append([n, *runs])
            rows = rows[cut:]
    return out
