# Sources we could not reach

Works that would fill gaps in `data/timeline.csv` but that we could not get by open routes (SciX/ADS scans,
OpenAlex, Semantic Scholar, archive.org, HathiTrust, Gallica, MDZ, NDL, KoreaScience, author and university
repositories). Only works we have not read are listed: once a work is read, its entry comes out, and the work
itself goes in the bibctl library (see `CLAUDE.md`). Each entry gives the reference, why it
matters, and where to get it.

This list is for events up to and including 1900. Sources on supernovae from 1901 on are listed at the bottom of the README of
https://github.com/astrocatalogs/sne-internal.

The page's "Literature requests" section asks readers for some of these, from `data/requests.csv`: when an entry comes
out here, take its row out there too (`tests/test_site.py` checks).

## To fetch by hand in a browser, best first

Sites that refuse our scripts, or need a login. Put PDFs, screenshots or pasted text in `papers/`; "nothing found" is a result too.
If a site shows a login that you do not have, skip the item. A finished item comes out of this list.

1. **Mededeelingen uit de journalen**, Royal Dutch Meteorological Institute, 1896 (5 minutes). A whole book of meteors, star showers, auroras, zodiacal lights and other
   sights from the logs of Dutch ships, found through a notice in the shipping weekly Hansa. Open https://books.google.com/books?id=DSEIAQAAIAAJ and use Download PDF; if that copy has no
   download, try `id=8oBCETbjLSEC`. The first edition (J. E. Cornelissen, 1867) is `id=hf9hAAAAcAAJ`. Google refuses our scripts, and the institute has no scan.
2. **Godae illok** 孤臺日錄, a private Korean diary that covers both 1592 and 1604 (10 minutes). Open
   https://db.itkc.or.kr/inLink?dataId=ITKC_BT_1443A (we built this link; if it fails, search the site for `고대일록`). Search `객성`, `客星`, `혜성`, `요성`.
   Save each entry with a star and its date. Did anyone outside the court see the stars of 1592, or the supernova of 1604?
3. **Schaefer 2023**, supplementary table (3 minutes). Open https://doi.org/10.1093/mnras/stad735, then "Supplementary data", and download the file of
   visual magnitudes of T Coronae Borealis (2,621 lines). We have Schönfeld's from the printed notes; the table adds Schmidt's and Backhouse's of 1866-1879 on the modern scale.
4. **Dutch newspapers of spring 1681** (10 minutes): https://www.delpher.nl/nl/kranten. Search `comeet`, `staartster` and `komeet`, 1 March to 30 June 1681.
   Was a comet seen about 21 April, as at Hoorn and in Vietnam?
5. **Hartford Courant**, 12 May to 30 June 1866 (10 minutes): https://www.proquest.com/hnphartfordcourant or https://www.newspapers.com/paper/hartford-courant/4465/.
   Search `Taft` with `star`, `"new star"`, `"Northern Crown"`. Was T Coronae Borealis seen before 12 May?
6. **Korean Historical Materials** (15 minutes): https://db.history.go.kr/diachronic/level.do?itemId=sa. In this series only (사료총서) search `客星`, `妖星`, `星變`. Save the
   hits of 1592-1594 and 1604-1605, above all from the diaries Swaemirok 瑣尾錄 and Gyeam illok 溪巖日錄.
7. **Trove, Eta Carinae 1842-1850** (15 minutes, then stop):
   https://trove.nla.gov.au/search/category/newspapers?keyword=%22Eta%20Argus%22&dateFrom=1842-01-01&dateTo=1850-12-31. Also try `Argus Canopus Sirius star` and `"Robur Caroli"`.
   Any comparison of its brightness with another star.
8. **Annals of King Jungjong**, 26 January 1529 (10 minutes): https://sillok.history.go.kr/id/kka_12312017_001 (we built this link; otherwise choose 23년, 12월 at
   https://sillok.history.go.kr/search/inspectionMonthList.do?id=kka). From 23년 12월 13일 to 24년 1월 20일 look for `白氣`, `長庚`, `長星`, `彗`, `星變`.
9. **Klint's omen book** (20 minutes): https://www.alvin-portal.org/alvin/view.jsf?pid=alvin-record:112185 (link not certain). The whole PDF, or the pages for 1572, 1577 and 1580 with a star or comet.
10. **Thoren, The Lord of Uraniborg** (5 minutes): https://www.google.com/search?tbm=bks&q=%22Lord+of+Uraniborg%22+Thoren+Skanderborg+%22new+star%22+1578. Search inside for
    `Skanderborg` and `Mars 1578`. Was the king's star of 1578 already known to be Mars?
11. **Seonjo sillok**, picture of the old page for 16 November 1604 (1 minute): https://sillok.history.go.kr/id/wna_13709125_001. The Mount Taebaek copy, book 101, chapter 179, leaf 8.
    The site marks these pictures as free to use with credit; ours shows only the text.
12. **Dai Nihon shiryo, the comet of 7 September 1622** (10 minutes): https://wwwap.hi.u-tokyo.ac.jp/ships/ (we have not opened this site). In the database of 大日本史料 search `彗星` for 元和八年 (1622).
    The page with Takasuke's diary (孝亮宿禰日次記) for 八月二日 is in part 12, in the section on the sky at the end of the year. Did Takasuke see the comet, where, and for how long?
13. **Pogson 1908**, Memoirs of the Royal Astronomical Society 58, introduction and Appendix I from p. xxi (10 minutes, low priority): HathiTrust or Google Books. Pogson's observations of the cluster M80 after May 1860.

## Free in a normal browser (our scripts were stopped by bot checks)

- **Two accounts of Beauchesne's voyage, 1698-1701** (BnF, Français 9097, ff. 132-170): any new star or Magellanic Cloud between February 1699
  and June 1701 (finding 269). https://gallica.bnf.fr/ark:/12148/btv1b90614954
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
- **Noël 1710**, *Observationes mathematicae et physicae in India et China factae* (Prague): the parts on comets and the zodiacal light, and perhaps new stars,
  are unread. Read so far: the star catalog, pp. 41-56, the latitudes of Goa and Bahia, pp. 34-35, and the errata, p. 133 (findings 262 and 263). It is in full view in a browser: https://books.google.com/books?id=35-M_9XlKcIC
- **Gouye 1692**, *Observations physiques et mathématiques* sent by the Jesuits from India and China: the comet seen in December 1689, pp. 77-80, and the rest of the book.
  Read so far: Noël's first list of southern stars, pp. 101-111 (finding 263). It is open at https://archive.org/details/ita-bnc-mag-00001653-001

- **Discurso astronomico on the comet of December 1689** (attributed to Valentin Estancel, seen from Pernambuco; National Library of Portugal,
  Pombalina 484, ff. 170-177): a drawing and an account of the comet's path from 6 December, for our entry of 1689. The server breaks off for our scripts:
  https://permalinkbnd.bnportugal.gov.pt/medias/fa/27/87/06/fa278706-31d5-40f7-a191-1052962ae4bf/Files/pba-484_0000.pdf#page=345

## No open copy found

- **Gouye 1688**, the first volume of the same observations, from Siam, with the notes of Antoine Thomas of 1681-82 on southern stars (cited by Frew 2004). Gallica refused our script.
- Original of a meteor entry that still lacks an excerpt: **Hayabiki nenreki taisei** (885).

- **Holwarda 1640**, *Panselenos ekleiptike diaugazousa* (Franeker): the discovery of Mira's changes, from the lunar eclipse of December 1638. We quote
  the passage from p. 197 as Hevelius printed it in 1662.
- **Koch**, *Astronomisches Jahrbuch für das Jahr 1788* (Berlin), p. 182: the discoverer's own report on R Leonis in 1782. We have only the letters that Pigott and
  the Jahrbuch printed later.
- **Harding**, *Kleine Ephemeriden* (Göttingen), volumes for 1831-1833: probably holds the discoverer's own report on R Serpentis of 1826, which Argelander and
  Schönfeld cite only by year.

## Paywalled articles (institutional login)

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
- **Aragam 1753**, *Relaçam de un prodigioso, e estupendo phenomeno visto na Cidade de Dehly* (Lisbon, Pedro Ferreira): the pamphlet
  behind the "dragon" at Delhi of 22 May 1753 (row marked unchecked). No scan found.
- **The picture of 10 February 1681 from Pressburg** (Vaquero & Vázquez 2009, fig. 6.12): its origin and its text (row marked unchecked).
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

- **Journals of Beauchesne's voyage, 1698-1701** (Service historique de la Défense, Vincennes): those of Beauchesne, De Labat (old number 5618) and
  Jost de Villefort, listed by Dahlgren 1907; any new star near the Magellanic Clouds (finding 269).
- **Log of HMS Roebuck, 1699-1701** (The National Archives, Kew, ADM 52/94): the night watches off Western Australia in
  August and September 1699, for any new star near the Magellanic Clouds (finding 266).
- **Tumanyan 1968**, *History of Armenian astronomy*; **Vsekhsvyatskij & Tumanyan 1971** (Armenian comets;
  other papers cite it as 1970, Uchenye zapiski of Yerevan State University, natural sciences, no. 3, 52-71);
  **Astapovich & Tumanyan 1969** (Armenian meteors; Scientific Works of the same university 111, 40-47): Yerevan State University, National Library of Armenia.
- **Xuan & Xia 1988**: a Chinese list of meteorite falls.
- **Okazaki & Yokoo 1983** (Việt sử lược records 1040–1225, Journal of Oriental Studies 21, 40-44, Hong Kong) and
  **Okazaki & Tanokura 2011** (*Mapping the Oriental Sky*, NAOJ, 77-81; only occultations and planets, so low value).
- **Şemdanizade**'s Ottoman chronicle, for the comets of the 18th century (Raşid is readable at MDZ,
  bsb10251825–29).
- Unpublished Babylonian diary fragments in the British Museum.

- **Barsegian & Parsamian 1990**, "Nova and Supernova Stars Observations in Armenia by Medieval Armenian Manuscripts", Soobshcheniya of the Byurakan
  Observatory 63, 92 (1990CoBAO..63...92B): new stars in Armenian manuscripts. ADS has the record and no scan; Byurakan Observatory or the National Library of Armenia.

## Needed to test our own findings (2026-12-21)

- **van Dieten 1975** (ed.), *Nicetae Choniatae Historia*, and **Magoulias 1984**, the English translation: only their notes on the omens at the revolt of Branas (finding 75).

## Regions still thin: India, Oceania, Africa, the Caucasus, Southeast Asia, the Maya

Sources for regions with few or no records, from a search on 2026-12-21.

### In print

- **Duplessis, ed. Boch 2003**, *Périple de Beauchesne à la Terre de Feu, 1698-1701* (Transboréal, ISBN 2-913955-18-5): the engineer's journal of the same voyage; any new star or Magellanic Cloud (finding 269).
- **Southern voyages of 1690-1720 that we did not find open at archive.org**: Duquesne's voyage of 1690-91 and Pouchot de Chantassin 1692 (French ships to India), Loyer 1714 (Guinea, 1701-03), and the Dutch company's servants Valentyn (1724-26), Barchewitz (1730), Worm and Böving. Any new star, comet or Magellanic Cloud (finding 270). Google Books and Gallica were not tried.
- **Two comets at Quito, 1679**: any Spanish or Ecuadorian record of them; we know them only from what a prisoner told Bartholomew Sharp in 1680 (finding 271). Not read: the minutes of the town council of Quito for 1679-1700 (we found no edition online; a study of public prayers against natural disasters at Quito, ResearchGate 354332517, is said to cite those of 1684-87 and 1697-1703), *Actas del Cabildo Colonial de Guayaquil*, vol. 5, 1670-1679 (ed. Freile Granizo; only single sessions are on Wikisource), and Hacke's manuscript of Sharp's journal (Morgan Library, MA 3310; its site blocks scripts): does it have the drawing and the year 1679?
- **Beaglehole & Beaglehole 1938**, *Ethnology of Pukapuka* (Bishop Museum Bulletin 150), fig. 55 and the text on the stars: which Magellanic Cloud is Mautonga, and any story about it (finding 265).
- **Makemson 1941**, *The Morning Star Rises*: Mahu and Mahutonga in Polynesia (finding 265).
- **Mountford 1956**, *Art, Myth and Symbolism* (Arnhem Land), pp. 481-501, and **Mountford 1976**, *Nomads of the Australian Desert*, pp. 450-460: the fires beside the Magellanic Clouds, known to us only from Johnson's list (finding 265).
- **Khoury 1983**, *As-Sufaliyya, the Poem of Sofala* (Coimbra), and **Tibbetts 1971**, *Arab Navigation in the Indian Ocean before the
  Coming of the Portuguese*: Ibn Majid on the southern stars and the two white clouds, any new star near them (finding 273).
- **Getatchew Haile 1992**, *The Mariology of Emperor Zär'a Ya'eqob of Ethiopia* (Orientalia Christiana Analecta 242), the Miracles of Mary
  from p. 149: any account of the light over Debre Berhan close to its time, with a direction or a year (finding 273).
- **Freeman-Grenville 1962**, *The East African Coast: Select Documents* (lending only at archive.org): the Kilwa chronicle and other
  texts of 1280-1605, any new star or lasting light in the south (finding 273).
- **Dekker 1990**, *Annals of Science* 47, 529 (doi 10.1080/00033799000200391), on early reports of the Magellanic Clouds: any voyage of
  1500-1600 that we have not read, and what it makes of Marco Polo's star (findings 273 and 274).
- **Recinos & Goetz 1953**, *The Annals of the Cakchiquels*: the full text, with entries to about 1604 that Brinton
  left out (in copyright).

### Paywalled, in print, or not traced

- **Bates 1921 and 1933**, "The Great Plain's edge", The Australasian, 27 August 1921, p. 418, and "'Abo' astronomy: the constellation Orion", The Sydney Morning Herald, 9 September 1933, p. 9:
  the printed story of Nyeeruna (Betelgeuse). We have the text only from her notes, in Leaman & Hamacher 2014. Both should be on https://trove.nla.gov.au, which was down on 2026-12-28.
- **Berndt & Berndt 1951**, *From Black to White in South Australia* (Cheshire), p. 223, and **1993**, *A World That Was* (Melbourne University Press): the source for Waiyungari growing brighter,
  which the versions of 1846 and 1879 lack. We have it only from Hamacher 2018. Does the text speak of the star, or of the season?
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
- **Celoria 1921**, *Sulle osservazioni di comete fatte da Paolo dal Pozzo Toscanelli* (Milan): the drawings of the comets of 1433, 1449, 1456, June 1457 and 1472.
- **Riccardo de Albis 1653** on the comet of 1652 (Rome).
- **Cornelius Gemma 1578**, *De prodigiosa specie naturaque cometae* (Antwerp): the comet of 1577 at Leuven.
- **Donato Bossi 1492**, *Chronica* (Milan): the comet of 1477.
- **Le Monnier 1741**, *Histoire céleste* (Paris): La Hire on the comet of 1678.
- **Morrill 1864**, *Sketch of a Residence*, p. 61: the comet of 1861 among the Bindal of Queensland.
- **Wellington newspapers of March 1843 and January 1845**: the great comets of those years in New Zealand. Papers Past refuses scripts; https://paperspast.natlib.govt.nz/newspapers/NZCPNA18430307.2.7
- **Struyck 1740**, *Inleiding tot de algemeene geographie*, and **Struyck 1753**, *Vervolg van de beschryving der staartsterren* (Amsterdam): comets from the journals of Dutch ships. The second is at https://babel.hathitrust.org/cgi/pt?id=mdp.39015006988854, which refuses scripts.
- **Van den Broecke 1634**, *Korte historiael ende journaelsche aenteyckeninghe* (Haarlem): the comets of 1618 in the Indies.
- **Kerguelen 1782**, *Relation de deux voyages dans les mers australes et des Indes* (Paris): a comet of August 1773 that was probably Venus.
- **Fleurieu 1773**, *Voyage fait par ordre du roi en 1768 et 1769* (Paris): the comet of 1769 from the *Isis*.
- **Annalen der Hydrographie und Maritimen Meteorologie** (Berlin), notes from German ships in volumes that we did not find online: 1880 no. XII p. 666 (aurora in the Caribbean); 1883 pp. 225-226 (the comet of 1882); 1884 no. XII p. 716 (a light at sea); 1886 no. I p. 37; 1887 no. II pp. 67, 80 and no. III p. 123 (auroras, shooting stars); 1888 no. I p. 51 and 1889 no. II p. 85 (southern lights); 1889 no. VIII p. 312 (the *Capella*); 1892 no. IV p. 150 (southern lights in the Indian Ocean, 6 March 1889), no. VII p. 258 (a luminous cloud, 9 March 1892), no. VIII p. 293, no. XI p. 388 and no. XII p. 429 (meteors).
