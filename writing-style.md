# Writing style for the page

Use these rules for all text that a reader of the site sees: the `detail` and `title` of events in
`data/timeline.csv`, the summaries in `data/paragraphs.json`, the notes in `data/observers.csv`, and the headings,
captions, notes and labels in `src/egs/timeline.py`. Use them for `README.md` and `FINDINGS.md` too.
`tests/test_style.py` checks the mechanical part.

The rules are adapted from the manuscript rules of back-in-the-fold (`.cursor/rules/writing-style.mdc`), which
rest on Clark, Martin & Mahowald (2026, arXiv:2610.29162): language models write denser prose than people do,
and the effect grows with every round of editing.

## The reader

The reader is curious about the sky and history, and knows neither field. They open one event and read it alone.

- Say first what was seen, when and where. Then give what the other records add, then what scholars make of it.
- Each description stands on its own. Do not point to "the entry above" or to our lists and files.
- Explain a term at its first use in a description when a general reader would not know it: "a broom star (a
  comet with a tail)", "at Wei (in Scorpius)". Keep the record's own word next to the explanation.
- Do not write our working notes into the text: how we searched, what a table column holds, which entry we merged.
  Say what a reader can use.

## Truth to the records

These come before every rule of style.

- A rewording never adds, drops or strengthens a fact. Dates, numbers, names, places and the degree of doubt stay.
- Keep apart what the record says, what a scholar concludes and what we calculate: "The Mingshi reports", "Ho
  identifies it with", "by our calculation".
- Keep the word that carries doubt ("probably", "may", "it is said"), and use it once. Do not hedge every sentence.
- `src/egs/grade.py` reads some phrases in the text to grade a record ("No description is available", "is Halley's
  comet"), and the sky map reads the names of stars. After a rewording, build the page and check that no grade and
  no map has changed.
- Do not call anything the first, the oldest or the only one unless a source in the entry says so.

## Sentences

1. **Give a person the human verbs.** A star, a comet, a catalog or a country does not see, know, want or forget.
   Write "it was seen in Japan", not "Japan saw it". A text may say, report, record, mention or describe.
2. **A source reports; it does not "have".** Write "The Mingshi reports a broom star" and "Pingré dates it to
   1212", not "The Mingshi has a broom star" and "Pingré has it in 1212".
3. **Write whole sentences.** "It was first seen in Leo", not "First seen in Leo". A quotation or a close
   paraphrase of a record may follow the name of its source and a colon: "Jinshu 13: a guest star was at Kui."
   Write "The Hanshu records it", not "Hanshu." alone, and "The entry is dated Sejong 1, 6th month, day 19".
4. **Keep the optional "that".** "The star that Kepler saw"; "Pingré thinks that it was the comet of 389".
5. **Keep subject, verb and object close.** Move a long clause or a parenthesis to the end, or give it a sentence of
   its own. Do not split a sentence only because it joins two related clauses.
6. **At most two nouns in a row before a noun.** "The catalog of auroras in Asia", not "the Asia aurora candidate
   catalog".
7. **Prefer the common phrase.** If a pair of words would surprise a reader, use the usual one. No metaphors as
   decoration, and no nouns turned into verbs.
8. **Do not compress.** If the shorter version takes two reads, keep the longer one. Cut a whole side point instead.
9. **One subject to a paragraph.** A description over 1,000 characters is shown as a summary and a paragraph for each
   region (`src/egs/paragraphs.py`): write its summary in `data/paragraphs.json`. A sentence should still make sense
   when the paragraphs before it are about another region, so name the record again instead of writing "it" or "he".

## Words

- American spelling, except in quotations, names and titles.
- Modern scholars whom we cite are "they", never "he" or "she". People in the records keep the pronoun that the
  records use.
- No em-dashes in descriptions; use a comma, parentheses, a colon or a second sentence.
- Never use "honestly" or "trap" and their variants, or the words that mark machine-written prose ("delve",
  "tapestry", "crucially", "notably", "seamlessly", "groundbreaking").

## Numbers and dates

- Words for one to nine when they count things ("three stars"); numerals from 10 up and for every measurement with a
  unit ("3 chi", "7 degrees"). A number in a quotation stays as it is.
- Commas in numbers of 1,000 and more, but not in years.
- Spell out units and months where there is room: "30 degrees", "14 October". Abbreviated months are fine in
  parentheses, ranges and lists of dates.
- Give a quantity only as precisely as its source does.

## Before you finish

Read each description again as someone who has not seen the sources. Check rules 1, 2 and 4, and check every number
and name against the old text.
