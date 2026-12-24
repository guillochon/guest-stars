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
  (pp. 14-27). Angot (1897) reprints the later entries for Europe below 55 degrees north, and we have those; from 1717 on, the
  entries for the north, America and the sea, and the sources Fritz names for each night, are unread. https://books.google.com/books?id=vD8D_NC3i8QC
- **Britton 1937**, *A Meteorological Chronology to A.D. 1450*, Geophysical Memoirs 70: possibly in the Met Office
  Digital Library, https://digital.nmla.metoffice.gov.uk (its front page opens for us; the search asks for a browser check)
- **Meteoritical Bulletin Database** write-ups: days and circumstances of 14 Japanese falls that rest on a fan-made list
  (inseki-japan.blogspot.com). Years and masses agree with the Society's own table.
  https://www.lpi.usra.edu/meteor/metbull.php
- **Failler 1980** and **Failler 1981**, "Chronologie et composition dans l'Histoire de Georges Pachymère", *Revue des études byzantines*
  38 and 39, free on Persée: for the comets of his history. https://www.persee.fr/doc/rebyz_0766-5598_1981_num_39_1_2121
- **van der Sluijs & Hayakawa 2023**, "A candidate auroral report in the Bamboo Annals", Adv. Space Res.: read only in abstract; the
  accepted manuscript is free. https://www.sciencedirect.com/science/article/am/pii/S0273117722000229
- **Strom 2002**, "Daytime observations of sungrazing comets in Chinese annals", Astronomy & Astrophysics 387, L17: about a dozen Kreutz
  comets seen beside the Sun from 15 CE on, nearly half of them in the 17th century. Read only in abstract.
  https://doi.org/10.1051/0004-6361:20020496

## No open copy found

- **Struyck 1753**, *Vervolg van de beschryving der staartsterren* (Amsterdam), p. 66: the original report of the star as large as Venus seen from
  Krommenie and Haarlem on 30 October 1741. Read only through Pingré. Catalog record: https://data.cerl.org/stcn/186417403
- **Noël 1710**, *Observationes mathematicae et physicae in India et China factae* (Prague): comets, the zodiacal light and perhaps new stars seen
  by a Jesuit in Asia.

## Paywalled articles (institutional login)

- **D'Orazio 2007**, "Meteorite records in the ancient Greek and Latin literature", Geological Society Special Publications 273,
  215-225: a catalog that sorts likely falls from myths; needed to grade Livy's rains of stones.
  https://doi.org/10.1144/gsl.sp.2007.273.01.17
- **Bekli, Chadou & Aïssani 2019**, "Théorie des comètes et observations inédites en Occident musulman", Arabic Sciences and
  Philosophy: unpublished comet observations from the Maghreb. https://doi.org/10.1017/s0957423918000103
- **Yong-Ki et al. 2019**, "Comet 27P/Crommelin observed in ancient Korea", Journal for the History of Astronomy 50, 447-455: a
  periodic comet whose early returns we do not draw. https://doi.org/10.1177/0021828619877965
- **Köhler 2002**, "Meteors and comets in ancient Mexico", Geological Society of America Special Paper 356: Aztec records.
  https://doi.org/10.1130/0-8137-2356-6.1
- **Ramsey 2006**, "A descriptive catalogue of Greco-Roman comets from 500 B.C. to A.D. 400", Syllecta Classica 17:
  the full catalog behind the 2007 summary. We need only the summary table (pp. 29-46) and appendix 1, objects judged not
  to be comets (pp. 191-214), which may hold the 193 and 208 items.
  https://doi.org/10.1353/syl.2006.0004
- **Shylaja 2026**, "Astrolabes as records of previous eruptions of the recurrent nova T Coronae Borealis", JApA 47,
  39: only the abstract is read. Star dials that may show T CrB in eruption about 1450, about 1570 and after 1650;
  which astrolabes, and how far the pointers are from Alphecca. https://doi.org/10.1007/s12036-026-10162-3
- **Park et al. 2022**, "A list of guest-star records in Korean history and their possible counterparts", Astronomische Nachrichten
  343, e20017: to check our Korean guest stars, first of all 19 December 1759 (did they propose Mira?). https://doi.org/10.1002/asna.20220017
- **Silverman 2005**, "The earliest recorded aurora in North America since European colonization", JASTP 67, 749: we read its sources
  of 1611, 1662, 1719 and 1735-36, but it has more reports of 1719; read only in abstract. https://doi.org/10.1016/j.jastp.2005.01.002
- **Yershova 2001**, "Comets and meteors in the beliefs of ancient mayas", Astronomical and Astrophysical Transactions 20, 1017.
  https://doi.org/10.1080/10556790108221607
- **McMurry et al. 2007**, "Fire scars reveal source of New England's 1780 Dark Day", International Journal of Wildland Fire 16, 266:
  read only in abstract. https://doi.org/10.1071/WF05095

- **Grekyan**, "Evidence of celestial phenomena in Urartian cuneiform texts?", Aramazd 13(1): a possible comet, which would be
  the first record from Urartu; read only in abstract.
  https://archaeopresspublishing.com/ojs/index.php/aramazd/article/view/952
- **Cui et al. 2025**, Icarus 429, 116382: the case for 322P/SOHO as the comet of 254; read only in abstract.
  https://doi.org/10.1016/j.icarus.2024.116382
- **Shiba 2024**, "Geminid meteors in ancient Chinese records", WGN 52, 42-45: Geminids from the 11th to the 15th century; read
  only in abstract. https://ui.adsabs.harvard.edu/abs/2024JIMO...52...42S
- **Stephenson et al. 2023**, "Investigation of Shang Dynasty Oracle Bones and Eclipses": read only in abstract.
  https://doi.org/10.1007/978-3-031-29493-8_22
- **Steele & Ganguli 2022**, "Babylonian records of transient astronomical phenomena", Astronomische Nachrichten 343, e20220031: a
  catalog of the halos, meteors and comets in the diaries, to check against our reading of the tablets on Oracc.
  https://doi.org/10.1002/asna.20220031
- **Winkler 2013**, Revue d'Égyptologie 64: the star of the Gebel Barkal stela. https://doi.org/10.2143/RE.64.0.3011336

## Books (library, interlibrary loan or purchase)

- **Kronk 1999**, *Cometography* vol. 1, comets to 1799 (print only; Cambridge Core has only vols. 4 and 6 online)
  (only a 24-page sample of front matter is in papers/processed/).
- **Ho Peng Yoke 1966**, *The Astronomical Chapters of the Chin Shu* (Mouton): English check on the Jinshu readings.
- **Burgess 1993**, *The Chronicle of Hydatius* (Oxford): standard numbering, needed to settle two rows that both
  cite "Hydatius 151".
- **Croke 1995**, *The Chronicle of Marcellinus* (Byzantina Australiensia 7): https://brill.com/view/title/34770
- **Whitby & Whitby 1986**, *Theophylact Simocatta* (Oxford).
- **Sachs & Hunger**, *ADART* II (1989): the printed reconstruction of diary −165A, with the restored "torch" line.
- **Vaquero & Vázquez 2009**, *The Sun Recorded Through History* (Springer): https://doi.org/10.1007/978-0-387-92790-9
- **Telelis 2004**, *Μετεωρολογικά φαινόμενα και κλίμα στο Βυζάντιο* (Academy of Athens): the published catalog
  (his 1995 thesis, which it grew from, is in papers/processed/).
- **Nahua annal editions** cited by McDonough 2026, to move the Nahua rows from unchecked to known:
  Townsend 2010, *Here in This Year* (Stanford; only the introduction is free); Tena 2012, *Tres crónicas
  mexicanas*; Sepúlveda y Herrera 1995, *Anales mexicanos*; Zapata y Mendoza 1995, *Historia cronológica de
  Tlaxcala*; Quiñones Keber 1995, *Codex Telleriano-Remensis* (her commentary; the codex scans are in papers/processed/).
- **Esquivel y Navia 1980**, *Noticias cronológicas de la gran ciudad del Cuzco* (Lima): the critical edition of the annals that we read in
  the print of 1901. Of the critical edition we have read only the entry of August 1700.
- **Robles**, *Diario de sucesos notables, 1665-1703*: comets at Mexico City.
  Of Robles we have only the two entries on the comet of 1680.
- **Henry 1928**, *Ancient Tahiti* (Bishop Museum Bulletin 48): sky lore of the Society Islands. Read: pp. 155, 224-227, 359, 457-458.
  Unread: the rest, among it pp. 190, 530-531 and 589.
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

- **Link 1962 and 1964**, the European aurora catalogs: 46 rows titled "Aurora listed in …"
  have no description without them. Link: Travaux de l'Institut Géophysique de l'Académie Tchécoslovaque des Sciences
  nos. 173 (1962), p. 297, and 212 (1964), p. 501. Czech Academy of Sciences library.
- **Seydl 1954**, "A list of 402 northern lights observed in Bohemia, Moravia and Slovakia", same series no. 17, p. 159: the nights that
  his article of 1955, which describes 80 of them, leaves out.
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
- **Mousavi 2000**, "Science and superstition under Akbar and Jahangir", in Habib (ed.), *Akbar and His India*
  (Oxford): the Mughal sky records together.
- **Kirwitzer 1620**, the Latin treatise on the comets of 1618 observed from Goa.
- **Pankhurst**, on a light in the sky at an Ethiopian church founding in 1456, perhaps Halley's comet. We found it
  only through a blog and have not traced the printed source.
- Tibet and Mongolia: no source found.
- **Sao Saimong Mangrai 1981**, *The Padaeng Chronicle and the Jengtung State Chronicle Translated* (University of Michigan): a "strange star" at Kengtung
  in 1574, perhaps the supernova of 1572. https://doi.org/10.3998/mpub.19301
- **Mustafa Ali**, *Künhü'l-ahbar*, reign of Selim II: probably the source of Peçevi's great star of AH 980 (the supernova of 1572), perhaps with a month and a place.
- **Storm 1888**, *Islandske Annaler indtil 1578*: the better edition of the Icelandic annals, for the comets of 1066 to 1385.
- **Brethauer 1974** on Johannes Krabbe: whether the measurements of 1604 have been used.
- **Winnecke 1878**, Vierteljahrsschrift der Astronomischen Gesellschaft 13, 283-288, on Scheiner's star of 1612: whether it was already matched to HD 83225 (finding 190).
- **Zinner 1926**, the list of new stars that took up Richer's star of 1673 (finding 191).
- **Lodovico delle Colombe 1606**, *Discorso* on the star of 1604: open at https://archive.org/details/bub_gb_J2NvkYpRHbAC, not read; it may hold a report from Florence.
- **Xi Wei shu** (Xie Qikun, 18th century), chapter 5: whether its guest star of 541 is the record of 537 (finding 194).
- **Harrington 2026**, Journal for the History of Astronomy 57, 43: the full paper on the two stars of 1850-51 in the Triangulum Galaxy, to compare with our match of Stoney's measures (finding 214). https://doi.org/10.1177/00218286251388662
- **Chen & Lü 2022** on comets in Qing China: whether they use the positions printed in the Shenbao (finding 221). https://doi.org/10.1177/00218286211070275
- **Warner & Warner 1984**, *Maclear & Herschel: Letters & Diaries at the Cape of Good Hope*: Maclear's letter of 28 January 1838 on Eta Carinae.
- **Hu Guang's collected works**, chapter 9: the memorial on the star of 1408, in full.
- **Hevelius 1668**, *Cometographia* (Danzig): the observer's own words on the comets of 1647, 1652 and 1661.
- **Celoria 1921**, *Sulle osservazioni di comete fatte da Paolo dal Pozzo Toscanelli* (Milan): the drawings of the comets of 1433, 1449, 1456, June 1457 and 1472.
- **Riccardo de Albis 1653** on the comet of 1652 (Rome).
- **Cornelius Gemma 1578**, *De prodigiosa specie naturaque cometae* (Antwerp): the comet of 1577 at Leuven.
- **Donato Bossi 1492**, *Chronica* (Milan): the comet of 1477.
- **Le Monnier 1741**, *Histoire céleste* (Paris): La Hire on the comet of 1678.
- **Morrill 1864**, *Sketch of a Residence*, p. 61: the comet of 1861 among the Bindal of Queensland.
- **Wellington newspapers of March 1843 and January 1845**: the great comets of those years in New Zealand. Papers Past refuses scripts; https://paperspast.natlib.govt.nz/newspapers/NZCPNA18430307.2.7
