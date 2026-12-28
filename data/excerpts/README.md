# Excerpts of the records

Each `*.json` file here is a list of excerpts, which the page shows below the maps of an event. The images are in
`out/timeline/excerpts/`. `src/egs/excerpts.py` checks every excerpt when the page is built, and `python -m egs.excerpts FILE.json` checks one file.
`research/make_excerpt.py` makes the images. Two scripts find a passage in a scanned book and cut it out with its marks:
`research/siku_excerpt.py` for the Siku Quanshu volumes on archive.org and `research/ndl_excerpt.py` for the books of the
National Diet Library. Look at every picture that they make: a page can be off by one.

## What to show

- **Only first- or second-hand historical accounts**: observers, diaries, court records, annals and histories written
  from such records, and the first scientific notices. No modern catalogs and no later compilers. If an original is
  lost, the oldest compiler who quotes it may stand in, and `how` says so.
- **Only the lines about the event**, one or two sentences where possible.
- **The best witness first** (`rank` 1): the closest to the event, then the most detailed. Three or four witnesses are
  enough for one event; choose different regions.
- **No image if its copyright is uncertain.** Free are: works printed before 1931, photographs of manuscripts and old
  prints, and scans that their library marks as public domain. A modern edition, even of an old text, is not. In that
  case leave `image` out and fill in `held`: say that an image of the page is available at the link but that its
  copyright status is uncertain, so it is not shown. If a free copy of the work exists or probably exists (a named
  manuscript, an old printing), say so there, so that a reader can contribute it. Name only copies that you have checked.
- **A published translation comes first**, if it is free to show (printed before 1931, or under an open license):
  put it in `en` word for word, its author and book in `by` and a link in `by_url`. Without `by`, the page adds the
  footnote "Machine translation".

- **A supernova that is dated only from its remnant** has no record. Its excerpts, in `remnants.json`, show what
  observers of the time wrote about that part of the sky. The page says above them that none reports the supernova, and
  they have no `at`. `year` and `title` are those of the entry on the page, and `when` is empty.

## Fields

| Field | Content |
|---|---|
| `year`, `when`, `title` | the event, exactly as in `data/timeline.csv` |
| `rank`, `gap` | order within the event in this file, from 1; and about how many years after the event the writer wrote (0 for an eyewitness). When several files have excerpts of one event, the page orders them by rank, then by gap |
| `at` | the marker of the witness on the world map: a `place` from the event's rows in `data/observers.csv`, or one of its `cultures`. If the witness has no marker, an object `{"place", "lat", "lon", "certainty", "date", "culture"}`, and the page draws one. It may be left out if the event has one culture and no row there; files named `comets-china*`, `comets-korea*` and `comets-japan*` have their country by default |
| `image`, `w`, `h` | name of the image without `.webp`, and its size in pixels |
| `box` | places to highlight: a list of `[x, y, width, height]`, as fractions of the image |
| `who`, `work` | author (or "Court history of the Song dynasty") and the work with its chapter or page |
| `short` | label of the small picture: author or work, and date |
| `how` | how close the writer was to the event, as a sentence |
| `print` | which copy or edition the picture shows, as a sentence |
| `url`, `whole` | link to the whole page; `whole` replaces the words "See the whole page" |
| `cite` | the citation of the work in the source list of the entry; its link there is `url`. Only where no other citation names the work |
| `lang` | language of the text: `zh`, `ja`, `ko`, `la`, `fa`, `ar`, `fr`, `de`, `en`... |
| `text` | the words in the picture, transcribed; `==` around the key words |
| `en` | the translation, `==` around the same words; explain names in square brackets. Empty for English |
| `by`, `by_url` | a published translation: who made it, where it was printed, and a link |
| `map` | true if the picture is a map or a drawing: `en` then says what it shows |
| `held` | for an excerpt without a picture: why none is shown (copyright uncertain, or no scan found), and where a free one may be. The page shows a placeholder in the list |
| `note` | one more sentence that a reader needs |

`how`, `print`, `note`, `held` and our own translations follow `writing-style.md`.
