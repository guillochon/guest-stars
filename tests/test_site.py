"""The register on the page and the downloadable CSV must hold the same records."""

import csv
import json
import re

from egs.timeline import CSV_FIELDS, OPEN, TYPE_LABEL, build, unpack


def test_csv_matches_register():
    page_path = build()
    page = page_path.read_text(encoding="utf-8")
    events = unpack(json.loads(re.search(r'<script type="application/json" id="data">(.*?)</script>', page, re.S).group(1)))
    records = [e for e in events if not e.get("computed")]
    with (page_path.parent / "guest-stars.csv").open(encoding="utf-8", newline="") as f:
        reader = csv.DictReader(f)
        assert reader.fieldnames == CSV_FIELDS
        rows = list(reader)
    assert len(rows) == len(records)
    for e, r in zip(records, rows):
        # These are the fields the register shows: year, type, event and name, cultures, and the linked sources.
        assert r["year"] == str(e["year"]) and r["year_label"] == e["year_label"]
        assert r["type"] == e["type"] and r["type_label"] == e["type_label"] == TYPE_LABEL[e["type"]]
        assert (r["event"], r["common_name"], r["date"]) == (e["title"], e["name"], e["when"])
        assert r["recorded_in"].split("; ") == e["cultures"]
        assert r["sources"] == "; ".join(c["text"] for c in e["cites"])
        assert r["source_urls"].split(" ; ") == [c["url"] for c in e["cites"]]
        # Every source is linked: add a pattern to CITATIONS in src/egs/timeline.py for a new one.
        assert all(c["url"].startswith("http") for c in e["cites"]), (e["year"], e["title"], e["source"])
        assert (r["trust"], r["description"]) == (e["grade"], e["detail"])
        assert r["source_pages"].split(" ; ") == [c.get("where", "") for c in e["cites"]]
        assert r["source_checks"].split(" ; ") == [c.get("level", "") for c in e["cites"]]
    # No two date ranges of computed markers overlap on a track.
    spans = sorted((e["track"], e["lo"], e["lo"] + OPEN if e["hi"] is None else e["hi"])
                   for e in events if e.get("computed") and e.get("lo") is not None)
    assert all(a[0] != b[0] or a[2] < b[1] for a, b in zip(spans, spans[1:]))
    # The page takes its type names, lanes and regions from the same Python definitions.
    assert "const TYPES = " + json.dumps(TYPE_LABEL) + ";" in page
    assert "__" + "LANES__" not in page and "__" + "REGIONS__" not in page


def test_tcrb_projection():
    """T CrB's projected eruptions fill the 1217-1787 gap, and before 1217 their ranges widen until one is wider than a cycle."""
    from egs.timeline import TCRB_START, fits, tcrb_projection
    p = tcrb_projection()
    before = [(t, s) for t, s in p if t < 1217]
    assert all(a[1] > b[1] > 0 for a, b in zip(before, before[1:])) and all(2 * s < 81 for _, s in p)
    gaps = [b - a for (a, _), (b, _) in zip(p, p[1:])]
    assert all(80 < g < 82 for g in gaps if g < 100)  # one cycle apart, except across 1217
    assert TCRB_START <= p[0][0] < TCRB_START + 82 and round(p[-1][0]) == 1706
    assert fits([(100, 0), (80, 5), (60, 9), (40, 11), (20, 3)]) == [(80, 5), (60, 9)]  # the first range that is too wide ends the list


def test_requests_are_still_wanted():
    """The page asks only for works still on the wanted list: when one is read, drop it from both."""
    from egs import DATA, ROOT
    from egs.timeline import requests_html
    wanted = " ".join((ROOT / "research" / "sources_wanted.md").read_text(encoding="utf-8").split())
    with (DATA / "requests.csv").open(encoding="utf-8", newline="") as f:
        rows = list(csv.DictReader(f))
    for r in rows:
        assert None not in r and None not in r.values(), r
        assert r["kind"] in ("article", "book") and r["title"] and r["need"], r
        assert r["key"].replace("**", "") in wanted.replace("**", ""), f"{r['key']} is not in sources_wanted.md"
        assert not r["url"] or r["url"].startswith("https://"), r
    assert requests_html().count("<li>") == len(rows)


def test_every_culture_has_a_place():
    """The world map needs a usual place for each culture: add one to data/places.csv for a new culture."""
    from egs import DATA
    from egs.places import places, usual_place
    table = places()
    for rows in table.values():
        assert all(place and -90 <= lat <= 90 and -180 <= lon <= 180 for _, place, lat, lon in rows), rows
        assert len({r[0] for r in rows}) == len(rows), rows
    with (DATA / "timeline.csv").open(encoding="utf-8", newline="") as f:
        for r in csv.DictReader(f):
            for c in r["cultures"].split("|"):
                assert c in table, f"{c} ({r['year']}, {r['title']}) has no place in data/places.csv"
                assert table[c][0][0] <= int(r["year"]), f"{c} has no place as early as {r['year']}"
                usual_place(table, c, int(r["year"]))


def test_observers_match_events():
    """Each row of data/observers.csv names one event and a valid place, and a region's row its usual place."""
    from egs import DATA
    from egs.places import CERTAINTY, observers, places, usual_place
    table = places()
    with (DATA / "timeline.csv").open(encoding="utf-8", newline="") as f:
        events = {}
        for r in csv.DictReader(f):
            events.setdefault((int(r["year"]), r["when"], r["title"]), []).append(r["cultures"].split("|"))
    for key, rows in observers().items():
        assert len(events.get(key, [])) == 1, f"observers.csv: {key} matches {len(events.get(key, []))} events"
        for r in rows:
            assert None not in r and None not in r.values(), r
            assert r["place"] and r["observer"] and r["certainty"] in CERTAINTY, r
            assert -90 <= r["lat"] <= 90 and -180 <= r["lon"] <= 180, r
            assert set(r["cultures"]) <= set(events[key][0]), r
            if r["certainty"] == "region":
                assert [r["place"], r["lat"], r["lon"]] == usual_place(table, r["cultures"][0], key[0])[1:], r
        spots = [(r["lat"], r["lon"]) for r in rows]
        assert len(set(spots)) == len(spots), f"{key}: two rows at one place; the map shows one date a place"


def test_paragraphs_keep_the_text():
    """The paragraphs of a long description hold each of its sentences once, and the hand corrections still fit."""
    from egs import DATA
    from egs.paragraphs import GROUPS, LONG, arrangements, paragraphs, sentences
    by_hand = arrangements()
    with (DATA / "timeline.csv").open(encoding="utf-8", newline="") as f:
        for r in csv.DictReader(f):
            text, hand = r["detail"], by_hand.pop((int(r["year"]), r["when"], r["title"]), {})
            assert max(map(ord, text), default=0) < 0x10000, r["title"]  # the page counts UTF-16 units
            starts = [text[a:b] for a, b in sentences(text)]
            for start, group in hand.get("move", {}).items():
                assert group in GROUPS and sum(s.startswith(start) for s in starts) == 1, (
                    f"paragraphs.json, {r['year']} {r['title']}: {start!r} should start one sentence")
            paras = paragraphs(text, hand)
            assert bool(paras) == (len(text) > LONG)
            if paras:
                runs = sorted(tuple(ends[i:i + 2]) for _, *ends in paras for i in range(0, len(ends), 2))
                assert " ".join(text[a:b] for a, b in runs) == " ".join(text.split()) or [w for a, b in runs for w in text[a:b].split()] == text.split()
    assert not by_hand, f"paragraphs.json entries that match no event: {list(by_hand)}"


def test_excerpts_are_shown_as_the_rules_say():
    """data/excerpts/README.md: a picture or the reason why there is none, and the source of each translation."""
    from egs import OUT
    from egs.excerpts import century, main, rows
    images = OUT / "timeline" / "excerpts"
    assert not {p.stem for p in images.glob("*.webp")} - {r.get("image") for r in rows()}, "images that no excerpt uses"
    assert not main(sorted({r["file"] for r in rows()})), "see the list above"
    assert [century(y) for y in (-134, -100, 1, 100, 101, 1572)] == ["bce2", "bce1", "ce1", "ce1", "ce2", "ce16"]


def test_collage_shows_every_excerpt():
    """collage.html holds each excerpt once, with the size of its picture, and finds its words in the files beside it."""
    from egs import OUT
    from egs.excerpts import rows
    dest = OUT / "timeline"
    page = (dest / "collage.html").read_text(encoding="utf-8")
    assert 'href="collage.html"' in (dest / "index.html").read_text(encoding="utf-8")
    assert not re.search(r"__[A-Z_]+__", page), "a placeholder was not filled in"
    tiles, sizes, files = [], [], {}
    for year, when, title, kind, name, _, _, small in json.loads(re.search(r'<script type="application/json" id="data">(.*?)</script>', page, re.S).group(1)):
        if name not in files:
            files[name] = json.loads((dest / "excerpts" / f"{name}.json").read_text(encoding="utf-8"))
        words = files[name][f"{year}|{when}|{title}"]
        assert kind in TYPE_LABEL and len(words) == len(small)
        for s, r in zip(small, words):
            assert s[0] == r["short"] and (s[1:3] + s[5:6] == [r["w"], r["h"], r["image"]] if r.get("image") else len(s) == 3 and s[1])
            tiles.append((year, when, title, r["short"], r.get("image")))
            sizes.append((r["image"], s[6]) if r.get("image") else None)
    assert sorted(tiles, key=str) == sorted(((r["year"], r["when"], r["title"], r["short"], r.get("image")) for r in rows()), key=str)
    # The pictures come in few files, since the host refuses a reader who asks for thousands. Each cut is one whole picture.
    packs = json.loads(re.search(r"const PACKS = (.*?);", page).group(1))
    assert len(packs) < 200 and sum(n for _, n in packs) == len(tiles)
    assert {name for name, _ in packs} == {p.stem for p in (dest / "packs").glob("*.bin")}
    todo = iter(sizes)
    for name, n in packs:
        body, at = (dest / "packs" / f"{name}.bin").read_bytes(), 0
        for image, size in filter(None, [next(todo) for _ in range(n)]):
            assert body[at:at + size] == (dest / "excerpts" / f"{image}.webp").read_bytes(), image
            at += size
        assert at == len(body)


def test_light_curves():
    """data/lightcurves.json: each point is whole, belongs to its event and has a linked source; build() checks the places."""
    from egs.lightcurves import check, day, rows
    from egs.timeline import cite
    assert (day(1582, 10, 15) - day(1582, 10, 4), day(2000, 1, 1)) == (1, 2451545)
    for r in rows():
        for p in r["points"]:
            assert not check(p), (r["title"], p, check(p))
            assert all(c["url"].startswith("https://") for c in cite(p.get("source", ""))), p
