# Sources we could not reach

Works that would fill gaps in `data/timeline.csv` but that we could not get by open routes (SciX/ADS scans,
OpenAlex, Semantic Scholar, archive.org, HathiTrust, Gallica, MDZ, NDL, KoreaScience, author and university
repositories). Only works we have not read are listed: once a work is read, its entry comes out, and the work
itself goes in `papers/processed/` (gitignored), one folder per work. Each entry gives the reference, why it
matters, and where to get it.

The page's "Literature requests" section asks readers for some of these, from `data/requests.csv`: when an entry comes
out here, take its row out there too (`tests/test_site.py` checks).

## Free in a normal browser (our scripts were stopped by bot checks)

- **Fritz 1873**, *Verzeichniss beobachteter Polarlichter*: the old European aurora catalog.
  https://babel.hathitrust.org/cgi/pt?id=wu.89119127843
- **Britton 1937**, *A Meteorological Chronology to A.D. 1450*, Geophysical Memoirs 70: possibly in the Met Office
  Digital Library, https://digital.nmla.metoffice.gov.uk
- **Shipley 2025**, "Ancient Greek observations of T Coronae Borealis?", JHA 56, 482 (open access; Sage refused
  our fetches): read only in abstract. Which English chronicle dates the 1217 eruption of T CrB, and to when; his
  case for an eruption in the 160s BCE. https://doi.org/10.1177/00218286251369500
- **Meteoritical Bulletin Database** write-ups: would confirm 14 Japanese falls that rest on a fan-made list
  (inseki-japan.blogspot.com). https://www.lpi.usra.edu/meteor/metbull.php

## Paywalled articles (institutional login)

- **Ramsey 2006**, "A descriptive catalogue of Greco-Roman comets from 500 B.C. to A.D. 400", Syllecta Classica 17:
  the full catalog behind the 2007 summary; its appendix of non-comets may hold the 193 and 208 items.
  https://doi.org/10.1353/syl.2006.0004
- **Jun Yong Hoon 2020**, KJHS 42(1), 29 (Korean): which early Samguk sagi records copy Chinese ones.
  https://doi.org/10.36092/kjhs.2020.42.1.29 (may be free on KCI, kci.go.kr)
- **Shylaja 2026**, "Astrolabes as records of previous eruptions of the recurrent nova T Coronae Borealis", JApA 47,
  39: star dials that may show T CrB in eruption before 1641 and in the 18th century, near the projected eruptions
  of about 1625 and 1706. https://doi.org/10.1007/s12036-026-10162-3
- **Hattori et al. 2021**, PASJ 73, 1367: the 1788 aurora at Mizuhara. https://doi.org/10.1093/pasj/psab079

## Books (library, interlibrary loan or purchase)

- **Kronk 1999**, *Cometography* vol. 1, comets to 1799 (print only; Cambridge Core has only vols. 4 and 6 online)
  (only a 24-page sample of front matter is in papers/processed/).
- **Ho Peng Yoke 1966**, *The Astronomical Chapters of the Chin Shu* (Mouton): English check on the Jinshu readings.
- **Burgess 1993**, *The Chronicle of Hydatius* (Oxford): standard numbering, needed to settle two rows that both
  cite "Hydatius 151".
- **Croke 1995**, *The Chronicle of Marcellinus* (Byzantina Australiensia 7): https://brill.com/view/title/34770
- **Whitby & Whitby 1986**, *Theophylact Simocatta* (Oxford).
- **Mango & Scott 1997**, *The Chronicle of Theophanes Confessor* (Oxford): the 668, 675, 734 and 744 signs
  (the Greek text of de Boor 1883 is in papers/processed/).
- **Harrak 1999**, *The Chronicle of Zuqnin, Parts III and IV* (PIMS): the Zuqnin records that have no drawing.
- **Schreiner**, *Die byzantinischen Kleinchroniken*, 3 vols. (CFHB XII): comets and meteor showers in the short chronicles.
- **Sachs & Hunger**, *ADART* II (1989): the printed reconstruction of diary −165A, with the restored "torch" line.
- **Vaquero & Vázquez 2009**, *The Sun Recorded Through History* (Springer): https://doi.org/10.1007/978-0-387-92790-9
- **Telelis 2004**, *Μετεωρολογικά φαινόμενα και κλίμα στο Βυζάντιο* (Academy of Athens): the published catalog
  (his 1995 thesis, which it grew from, is in papers/processed/).
- **Nahua annal editions** cited by McDonough 2026, to move the Nahua rows from unchecked to known:
  Townsend 2010, *Here in This Year* (Stanford; only the introduction is free); Tena 2012, *Tres crónicas
  mexicanas*; Sepúlveda y Herrera 1995, *Anales mexicanos*; Zapata y Mendoza 1995, *Historia cronológica de
  Tlaxcala*; Quiñones Keber 1995, *Codex Telleriano-Remensis* (her commentary; the codex scans are in papers/processed/).
- **Raczka 1979**, *Winter count: A history of the Blackfoot people*, for the Bull Plume count.

## archive.org, print-disability access only

- **Schove 1984**, *Chronology of Eclipses and Comets AD 1–1000*: lent only to patrons with print disabilities.
  Its search-inside was used for the redatings of Bede's comets and the 890 and 995 comets; its comet tables, which
  would check every European comet row before 1000, are unread. https://archive.org/details/chronologyofecli0000scho

## National Diet Library, Japan (registered user, or on site)

- **Kanda 1935**, *Nihon tenmon shiryō*: the master collection of Japanese sky records before 1600; many rows cite
  it second-hand. https://dl.ndl.go.jp/pid/1063788 (1978 reprint: pids 12624108, 12624009)
- **Ohsaki 1994**, *Kinsei Nihon tenmon shiryō*: Japanese records after 1600. https://dl.ndl.go.jp/pid/13613814
- **Saitō 1999**, *Teika "Meigetsuki" no tenmon kiroku* (pid 14327543), and **Saitō 1986** (pid 12624026): on site only.

## Not online anywhere (specialist libraries)

- **Link 1962 and 1964**, the European aurora catalogs, and **Seydl 1955**: 145 rows titled "Aurora listed in …"
  have no description without them. Czech Academy of Sciences library.
- **Tumanyan 1968**, *History of Armenian astronomy*; **Vsekhsvyatskij & Tumanyan 1971** (Armenian comets);
  **Astapovich & Tumanyan 1969** (Armenian meteors): Yerevan State University, National Library of Armenia.
- **Chen Zungui 1984**, *Zhongguo tianwenxue shi* vol. 3, and **Xuan & Xia 1988**: the Chinese meteorite-fall lists.
- **Okazaki & Yokoo 1983** (Việt sử lược records 1040–1225, Journal of Oriental Studies, Hong Kong) and
  **Okazaki & Tanokura 2011** (NAOJ proceedings).
- **Vernet 1982**, Andalusian sky records from Ibn Hayyan and Ibn 'Idhari (Revista del Instituto Egipcio de
  Estudios Islámicos 21).
- **Şemdanizade**'s Ottoman chronicle, for the comets of the 18th century (Raşid is readable at MDZ,
  bsb10251825–29).
- Unpublished Babylonian diary fragments in the British Museum.

## Regions still thin: India, Oceania, Africa, the Caucasus, Southeast Asia, the Maya

Sources for regions with few or no records, from a search on 2026-12-21.

### In print

- **Recinos & Goetz 1953**, *The Annals of the Cakchiquels*: the full text, with entries to about 1604 that Brinton
  left out (in copyright).

### Paywalled, in print, or not traced

- **Giorgobiani & Ramishvili 2002**, "Comets in ancient Georgian sources", and **Giorgobiani 1986** on a Georgian
  inscription tied to Halley's comet. Both are cited in https://doi.org/10.1007/978-3-319-07614-0_8; we did not
  find where they appeared. They are the way into the *Kartlis Tskhovreba*.
- **Green & Orchiston 2004**, on Mahutonga as a possible Māori record of a supernova. We use it only as Hamacher
  reports it.
- **Mousavi 2000**, "Science and superstition under Akbar and Jahangir", in Habib (ed.), *Akbar and His India*
  (Oxford): the Mughal sky records together.
- **Kirwitzer 1620**, the Latin treatise on the comets of 1618 observed from Goa.
- **Pankhurst**, on a light in the sky at an Ethiopian church founding in 1456, perhaps Halley's comet. We found it
  only through a blog and have not traced the printed source.
- **Kapoor's later papers**: his 2016 notes say he has been gathering comet sightings from India since 2009.
- Tibet and Mongolia: no source found.
