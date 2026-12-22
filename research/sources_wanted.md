# Sources we could not reach

Works that would fill gaps in `data/timeline.csv` but that we could not get by open routes (SciX/ADS scans,
OpenAlex, Semantic Scholar, archive.org, HathiTrust, Gallica, MDZ, NDL, KoreaScience, author and university
repositories). Only works we have not read are listed: once a work is read, its entry comes out, and the work
itself goes in `papers/processed/` (gitignored), one folder per work. Each entry gives the reference, why it
matters, and where to get it.

The page's "Literature requests" section asks readers for some of these, from `data/requests.csv`: when an entry comes
out here, take its row out there too (`tests/test_site.py` checks).

## Free in a normal browser (our scripts were stopped by bot checks)

- **Fritz 1873**, *Verzeichniss beobachteter Polarlichter*: the old European aurora catalog, in full view on Google Books. Read to 1716
  (pp. 14-27); the entries from 1717 on are unread. https://books.google.com/books?id=vD8D_NC3i8QC
- **Britton 1937**, *A Meteorological Chronology to A.D. 1450*, Geophysical Memoirs 70: possibly in the Met Office
  Digital Library, https://digital.nmla.metoffice.gov.uk (its front page opens for us; the search asks for a browser check)
- **Sauter 2018**, *All the heavens just and true* (thesis, University of Southern Queensland): sky records in Georgian
  manuscripts, the best way in to Georgia. https://doi.org/10.26192/5f697128dccd2 (file Sauter_2018_whole.pdf)
- **Meteoritical Bulletin Database** write-ups: days and circumstances of 14 Japanese falls that rest on a fan-made list
  (inseki-japan.blogspot.com). Years and masses agree with the Society's own table.
  https://www.lpi.usra.edu/meteor/metbull.php
- **Failler 1980** and **Failler 1981**, "Chronologie et composition dans l'Histoire de Georges Pachymère", *Revue des études byzantines*
  38 and 39, free on Persée: for the comets of his history. https://www.persee.fr/doc/rebyz_0766-5598_1981_num_39_1_2121
- **van der Sluijs & Hayakawa 2023**, "A candidate auroral report in the Bamboo Annals", Adv. Space Res.: read only in abstract; the
  accepted manuscript is free. https://www.sciencedirect.com/science/article/am/pii/S0273117722000229
- **Hayakawa et al. 2021**, "Three case reports on the cometary plasma tail in the historical documents", J. Space Weather Space
  Clim. 11, 21 (760, 837, 1577): open access; read only in abstract. https://doi.org/10.1051/swsc/2020045

## Paywalled articles (institutional login)

- **D'Orazio 2007**, "Meteorite records in the ancient Greek and Latin literature", Geological Society Special Publications 273,
  215-225: a catalog that sorts likely falls from myths; needed to grade Livy's rains of stones.
  https://doi.org/10.1144/gsl.sp.2007.273.01.17
- **Yong-Ki et al. 2019**, "Comet 27P/Crommelin observed in ancient Korea", Journal for the History of Astronomy 50, 447-455: a
  periodic comet whose early returns we do not draw. https://doi.org/10.1177/0021828619877965
- **Köhler 2002**, "Meteors and comets in ancient Mexico", Geological Society of America Special Paper 356: Aztec records.
  https://doi.org/10.1130/0-8137-2356-6.1
- **Ramsey 2006**, "A descriptive catalogue of Greco-Roman comets from 500 B.C. to A.D. 400", Syllecta Classica 17:
  the full catalog behind the 2007 summary. We need only the summary table (pp. 29-46) and appendix 1, objects judged not
  to be comets (pp. 191-214), which may hold the 193 and 208 items.
  https://doi.org/10.1353/syl.2006.0004
- **Jun Yong Hoon 2020**, KJHS 42(1), 29 (Korean): which early Samguk sagi records copy Chinese ones.
  https://doi.org/10.36092/kjhs.2020.42.1.29 (may be free on KCI, kci.go.kr)
- **Shylaja 2026**, "Astrolabes as records of previous eruptions of the recurrent nova T Coronae Borealis", JApA 47,
  39: star dials that may show T CrB in eruption before 1641 and in the 18th century, near the projected eruptions
  of about 1625 and 1706. https://doi.org/10.1007/s12036-026-10162-3
- **Park et al. 2022**, "A list of guest-star records in Korean history and their possible counterparts", Astronomische Nachrichten
  343, e20017: to check our Korean guest stars. https://doi.org/10.1002/asna.20220017
- **Park et al. 2024**, "What is the unknown 'star' or '~star' recorded in Korean historical books?", Astronomische Nachrichten 345:
  the same. https://doi.org/10.1002/asna.20240068
- **Silverman 2005**, "The earliest recorded aurora in North America since European colonization", JASTP 67, 749: we read its sources
  of 1611, 1662, 1719 and 1735-36, but it has more reports of 1719; read only in abstract. https://doi.org/10.1016/j.jastp.2005.01.002
- **Yershova 2001**, "Comets and meteors in the beliefs of ancient mayas", Astronomical and Astrophysical Transactions 20, 1017.
  https://doi.org/10.1080/10556790108221607
- **McMurry et al. 2007**, "Fire scars reveal source of New England's 1780 Dark Day", International Journal of Wildland Fire 16, 266:
  read only in abstract. https://doi.org/10.1071/WF05095
- **Hattori et al. 2021**, PASJ 73, 1367: the 1788 aurora at Mizuhara. https://doi.org/10.1093/pasj/psab079

- **Grekyan**, "Evidence of celestial phenomena in Urartian cuneiform texts?", Aramazd 13(1): a possible comet, which would be
  the first record from Urartu; read only in abstract.
  https://archaeopresspublishing.com/ojs/index.php/aramazd/article/view/952
- **Cui et al. 2025**, Icarus 429, 116382: the case for 322P/SOHO as the comet of 254; read only in abstract.
  https://doi.org/10.1016/j.icarus.2024.116382
- **Shiba 2024**, "Geminid meteors in ancient Chinese records", WGN 52, 42-45: Geminids from the 11th to the 15th century; read
  only in abstract. https://ui.adsabs.harvard.edu/abs/2024JIMO...52...42S
- **Martínez Usó & Marco Castillo 2022**, "A possible reference to the solar corona in a contemporary report of the AD1239 eclipse",
  JHA 53, 415: read only in abstract; the wording of the report is wanted. https://doi.org/10.1177/00218286221125189
- **Stephenson et al. 2023**, "Investigation of Shang Dynasty Oracle Bones and Eclipses": read only in abstract.
  https://doi.org/10.1007/978-3-031-29493-8_22
- **Steele & Ganguli 2022**, "Babylonian records of transient astronomical phenomena", Astronomische Nachrichten 343, e20220031: a
  catalog of the halos, meteors and comets in the diaries, to check against our reading of the tablets on Oracc.
  https://doi.org/10.1002/asna.20220031
- **Winkler 2013**, Revue d'Égyptologie 64: the star of the Gebel Barkal stela. https://doi.org/10.2143/RE.64.0.3011336
- **Hasegawa 2002**, PASJ 54, 1091: orbits of ten ancient and medieval comets. https://doi.org/10.1093/pasj/54.6.1091
- **Hasegawa & Nakano 2001**, PASJ 53, 931: possible Kreutz sungrazers in historical records; read only in abstract.
  https://doi.org/10.1093/pasj/53.5.931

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
- **Arzáns 1965**, *Historia de la villa imperial de Potosí* (Hanke & Mendoza eds., Brown University): the lights seen at Potosí on 20 April 1744
  would test finding 98.
- **Esquivel y Navia 1980**, *Noticias cronológicas de la gran ciudad del Cuzco* (Lima): the critical edition of the annals that we read in
  the print of 1901.
- **Mugaburu**, *Diario de Lima, 1640-1694* (in English as *Chronicle of Colonial Lima*, 1975): comets at Lima.
- **Guijo**, *Diario, 1648-1664*, and **Robles**, *Diario de sucesos notables, 1665-1703*: comets at Mexico City.
- **Henry 1928**, *Ancient Tahiti* (Bishop Museum Bulletin 48): sky lore of the Society Islands.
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

- **Link 1962 and 1964**, the European aurora catalogs, and **Seydl 1955**: 86 rows titled "Aurora listed in …"
  have no description without them. Link: Travaux de l'Institut Géophysique de l'Académie Tchécoslovaque des Sciences
  nos. 173 (1962), p. 297, and 212 (1964), p. 501. Seydl: same series no. 17 (1954), p. 159. Czech Academy of Sciences library.
- **Tumanyan 1968**, *History of Armenian astronomy*; **Vsekhsvyatskij & Tumanyan 1971** (Armenian comets;
  other papers cite it as 1970, Uchenye zapiski of Yerevan State University, natural sciences, no. 3, 52-71);
  **Astapovich & Tumanyan 1969** (Armenian meteors; Scientific Works of the same university 111, 40-47): Yerevan State University, National Library of Armenia.
- **Chen Zungui 1984**, *Zhongguo tianwenxue shi* vol. 3, and **Xuan & Xia 1988**: the Chinese meteorite-fall lists.
- **Okazaki & Yokoo 1983** (Việt sử lược records 1040–1225, Journal of Oriental Studies 21, 40-44, Hong Kong) and
  **Okazaki & Tanokura 2011** (*Mapping the Oriental Sky*, NAOJ, 77-81; only occultations and planets, so low value).
- **Vernet 1982**, Andalusian sky records from Ibn Hayyan and Ibn 'Idhari (Revista del Instituto Egipcio de
  Estudios Islámicos 21).
- **Şemdanizade**'s Ottoman chronicle, for the comets of the 18th century (Raşid is readable at MDZ,
  bsb10251825–29).
- Unpublished Babylonian diary fragments in the British Museum.

## Needed to test our own findings (2026-12-21)

- **Stephenson & Willis 2008**, "Vapours like fire light" are Korean aurorae, *Astronomy & Geophysics* 49, 3.34 (doi 10.1111/j.1468-4004.2008.49334.x): the
  published case against finding 72.
- **van Dieten 1975** (ed.), *Nicetae Choniatae Historia*, and **Magoulias 1984**, the English translation: only their notes on the omens at the revolt of Branas (finding 75).

## Regions still thin: India, Oceania, Africa, the Caucasus, Southeast Asia, the Maya

Sources for regions with few or no records, from a search on 2026-12-21.

### In print

- **Recinos & Goetz 1953**, *The Annals of the Cakchiquels*: the full text, with entries to about 1604 that Brinton
  left out (in copyright).

### Paywalled, in print, or not traced

- **Giorgobiani & Ramishvili 2002**, "Comets in ancient Georgian sources", and **Giorgobiani 1986** on a Georgian
  inscription at Lykhni tied to Halley's comet. The first is in the proceedings of the conference *Nasiraddin Tusi and
  Modern Astronomy* (Shamakhy, 2001), 57-65; the second in Istoriko-astronomicheskie issledovaniya 18, 61-64. They are the way into the *Kartlis Tskhovreba*.
- **Green & Orchiston 2004**, "In search of Mahutonga: a possible supernova recorded in Maori astronomical traditions?",
  Archaeoastronomy 18, 110. We use it only as Hamacher
  reports it; Wade (2019, open) quotes some of the same sources.
- **Mousavi 2000**, "Science and superstition under Akbar and Jahangir", in Habib (ed.), *Akbar and His India*
  (Oxford): the Mughal sky records together.
- **Kirwitzer 1620**, the Latin treatise on the comets of 1618 observed from Goa.
- **Pankhurst**, on a light in the sky at an Ethiopian church founding in 1456, perhaps Halley's comet. We found it
  only through a blog and have not traced the printed source.
- Tibet and Mongolia: no source found.
