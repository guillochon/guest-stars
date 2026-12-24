# Excerpts of the records

Each `*.json` file here is a list of excerpts, which the page shows below the maps of an event. The images are in
`out/timeline/excerpts/`. `src/egs/excerpts.py` checks every excerpt when the page is built.
`research/make_excerpt.py` makes the images.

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

## Fields

| Field | Content |
|---|---|
| `year`, `when`, `title` | the event, exactly as in `data/timeline.csv` |
| `rank` | order within the event, from 1 |
| `image`, `w`, `h` | name of the image without `.webp`, and its size in pixels |
| `box` | places to highlight: a list of `[x, y, width, height]`, as fractions of the image |
| `who`, `work` | author (or "Court history of the Song dynasty") and the work with its chapter or page |
| `short` | label of the small picture: author or work, and date |
| `how` | how close the writer was to the event, as a sentence |
| `print` | which copy or edition the picture shows, as a sentence |
| `url`, `whole` | link to the whole page; `whole` replaces the words "See the whole page" |
| `lang` | language of the text: `zh`, `ja`, `ko`, `la`, `fa`, `ar`, `fr`, `de`, `en`... |
| `text` | the words in the picture, transcribed; `==` around the key words |
| `en` | the translation, `==` around the same words; explain names in square brackets. Empty for English |
| `by`, `by_url` | a published translation: who made it, where it was printed, and a link |
| `map` | true if the picture is a map or a drawing: `en` then says what it shows |
| `held` | why no picture is shown, and where a free one may be |
| `note` | one more sentence that a reader needs |

`how`, `print`, `note`, `held` and our own translations follow `writing-style.md`.
