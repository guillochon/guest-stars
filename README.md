# guest-stars

Searches early Chinese texts for records of transient stars dated before 185 CE
(SN 185) that are missing from the published catalogues.

The output is a list of leads for close reading. Nothing here is a detection.

## Run

```
uv venv
uv pip install -e ".[dev]"
.venv/Scripts/python -m egs.cli all      # fetch, extract, match
.venv/Scripts/python -m pytest -q
```

`egs fetch` clones 34 texts from Kanripo (about 190 MB) into `corpus/`.
`egs extract` and `egs match` take under a minute. The process lowers its own
priority.

## Steps

| Step | Module | Does | Writes |
|---|---|---|---|
| fetch | `fetch.py` | clones the texts in `sources.toml` | `corpus/` |
| extract | `parse.py`, `extract.py` | finds every transient-star term, assigns a year, sets flags | `out/passages.csv` |
| match | `match.py` | compares dated passages with known events | `out/years.csv`, `out/candidates.md` |

**Terms.** 客星, 星孛, 彗星, 長星, 蓬星, 燭星, 星晝見, 有星出, 大星, 景星 and
related forms; the list is `TERMS` in `extract.py`.

**Dating.** A scan of the main text tracks the current reign or era and year:
`元光元年`, `孝文後二年`, `昭公十七年`, the change formula `改元為建武`, and bare
year markers such as `二年春` inside an annal. `conf` says how the year was
obtained: `explicit` (a full date within 80 characters), `near` (within 400),
`far`, or empty. Era names come from `data/eras.csv`, built from the
zh.wikipedia era list by `egs build-eras`. Years BCE are negative with no year
zero.

**Known events.** Two sources:

- records in the treatise chapters named by `canon` in `sources.toml` (Shiji
  天官書, the 天文志 and 五行志 of the two Han histories, Wenxian tongkao 象緯考);
- `data/known_events.csv`, entries from published catalogues.

**Candidates.** A year before 185 CE with a usable passage and no known event
within one year. `candidates.md` has two tiers: A, no record anywhere in the
standard histories; B, a record in an annal or biography of a standard history
but not in a treatise.

## Limits

- `data/known_events.csv` holds 36 events: guest stars from Hoffmann, Vogt &
  Protte (2020), Stephenson & Green (2009) and Yau (1988), and the Chinese
  comets to 147 BCE from the public sample of Kronk's *Cometography*, which
  cites Ho (1962). After 147 BCE, and for guest stars
  throughout, it is incomplete. Ho (1962) and Xu, Pankenier & Jiang (2000) are
  the full catalogues and are not machine-readable; tier B must be checked
  against them by hand, and the file extended as that is done.
- Dates are assigned by rule and fail in known ways: an era carried too far
  through an annal, an era name reused by a later dynasty (`era_ambiguous`,
  with the alternatives in `year_alts`), a date that belongs to a neighbouring
  quotation. Read the passage before trusting the year.
- A term match is not an observation. Essays, memorials and omen lore use the
  same words; the `omen`, `planet`, `meteor` and `has_month_day` flags help but
  do not decide.
- 3334 of 5928 passages have no trusted year and never reach the matching
  step. They are in `passages.csv` with `conf` empty or `far`. Most are omen
  lore in the Kaiyuan zhanjing; 267 carry a month or day and no omen wording.
- Excavated manuscripts (Mawangdui, Juyan, Dunhuang, the Tsinghua slips) are
  not in Kanripo and are not searched.
- The Siku editions in Kanripo have copying errors and no punctuation.

## Other branches

Each of these is a separate command with its own output; none feeds the
matching step.

| Command | Source | Output |
|---|---|---|
| `egs assyrian` | State Archives of Assyria 8 and 10 on Oracc: 955 reports and letters, about 680 to 650 BCE | `out/assyrian.csv`, `.md` |
| `egs diaries` | Babylonian Astronomical Diaries and related texts on Oracc (ADART 1-3, 5, 6): 692 tablets | `out/diaries.csv`, `.md` |
| `egs roman` | Julius Obsequens, *Liber prodigiorum*: 72 consular years, 190 to 11 BCE | `out/roman.csv` |
| `egs timeline` | `data/timeline.csv`, the hand-checked event table | `out/timeline/index.html` |
| `egs infographic` | the page, which it rebuilds first | `social/infographic.png`, `.txt` |

`egs timeline` also writes `out/timeline/collage.html` (`src/egs/collage.py`), which shows every excerpt of
`data/excerpts/` in one wall of pictures without gaps, in order of date, with the details of the selected one beside it.

The timeline is published to GitHub Pages by `.github/workflows/pages.yml` on
every push to `main`. Each citation in its source column links to the cited
work; the patterns are `CITATIONS` in `src/egs/timeline.py`, and `egs timeline`
prints any citation that matches none of them.

`data/citations.csv` records how the citations have been checked: the text that was used, the page, and the level
(`matched`: a script matched the date; `used`: the source was read for the entry; `checked`: the finished entry was read
against the source). A modern catalog of old records needs no row: its level is `trusted`, and it counts as checked. An AI model did the reading. After an edit to an entry's date, title or description, `matched` no longer
counts and `checked` counts as `used`. `research/ho1962_check.py` and `research/match_citations.py` match the numbered
catalogs (both need `bibctl`), and `research/match_histories.py` matches the Chinese dynastic histories by the day.
`research/recheck_list.py` ranks the entries by how much a new reading of their sources would add. When you write or change an entry, record its sources with `egs.citations.record`.

`egs infographic` draws the numbers of the catalog as one picture for a post on X (2160 by 2700 pixels), with
its alt text in the `.txt` file. Run it again whenever the catalog has grown. It needs Chrome or Chromium, and
a network connection for the fonts. `social/` is not in git. The count of new findings comes from the grades in
`FINDINGS.md`; the few that the picture names are in `data/highlights.csv`.

The Oracc texts are lemmatised JSON with no running translation, so
`src/egs/oracc.py` searches by Akkadian citation form (comet, meteor, flash,
torch, glow) and prints a word-by-word gloss. A second net tries sign
spellings on every word, so that a broken or unlemmatised word is still found.
The `.md` report adds the English translation from each tablet's Oracc page.
A line that opens with the sign for "if" is flagged `omen`.

The early chapters of the Samguk sagi (1, 2, 13-16, 23) were fetched from
Chinese Wikisource into `corpus/samguk/` and read by hand; there is no command
for them.

## State (2026-12-20)

100 Chinese sources, 8202 passages, 193 years with a usable passage; 46 tier A
and 31 tier B candidate years. All of tier A has been read. The 66 sources
added on 2026-12-20 gave 37 new candidate years and no new event: nearly all
are misdated, because a regnal year of a ruler the dater does not know (Qin
Zhaoxiang, the Zhou kings) is attached to the nearest Lu duke. Tier B has
been checked against Ho (1962): each candidate after 250 BCE is a known comet,
a record misdated by our year mapping, or a passage of rhetoric.

One lead stands: the comet of 210 BCE; see `research/closed_leads.md`. The Assyrian,
Babylonian and Roman branches gave no new event.

`data/timeline.csv` holds about 5,000 events up to 1900, firmly dated from 687 BCE, and
`out/timeline/index.html` draws them as the page "Guest stars". The 216 events
before 186 CE were checked one by one (Han treatises, Yau's aurorae, the Greek
and Latin records in `research/greco_roman.md`, and Ho 1962, Hasegawa 1980,
Ramsey 2007 and Stothers 1979). From 186 to 1900 the rows come from catalogs,
one row per catalog entry:
- comets, guest stars and novae: Hasegawa (1980) Table I, with Ho (1962) for
  the Chinese, Korean and Japanese texts to 1600, Yau (1988) App. III,
  Stephenson & Green (2009), Barrett (1978) and Ramsey (2007);
- East Asian aurorae to 1770: Yau (1988) App. V;
- meteors and other events: Imoto & Hasegawa (1958), Rada & Stephenson (1992),
  Cook (1999), Dall'Olmo (1978), Yau et al. (1994), and papers on single
  aurorae, dust veils and novae.
- sunspots seen by eye: Yau & Stephenson (1988), Simpson (2020) and, after 1610 in the West, Vaquero & Vázquez (2009);
  `research/sunspots_auroras.py` compares them with the aurorae,
  `research/glows_two_continents.py` compares the aurorae of East Asia with those of the West,
  `research/hven_aurorae.py` tests the aurora nights of Tycho Brahe's weather diary,
  `research/comet_1585.py` places the comet of 1585 on the night his student first saw it,
  `research/planets_named.py` finds the planets behind the "new star" of 1136 at Prague,
  `research/day_stars.py` does the same for unnamed stars seen by day,
  `research/ephemeris.py` checks every planet position in `FINDINGS.md` with the Swiss Ephemeris,
  `research/fire_vapors.py` tests whether the "vapors like fire" of the Joseon annals were spring fires,
  `research/fire_vapors_dry.py` whether dry days came before them,
  `research/periodic_comets.py` takes four periodic comets back to 100 CE and compares them with the register,
  `research/comet_periods.py` looks for unidentified comets that could be one comet coming back,
  and `research/solar_cycles_bce.py` and `research/solar_cycles_medieval.py` test
  the records against the 11-year cycle in tree rings;
- medieval European meteors: Martínez Usó & Marco Castillo (2017), who correct
  Dall'Olmo's dates;
- meteorite falls and fireballs of 1719-1899: Bigot de Morogues (1812), Kirkwood (1867), Phipson (1867),
  Flight (1887) and Farrington (1915), a selection of falls with a good account;
- aurorae of 1720-1882 over Europe: Angot (1897), only nights seen very widely or far south, dated from the page images;
  `research/rio_aurorae.py` compares his list with the aurorae noted at Rio de Janeiro.

`research/closed_leads.md` lists the catalog errors corrected along the way. `FINDINGS.md` tracks the results that are our own:
records we linked to one another, dates we corrected, and tests we ran.

Arcs join the returns of six periodic comets: Halley from 1404 BCE, Swift-Tuttle
from 1497 BCE, Tempel-Tuttle from 868, Pons-Brooks from 33, Ikeya-Zhang and
C/1743 X1 (the lists are in `src/egs/timeline.py`, each with its source). The
previous visits of great comets (`data/visits.json`) are integrated by
`research/previous_visits.py`, and `research/halley_visibility.py` works out how
well each early return of Halley could be seen. `research/planet_gatherings.py`
computes the gatherings of the five planets. Five young meteorite craters
(`CRATERS` in `src/egs/timeline.py`) have a bar over the range of their dates. A return with no record is a faint
marker in the band of unrecorded events, and a dotted line ties it to any
record close to its date. Events with a named asterism or constellation have a
small sky map: the positions are in `ASTERISMS` and `CONSTELLATIONS`; the stars
and constellation lines in `data/sky.json` come from d3-celestial (Olaf Frohn,
BSD-3-Clause), after the Yale Bright Star Catalog.

Below the sky map, every recorded event has a world map of its observers, each
with a date. `data/observers.csv` lists the observers that the text names, with
place, coordinates and date, for the supernovae, the novae and the
best-recorded comets. Every other culture in an event's list stands at its
usual place for that year, from `data/places.csv`, as a hollow marker with the
event's own date in italics. A new culture needs a row in `data/places.csv`;
an event that is renamed or redated needs the same change in
`data/observers.csv` (`tests/test_site.py` checks both; see `src/egs/places.py`
for the columns). The coastlines in `data/land.json` are Natural Earth's 1:110m
land (public domain), simplified by `research/coastlines.py`.

Descriptions longer than 1,000 characters are shown as a summary followed by a paragraph for each region
(`src/egs/paragraphs.py`). The summaries, and corrections to the sorting of the sentences, are in
`data/paragraphs.json`; a test fails when a correction no longer matches the text.

`data/lightcurves.json` holds the light curves of the supernovae: brightness, date, observer and source of each
point, and the marker on the world map that it belongs to (see `src/egs/lightcurves.py`).

The text of the page follows [writing-style.md](writing-style.md); `tests/test_style.py` checks the mechanical part.

Papers retrieved through SciX are in `scix_fulltext/`, and papers that the
user downloaded are in `papers/`; git ignores both.

### Trust grades

Every record carries one of four grades, shown on the chart (a ring for confirmed, and for
any record joined to the returns of a known comet or the eruptions of a recurrent nova; faded icons for
uncertain, the faintest for stories) and in the detail panel with a one-line reason. The Trust control
hides everything below a chosen grade.

- **confirmed**: independent observers in more than one region, or physical evidence (a remnant, a
  periodic comet's computed return, a known meteor stream, a recovered meteorite, a volcanic layer, a
  magnetic record, a telescopic orbit).
- **record**: a dated sighting in a contemporary text.
- **uncertain**: vague, second-hand, late, undescribed, or disputed.
- **story**: legend, oracle, portent told after the fact, later tradition, or a modern proposal that an
  image shows the event.

`src/egs/grade.py` assigns a first grade by rule; `data/grades.csv` (year, title, grade, reason) holds
the hand judgments that override it. About 2,500 rows were reviewed by hand on 2026-12-20: everything
before 500, everything outside East Asia, and every uncertain or sky row.

Research notes: `research/sources_wanted.md` lists the works we could not reach; `LEADS.md` lists open
questions, `research/closed_leads.md` those that are settled, and `FINDINGS.md` our own results; `research/factcheck_2026-12-20.md` is a check of 50 sampled rows against their sources.
