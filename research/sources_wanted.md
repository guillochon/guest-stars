# Sources we could not reach

Works that would fill gaps in `data/timeline.csv` but that we could not get by open routes (SciX/ADS scans,
OpenAlex, Semantic Scholar, archive.org, HathiTrust, Gallica, MDZ, NDL, KoreaScience, author and university
repositories). Only works we have not read are listed: once a work is read, its entry comes out, and the work
itself goes in the bibctl library (see `CLAUDE.md`). Each entry gives the reference, why it
matters, and where to get it.

The page's "Literature requests" section asks readers for some of these, from `data/requests.csv`: when an entry comes
out here, take its row out there too (`tests/test_site.py` checks).

## To fetch by hand in a browser, best first

Sites that refuse our scripts, or need a login. Put PDFs, screenshots or pasted text in `papers/`; "nothing found" is a result too.
If a site shows a login that you do not have, skip the item. A finished item comes out of this list.

1. **Godae illok** 孤臺日錄, a private Korean diary that covers both 1592 and 1604 (10 minutes). Open
   https://db.itkc.or.kr/inLink?dataId=ITKC_BT_1443A (we built this link; if it fails, search the site for `고대일록`). Search `객성`, `客星`, `혜성`, `요성`.
   Save each entry with a star and its date. Did anyone outside the court see the stars of 1592, or the supernova of 1604?
2. **Schaefer 2023**, supplementary table (3 minutes). Open https://doi.org/10.1093/mnras/stad735, then "Supplementary data", and download the file of
   visual magnitudes of T Coronae Borealis (2,621 lines). We have Schönfeld's from the printed notes; the table adds Schmidt's and Backhouse's of 1866-1879 on the modern scale.
3. **Dutch newspapers of spring 1681** (10 minutes): https://www.delpher.nl/nl/kranten. Search `comeet`, `staartster` and `komeet`, 1 March to 30 June 1681.
   Was a comet seen about 21 April, as at Hoorn and in Vietnam?
4. **Hartford Courant**, 12 May to 30 June 1866 (10 minutes): https://www.proquest.com/hnphartfordcourant or https://www.newspapers.com/paper/hartford-courant/4465/.
   Search `Taft` with `star`, `"new star"`, `"Northern Crown"`. Was T Coronae Borealis seen before 12 May?
5. **Korean Historical Materials** (15 minutes): https://db.history.go.kr/diachronic/level.do?itemId=sa. In this series only (사료총서) search `客星`, `妖星`, `星變`. Save the
   hits of 1592-1594 and 1604-1605, above all from the diaries Swaemirok 瑣尾錄 and Gyeam illok 溪巖日錄.
6. **Trove, Eta Carinae 1842-1850** (15 minutes, then stop):
   https://trove.nla.gov.au/search/category/newspapers?keyword=%22Eta%20Argus%22&dateFrom=1842-01-01&dateTo=1850-12-31. Also try `Argus Canopus Sirius star` and `"Robur Caroli"`.
   Any comparison of its brightness with another star.
7. **Annals of King Jungjong**, 26 January 1529 (10 minutes): https://sillok.history.go.kr/id/kka_12312017_001 (we built this link; otherwise choose 23년, 12월 at
   https://sillok.history.go.kr/search/inspectionMonthList.do?id=kka). From 23년 12월 13일 to 24년 1월 20일 look for `白氣`, `長庚`, `長星`, `彗`, `星變`.
8. **Klint's omen book** (20 minutes): https://www.alvin-portal.org/alvin/view.jsf?pid=alvin-record:112185 (link not certain). The whole PDF, or the pages for 1572, 1577 and 1580 with a star or comet.
9. **Thoren, The Lord of Uraniborg** (5 minutes): https://www.google.com/search?tbm=bks&q=%22Lord+of+Uraniborg%22+Thoren+Skanderborg+%22new+star%22+1578. Search inside for
    `Skanderborg` and `Mars 1578`. Was the king's star of 1578 already known to be Mars?
10. **Seonjo sillok**, picture of the old page for 16 November 1604 (1 minute): https://sillok.history.go.kr/id/wna_13709125_001. The Mount Taebaek copy, book 101, chapter 179, leaf 8.
    The site marks these pictures as free to use with credit; ours shows only the text.
11. **Dai Nihon shiryo, the comet of 7 September 1622** (10 minutes): https://wwwap.hi.u-tokyo.ac.jp/ships/ (we have not opened this site). In the database of 大日本史料 search `彗星` for 元和八年 (1622).
    The page with Takasuke's diary (孝亮宿禰日次記) for 八月二日 is in part 12, in the section on the sky at the end of the year. Did Takasuke see the comet, where, and for how long?
12. **Pogson 1908**, Memoirs of the Royal Astronomical Society 58, introduction and Appendix I from p. xxi (10 minutes, low priority): HathiTrust or Google Books. Pogson's observations of the cluster M80 after May 1860.

## Free in a normal browser (our scripts were stopped by bot checks)

- **Fritz 1873**, *Verzeichniss beobachteter Polarlichter*: the old European aurora catalog, in full view on Google Books. Read to 1716
  (pp. 14-27). Angot (1897) reprints the later entries for Europe below 55 degrees north, and we have those; from 1717 on, the
  entries for the north, America and the sea, and the sources Fritz names for each night, are unread. https://books.google.com/books?id=vD8D_NC3i8QC
- **Britton 1937**, *A Meteorological Chronology to A.D. 1450*, Geophysical Memoirs 70: possibly in the Met Office
  Digital Library, https://digital.nmla.metoffice.gov.uk (its front page opens for us; the search asks for a browser check)
- **Meteoritical Bulletin Database** write-ups: days and circumstances of 14 Japanese falls that rest on a fan-made list
  (inseki-japan.blogspot.com). Years and masses agree with the Society's own table.
  https://www.lpi.usra.edu/meteor/metbull.php
- **Failler 1980**, "Chronologie et composition dans l'Histoire de Georges Pachymère", *Revue des études byzantines* 38, free on Persée, and
  the later parts on Books VII-XIII: for the star of 1283 and the comet of 1301. The part of 1981 stops in 1282.
- **MGH Scriptores 13**, pp. 82-85: the annals of Saint-Nicaise (the fire like a dragon of 6 September 1202) and of Saint-Denis at Reims (the shower of April 1096). https://www.dmgh.de/mgh_ss_13/ is open to a reader, but bars our crawler.
- **Eco del Comercio**, Santa Cruz de Tenerife, end of May 1854: the glow over Adeje of 26 May. The archive Jable (https://jable.ulpgc.es) refuses scripts. We have only the English translation of Vázquez & Vaquero 2010.

## No open copy found

- **Noël 1710**, *Observationes mathematicae et physicae in India et China factae* (Prague): comets, the zodiacal light and perhaps new stars seen
  by a Jesuit in Asia.
- Originals of meteor entries that still lack an excerpt: **Hayabiki nenreki taisei** (885);
  **Horyaku genraishu**, in *Kinsei fuzoku kenbunshu* 3 (20 December 1795; the National Diet Library also lists it in *Zoku Nihon zuihitsu taisei*, supplement 6, 1982,
  which it shows only in its reading rooms); **Howard 1976** on the John K. Bear winter count (1741; Google Books finds the year on p. 33 but shows no text).
- **Ming zhaodai dianze**, the page on the stars that fell like rain in the spring of 1506: read only as the Gujin tushu jicheng quotes it.

## Paywalled articles (institutional login)

- **D'Orazio 2007**, "Meteorite records in the ancient Greek and Latin literature", Geological Society Special Publications 273,
  215-225: a catalog that sorts likely falls from myths; needed to grade Livy's rains of stones.
  https://doi.org/10.1144/gsl.sp.2007.273.01.17 (the author's university also has a record: https://arpi.unipi.it/handle/11568/114186)
- **Bekli, Chadou & Aïssani 2019**, "Théorie des comètes et observations inédites en Occident musulman", Arabic Sciences and
  Philosophy: unpublished comet observations from the Maghreb. https://doi.org/10.1017/s0957423918000103
- **Köhler 2002**, "Meteors and comets in ancient Mexico", Geological Society of America Special Paper 356: Aztec records.
  https://doi.org/10.1130/0-8137-2356-6.1
- **Ramsey 2006**, "A descriptive catalogue of Greco-Roman comets from 500 B.C. to A.D. 400", Syllecta Classica 17:
  the full catalog behind the 2007 summary. We need only the summary table (pp. 29-46) and appendix 1, objects judged not
  to be comets (pp. 191-214), which may hold the 193 and 208 items.
  https://doi.org/10.1353/syl.2006.0006 (appendix 1; the table is another file of the same issue)
- **Yershova 2001**, "Comets and meteors in the beliefs of ancient mayas", Astronomical and Astrophysical Transactions 20, 1017.
  https://doi.org/10.1080/10556790108221607

- **Shiba 2024**, "Geminid meteors in ancient Chinese records", WGN 52, 42-45: Geminids from the 11th to the 15th century; read
  only in abstract. https://ui.adsabs.harvard.edu/abs/2024JIMO...52...42S
- **Stephenson et al. 2023**, "Investigation of Shang Dynasty Oracle Bones and Eclipses": read only in abstract.
  https://doi.org/10.1007/978-3-031-29493-8_22
- **Winkler 2013**, Revue d'Égyptologie 64: the star of the Gebel Barkal stela. https://doi.org/10.2143/RE.64.0.3011336

## Books (library, interlibrary loan or purchase)

- **Backhouse 1905**, *Observations of Variable Stars Made in the Years 1866-1904* (Sunderland): the observer's own series on T Coronae Borealis.
- **Kronk 1999**, *Cometography* vol. 1, comets to 1799 (print only; Cambridge Core has only vols. 4 and 6 online).
  We have read pp. 1-10, the comets to 157 BCE (Kronk:1999a in bibctl); the rest is still unread.
- **Ho Peng Yoke 1966**, *The Astronomical Chapters of the Chin Shu* (Mouton): English check on the Jinshu readings.
- **Burgess 1993**, *The Chronicle of Hydatius* (Oxford): standard numbering, needed to settle two rows that both
  cite "Hydatius 151".
- **Croke 1995**, *The Chronicle of Marcellinus* (Byzantina Australiensia 7): https://brill.com/view/title/34770
- **Whitby & Whitby 1986**, *Theophylact Simocatta* (Oxford).
- **Sachs & Hunger**, *ADART* II (1989): the printed reconstruction of diary −165A, with the restored "torch" line.
- **Vaquero & Vázquez 2009**, *The Sun Recorded Through History* (Springer): https://doi.org/10.1007/978-0-387-92790-9
- **Telelis 2004**, *Μετεωρολογικά φαινόμενα και κλίμα στο Βυζάντιο* (Academy of Athens): the published catalog
  that grew from the 1995 thesis (`Telelis:1995a` in bibctl). Read: the cover, the contents and the English summary. Unread: the catalog itself.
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

- **Tumanyan 1968**, *History of Armenian astronomy*; **Vsekhsvyatskij & Tumanyan 1971** (Armenian comets;
  other papers cite it as 1970, Uchenye zapiski of Yerevan State University, natural sciences, no. 3, 52-71);
  **Astapovich & Tumanyan 1969** (Armenian meteors; Scientific Works of the same university 111, 40-47): Yerevan State University, National Library of Armenia.
- **Chen Zungui 1984**, *Zhongguo tianwenxue shi* vol. 3, and **Xuan & Xia 1988**: the Chinese meteorite-fall lists.
- **Okazaki & Yokoo 1983** (Việt sử lược records 1040–1225, Journal of Oriental Studies 21, 40-44, Hong Kong) and
  **Okazaki & Tanokura 2011** (*Mapping the Oriental Sky*, NAOJ, 77-81; only occultations and planets, so low value).
- **Şemdanizade**'s Ottoman chronicle, for the comets of the 18th century (Raşid is readable at MDZ,
  bsb10251825–29).
- Unpublished Babylonian diary fragments in the British Museum.

- **Barsegian & Parsamian 1990**, "Nova and Supernova Stars Observations in Armenia by Medieval Armenian Manuscripts", Soobshcheniya of the Byurakan
  Observatory 63, 92 (1990CoBAO..63...92B): new stars in Armenian manuscripts. ADS has the record and no scan; Byurakan Observatory or the National Library of Armenia.

## Supernovae after 1900, for the light curves in sne-internal

These are for https://github.com/astrocatalogs/sne-internal and not for the page. Each holds photometry of supernovae before 1990, or probably does.

- **VSOLJ, the Japanese variable star observers** (http://vsolj.cetus-net.org/database.html): about 130 observations of SN 1989B, 1988A, 1972E and others.
  We have them, but its terms bar passing the data on without permission.
- **Nature and Nature Physical Science** (institutional login): Osmer et al. 1972 (https://doi.org/10.1038/physci238021a0) and Wamsteker et al. 1973
  (https://doi.org/10.1038/physci241007b0) on SN 1972E; Graham et al. 1983 (https://doi.org/10.1038/304709a0), an infrared echo from a supernova;
  Hawkins 1980 (https://doi.org/10.1038/286467a0); Nørgaard-Nielsen et al. 1989 (https://doi.org/10.1038/339523a0) on SN 1988U.
- **Astrofizika 9, 260** (Shakhbazyan 1973, https://doi.org/10.1007/BF01007194) on the supernova in NGC 3656.
- **Pis'ma v Astron. Zhurnal 8, 219** (Tsvetkov 1982) on SN 1981B, and 15, 301 (1989).
- **Soobshcheniya of the Byurakan Observatory 28, 33** (Shahbazian 1960): the Coma supernova of 1959 before its discovery.
- **Astronomicheskij Tsirkulyar** 570, 590, 648, 679, 723, 768, 906, 1035, 1143, 1292, 1460, 1499 and 1554: short notes with magnitudes.
- **Contributi dell'Osservatorio di Asiago** 135, 142, 171 and 174: photometry of the 1960s.
- **Shapley 1939**, PNAS 25, 569 (https://doi.org/10.1073/pnas.25.11.569), free at PubMed Central: three supernovae in NGC 3184.

## Needed to test our own findings (2026-12-21)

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
- **Pankhurst**, on a light in the sky at an Ethiopian church founding in 1456, perhaps Halley's comet. We found it
  only through a blog and have not traced the printed source.
- Tibet and Mongolia: no source found.
- **Sao Saimong Mangrai 1981**, *The Padaeng Chronicle and the Jengtung State Chronicle Translated* (University of Michigan): a "strange star" at Kengtung
  in 1574, perhaps the supernova of 1572. https://doi.org/10.3998/mpub.19301
- **Mustafa Ali**, *Künhü'l-ahbar*, reign of Selim II: probably the source of Peçevi's great star of AH 980 (the supernova of 1572), perhaps with a month and a place.
- **Storm 1888**, *Islandske Annaler indtil 1578*: the better edition of the Icelandic annals, for the comets of 1066 to 1385.
- **Brethauer 1974** on Johannes Krabbe: whether the measurements of 1604 have been used.
- **Zinner 1926**, the list of new stars that took up Richer's star of 1673 (finding 191).
- **Lodovico delle Colombe 1606**, *Discorso* on the star of 1604: open at https://archive.org/details/bub_gb_J2NvkYpRHbAC, not read; it may hold a report from Florence.
- **Warner & Warner 1984**, *Maclear & Herschel: Letters & Diaries at the Cape of Good Hope*: Maclear's letter of 28 January 1838 on Eta Carinae.
- **Beijing Astronomical Observatory 1988**, *Zhongguo gudai tianxiang jilu zongji* (Nanjing): the sections on sunspots and on uncertain records, for the words of
  Strom's stars beside the Sun (finding 244), and the comets of 1539, 1564, 1625, 1644 and 1665.
- **Hu Guang's collected works**, chapter 9: the memorial on the star of 1408, in full.
- **Hevelius 1668**, *Cometographia* (Danzig): the observer's own words on the comets of 1647, 1652 and 1661.
- **Celoria 1921**, *Sulle osservazioni di comete fatte da Paolo dal Pozzo Toscanelli* (Milan): the drawings of the comets of 1433, 1449, 1456, June 1457 and 1472.
- **Riccardo de Albis 1653** on the comet of 1652 (Rome).
- **Cornelius Gemma 1578**, *De prodigiosa specie naturaque cometae* (Antwerp): the comet of 1577 at Leuven.
- **Donato Bossi 1492**, *Chronica* (Milan): the comet of 1477.
- **Le Monnier 1741**, *Histoire céleste* (Paris): La Hire on the comet of 1678.
- **Morrill 1864**, *Sketch of a Residence*, p. 61: the comet of 1861 among the Bindal of Queensland.
- **Wellington newspapers of March 1843 and January 1845**: the great comets of those years in New Zealand. Papers Past refuses scripts; https://paperspast.natlib.govt.nz/newspapers/NZCPNA18430307.2.7
