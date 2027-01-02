# Project rules

## research/sources_wanted.md lists only what we have not read
- It is the to-get list, not a log. When a work is read (in full, or the parts we need), delete its entry in the
  same change that adds its records to the data. Partly read works stay, with a note on what is still unread.
- Don't add "read on <date>" sections or lists of what was added; the data, the commit messages and
  the bibctl library record that.

## The text of a source comes from bibctl first
- To read or check a source that we already have, look in the bibctl library first (`search`, then `read_pdf`; or
  `bibctl search` and `bibctl read` in a shell). Only if it is not there, look in `papers/`, then on the web.

## Machine OCR goes through bibctl
- bibctl holds the only RapidOCR that this project uses. Do not install RapidOCR, or another OCR program, in the
  system Python, in `.venv` or in a scratch folder. If you need a script or a language that it cannot read, ask first.
- For a paper in the library, use the text that bibctl already has (`read_pdf`, or `bibctl read`).
- For any other image or PDF page, run `python research/ocr_page.py FILE [FIRST[-LAST]] [--json]`. It uses bibctl's
  copy and gives each line with its place on the page. It reads Chinese, Japanese, Latin and Greek letters, not
  Hangul, Cyrillic or Arabic.
- You and your agents may also read a page picture yourselves, and OCR text is only a help to find a passage: check
  the words of an excerpt against the page. Tell an agent that works with scans about this rule.

## A processed paper moves into the bibctl library
- Files in `papers/` outside `processed/`, `reports/` and `bibdesk-import/` are waiting to be processed. When one is
  processed, ingest it in the same piece of work, not later: this rule is the standing permission to add it.
- Search the library for it first. If it is new, use `add_paper` with its DOI, arXiv ID or bibcode, our file as
  `pdf_path`, and the group "Early guest stars". If the entry exists without the PDF, use `attach_pdf`.
- Check that the entry's title, authors and year match the paper and that `read_pdf` returns its text. Then delete
  the copy in `papers/`, so that the library holds the only one.
- What bibctl cannot hold (plain text, page images, data tables) goes in
  `papers/processed/<author><year>-<venue>/` (gitignored).

## Every cited source has a link
- The register and the CSV (`out/timeline/guest-stars.csv`) come from the same code; `tests/test_site.py` checks
  they match and that every citation has a URL. A new source needs a pattern in `CITATIONS` in
  `src/egs/timeline.py`: an open full text first, then a DOI or ADS page, then a catalog record, then Wikipedia.

## A source from original documentation comes with an excerpt
- When a record from original documentation is added (a log, a letter, a diary, a chronicle, a report printed by or
  for the person who saw it), whether for a new event or for an old one, add its excerpt to `data/excerpts/` in the
  same piece of work, before the commit. Follow `data/excerpts/README.md`: a picture of the page, the words, a
  translation if they are not in English, and who wrote it.
- If the page may not be shown or has no scan, add the excerpt as text, with a `held` note that says why there is no
  picture. If even the words cannot be had, tell the user which events lack an excerpt and why.
- Modern catalogs and later compilations do not get an excerpt.

## Push after every commit
- When a commit is made, push it to `origin main` in the same step. A push publishes the site through GitHub Pages, so
  build the page and run the test files first.
- This does not mean commit unasked: commit when the user asks.

## Text on the page follows `writing-style.md`
- Use it whenever you write or edit text that a reader of the site sees: event titles and descriptions, summaries,
  captions, notes and headings. `tests/test_style.py` checks the mechanical part.

@writing-style.md
