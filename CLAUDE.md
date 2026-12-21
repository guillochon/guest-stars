# Project rules

## research/sources_wanted.md lists only what we have not read
- It is the to-get list, not a log. When a work is read (in full, or the parts we need), delete its entry in the
  same change that adds its records to the data. Partly read works stay, with a note on what is still unread.
- Don't add "read on <date>" sections or lists of what was added; the data, the commit messages and
  `papers/processed/` record that.
- Put each work read in `papers/processed/<author><year>-<venue>/` (gitignored).

## Every cited source has a link
- The register and the CSV (`out/timeline/guest-stars.csv`) come from the same code; `tests/test_site.py` checks
  they match and that every citation has a URL. A new source needs a pattern in `CITATIONS` in
  `src/egs/timeline.py`: an open full text first, then a DOI or ADS page, then a catalog record, then Wikipedia.
