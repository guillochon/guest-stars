# Fact-check of rows added 2026-12-20

Sample: 40 new rows and 10 merge rows from `parts/gap_*.csv`, `parts/gap2_*.csv` and `parts/americas.csv` (622 new and 202 merge rows in all). Drawn with Python `random.seed(20261220)`. New rows were weighted toward older years (rank weight 2.0 for the oldest down to 0.5 for the newest), with at least 2 per file. The script is `scratchpad/fc/sample.py` and the sample is in `scratchpad/fc/sample.json`.

Sources checked: Oracc (SAA 8, SAA 10, ADART), Kanripo raw juan files (Hanshu, Hou Hanshu, Songshu, Weishu, Suishu, Jiu/Xin Tangshu), Obsequens, Tertullian, Gregory of Tours, Annales Bertiniani and Xantenses, the Annals of Ulster (CELT), Joshua the Stylite, the Chronicle of Edessa, Michael the Syrian (Chabot), Elias of Nisibis (Delaporte), the Anglo-Saxon Chronicle (Avalon/Ingram), and these papers: Stothers 1979, Hayakawa et al. 2019 (Assyrian aurorae), Hayakawa et al. 2017 (Zuqnin), Rodgers 1952 (scan), Dall'Olmo 1980 (scan), Maden 2020, the Silverman catalogue and notes, Hasegawa 1980 (page image), McDonough 2026, and the ADS record of Phil. Trans. 35, 453. Chinese dates were converted with sexagenary day counts and computed new moons (`kjs/cd.py`). Babylonian dates were converted with the Parker–Dubberstein table (`bab/bcal.py`).

**Tally: OK 46, MINOR 4, WRONG 0, UNVERIFIABLE 0.** In three of the OK rows a side claim could not be checked (rows 13, 39 and 49; see their notes).

| # | key | year | when | grade | note |
|---|-----|------|------|-------|------|
| 1 | x-0667-saa8-035 | -667 | May-Jun | OK | SAA 8 35 has the three red-glow omens (Sivan, east wind, height of sky); the "east wind" and "height" wording is restored. The sender is restored as "[Chief Scribe]", and Hunger and Hayakawa 2019 attribute it to Issar-šumu-ereš, 679-655 BCE. |
| 2 | x-0419-day-fireball | -419 | May 17 | OK | ADART -418A o7-8 and o12: Darius II yr 5, II/22 = May 17, 419 BCE; III/11 = Jun 3/4. Matches. |
| 3 | x-0343-meteor-i | -343 | Apr 3 | MINOR | ADART -342A o5: I/9 = Apr 3/4, 343 BCE. The text reads "was below [...]". What the meteor was below is lost, so "below it" (below the moon) is not in the text. |
| 4 | x-0267-meteor | -267 | Aug 13-15 | OK | ADART -266A r9': "flashed from Capricorn to the south", between the entries for the 23rd and the 26th; V/23-25 = Aug 13-16, 267 BCE. |
| 5 | x-95-milk | -95 | | OK | Obsequens 50 (Crassus and Scaevola consuls, 95 BCE): "Caere lacte pluit". Stothers lists it as MR (milk rain), 95 BCE. |
| 6 | x-9-duguan | -9 | Apr-May | OK | Hanshu 27: 元延四年三月隕石都關二. Month 3 is Mar 22-Apr 20 or Apr 20-May 19, 9 BCE, depending on the solstice month, so Apr-May is defensible. |
| 7 | x-91-ziwei | 91 | Oct-Nov | OK | Hou Hanshu 21: 三年九月丁卯 meteor 大如鷄子 from Ziwei SW to the Dipper handle. 丁卯 = Oct 26, 91 (could be exact). |
| 8 | x-127-venus | 127 | Mar-May | OK | Hou Hanshu 21: Yongjian 2, 2nd month 癸未 (Mar 7), 39 days; intercalary month 乙酉, 41 days, SE. Matches. |
| 9 | x-140-venus | 140 | May-Jun | OK | Hou Hanshu 21: 五年四月戊午太白晝見; 戊午 = Jun 1, 140 (could be exact). |
| 10 | x-163-venus | 163 | Dec-Jan | OK | Hou Hanshu 22: 六年十一月丁亥太白晝見; 丁亥 = Dec 27, 163 (could be exact). |
| 11 | x-aw-212-carthage | 212 | | OK | Tertullian, Ad Scap. 3: "ignes qui super muros Carthaginis proxime pependerunt per noctem". Stothers lists 212? as SF?. |
| 12 | x-430-boat-meteor | 430 | Dec-Jan | OK | Songshu 26 (Yuanjia 7) and Weishu 105 (Shenjia 3): 十二月丙戌, head like a jar, tail 20+ zhang, boat of tens of hu, red, lit faces, Tianchuan to Kui to Bi. 丙戌 (Dec 4 or Feb 2) is not in month 12 (Dec 31-Jan 28). |
| 13 | x-500-spear | 500 | Jan | MINOR | Joshua 37 (under Sel. 811 = 499/500): "in the exact southwest corner (of the heavens)", so "low" is not in the text. Edessa 76 (An. 810, January) and Zuqnin (Hayakawa 2017) check out. The Jacob of Edessa claim was not checked. |
| 14 | x-578-moon | 578 | Jan 8 | OK | Suishu 21: 十二月癸丑 meteor 大如月, west, with sound, 蛇行屈曲, 光照地; 戊辰平旦 red three-dou meteor from Ziwei 凝著天. 癸丑 = Jan 8, 戊辰 = Jan 23, 578. |
| 15 | x-584-gregory-column | 584 | | OK | Gregory, Hist. 7.11: mensis decimus; "pharus magna per caelum discurrens" before dawn, radii, a fiery column in the north for two hours with a great star above. |
| 16 | x-628-xiazhou | 628 | | OK | Xin Tangshu 32: 貞觀二年天狗隕于夏州城中. |
| 17 | x-653-fengyi | 653 | Sep 17 | OK | Xin Tangshu 36: 永徽四年八月己亥, 18 stones at Tongzhou Fengyi, light, thunder; Jiu Tangshu 37: Gaozong asks Yu Zhining. 己亥 = Sep 17 (JTS gives the "20th day", a one-day difference). |
| 18 | x-744-dust | 744 | Mar-Apr | OK | Michael 11.22 (Chabot II, 507): dust from early adar to mid nisan, hiding the sun toward the ninth hour. Chabot's note points to Theophanes ("ad ann. 735" in the incarnation era = AM 6235 = 742/3), which supports "may be 743". |
| 19 | x-767-daytime | 767 | Oct 15 | OK | Xin Tangshu 32: 大歴二年九月乙丑, by day, one-dou vessel, yellow, tail 6+ zhang, from the S, vanished NE; JTS 36 has the same (one-sheng, 60-70 chi). 乙丑 = Oct 15. |
| 20 | x-774-asc-red-cross | 774 | | OK | ASC 774: "appeared in the heavens a red crucifix, after sunset". Usoskin 2013 discusses the ASC (the body text matches "Anglo-Saxon"). |
| 21 | x-aw-841-yr | 841 | | OK | Silverman: 841, Europe, NEW (Newton) 713. |
| 22 | x-859-bertin-aurora | 859 | Aug-Oct | OK | Ann. Bert. 859: "Acies in coelo mense Augusto, Septembri et Octobri ... diurna claritas ab oriente usque in septentrionem ... columnae sanguineae". Link has it for Aug, Sep and Oct, France. |
| 23 | x-897-egypt-red | 897 | May 5 | OK | Elias (Delaporte), AH 284: Thursday 28 Rabi I, darkness in Egypt from the 9th hour to evening, a red sky, faces and walls looked red (Abu Ga'far and Tabari). May 5, 897 was a Thursday. |
| 24 | x-aw-918-0201 | 918 | Feb 1 | OK | Silverman: 918-02-01, France, LIN; Dall'Olmo 1980 p.16 lists 1 Feb 918 among the multicolored accounts. |
| 25 | x-aw-931-baghdad | 931 | Nov 9 | OK | Maden 2020 table no. 10: 9 Nov 931, Baghdad, intense red glow (Basurah 2006). |
| 26 | x-aw-965-yr | 965 | | OK | Silverman: 965, Europe, NEW. |
| 27 | x-aw-975-yr | 975 | | OK | Silverman: 975, Constantinople, NEW. It may be Newton reading the great comet of 975 as an aurora, but the row only says "listed". |
| 28 | x-aw-1008-1031 | 1008 | Oct 31 | OK | Silverman: 1008-10-31, Germany, LIN. |
| 29 | x-1098-asc-burning-sky | 1098 | Sep | OK | ASC 1098: "Before Michaelmas the heaven was of such an hue, as if it were burning, nearly all the night." |
| 30 | x-1173-annals-night-fire | 1173 | Feb 10 | OK | AU 1173.2: 4th of the Ides (10th) of February, night lit from nocturn to cockcrow, mass of fire went south-east. (The source's "6th feria" is Feb 9; this is internal to the source.) |
| 31 | x-aw-1238-yr | 1238 | | OK | Silverman: 1238, Germany, LIN; Dall'Olmo 1980 p.16 lists 1238 among the multicolored accounts. |
| 32 | x-aw-1263-jul | 1263 | Jul 29 | OK | Silverman notes (Britton): Matthew of Westminster, 4th kal. Aug., "very stupendous and wonderful sign ... in the northern parts about midnight"; Link 1263-07-29 England. |
| 33 | x-aw-1309-0226 | 1309 | Feb 26 | OK | Silverman: 1309-02-26, Germany, LIN. |
| 34 | x-aw-1347-0125 | 1347 | Jan 25 | OK | Silverman: 1347-01-25, Alessandria, Italy, DAL (Dall'Olmo 1979). |
| 35 | x-aw-1529-jan | 1529 | Jan 9 | OK | Silverman notes: Hellmann p.56, 82; cited in the pamphlet on Dec 28, 1561 (9-10 p.m.) and the one on Aug 27, 1581 (10 p.m.). |
| 36 | x-1539-nahua-comet | 1539 | | MINOR | McDonough: comet in 1539 (CTR 45v), mortuary bundle in 1540, but "the associated name-glyph does not correspond to Huanitzin's traditional banner glyph". The row drops that caveat. Hasegawa no. 906: 1539 Apr 30, C, K, J, E is correct (checked on the page image). |
| 37 | x-1564-nahua-smoking-star | 1564 | May-Jul | OK | McDonough quoting the Anales de Juan Bautista (Reyes García 2001, 234-235): a star smoked for three months from May, for the death of Viceroy Velasco. Hasegawa no. 921 is 1564, E. |
| 38 | x-aw-1580-sep | 1580 | Sep 10 | OK | Silverman notes: Hellmann, Eisleben, the Mark, Prague, Augsburg, Bohemia; blood-red and white rays from 7 to midnight. The Maestlin/Backnang statement comes from "Jeremiah, Nature 3 (1870)" as cited by Silverman, which is not in the source field. |
| 39 | x-am-1726-oct | 1726 | Oct 19 | OK | Phil. Trans. 35, 453 is "Extract of Several Letters ... from Different Parts of Europe, Relating to the Aurora Borealis Seen Oct. 19 N.S. 1726"; Silverman/Hartwig has it as far south as Portugal. The Florence, Milan, Bologna and Campagna details could not be read (no full text). |
| 40 | x-am-1892-feb | 1892 | Feb 13 | OK | Silverman catalogue: 1892-02-13 Micco, Florida, and Italy. |
| 41 | merge:-650:Sun dimmed for hours | -650 | | OK | SAA 10 104 (Akkullanu group, nos. 84-108): opens "[If a star] flashes ..." and "If a star flashes in the daytime"; the beginning is broken. |
| 42 | merge:461:A great many meteors | 461 | | MINOR | Songshu 26 (Daming 5, 3rd month): 有流星數千萬, literally "several thousand ten-thousands", not "thousands". The rest matches (long and short, large and small, all went west until dawn). |
| 43 | merge:743:Sign in the north | 743 | | OK | Rodgers 1952 p.180: Cedrenus comets include 743 (Theophanes has 742, 744). Rodgers gives only the year list. |
| 44 | merge:813:Comet like two moons joined | 813 | | OK | Rodgers p.180: 813 in Theophanes, Symeon Magister and Zonaras; p.178: Genesius, "comet 822", two moons joined, the revolt of Thomas. |
| 45 | merge:837:Halley's comet | 837 | | OK | Ann. Xant. 837: "Ingens turbo ventorum ... stella cometes ... in oriente ... quasi per tres cubitos". |
| 46 | merge:839:Broom star at Yulin | 839 | | OK | Dall'Olmo 1980 p.23 and n.35 (Ruodolphi Fuldenses Annales, MGH SS i 361): February 839, a comet in Aries, "caelum rubuit" at night, "igniculi instar stellarum" for many nights. |
| 47 | merge:840:Battle lines on two nights | 840 | | OK | Silverman: Link 840-03 and 840-03-29, Germany. |
| 48 | merge:975:Broom star at Liu for 83 days | 975 | | OK | ASC 975: Edgar dies; "during harvest, appeared 'cometa' the star". |
| 49 | merge:992:The whole sky red three times | 992 | | OK | Link 992-10-21, Germany (Silverman) checks out. The Annalista Saxo text was not checked. |
| 50 | merge:1066:Halley's comet | 1066 | | OK | Rodgers p.179: Attaleiates, May, bright as the full moon, set with the sun, smoky tail, extended eastward, 40 days; p.180 lists Scylitzes (1066), Zonaras (Annales 1066) and Glycas (1066). |

## Corrections for the MINOR rows

**Row 3, x-0343-meteor-i:** year -343, when `Apr 3` (unchanged). Detail:
> Diary for year 16 of Artaxerxes III, month I, night of the 9th: the moon stood near ε Leonis inside a halo, and a meteor that became very bright was seen below something whose name is lost in a break.

**Row 13, x-500-spear:** year 500, when `Jan` (unchanged). Detail (drops "low"):
> Joshua the Stylite saw a sign like a spear in the exact south-west of the sky in January; some called it the besom of destruction, others the spear of war. Jacob of Edessa notes a comet in the 10th year of Anastasius, and the Chronicle of Zuqnin copies the account with a drawing. The Chronicle of Edessa puts it in January 499, which would fit the Chinese comet of December 498.

**Row 36, x-1539-nahua-comet:** year 1539, when `Apr-May` (optional; Hasegawa's discovery date is Apr 30, 1539). Detail:
> The Codex Telleriano-Remensis (f. 45v) paints a comet under 8 Reed (1539); the next year shows a mortuary bundle that McDonough takes for don Diego de Alvarado Huanitzin, ruler of Tenochtitlan, though its name glyph is not his usual one. A comet was followed in China, Korea, Japan and Europe from Apr 30, 1539 (Hasegawa 1980 no. 906).

**Row 42, merge:461:A great many meteors:** merge text:
> Songshu 26: countless meteors (literally "several thousand ten-thousands"), long and short, large and small, all flowed west until dawn in the 3rd month.

## Optional tightening (not errors)
- Row 7, x-91-ziwei: when `Oct 26` (丁卯 of month 9, Yongyuan 3).
- Row 9, x-140-venus: when `Jun 1` (戊午 of month 4, Yonghe 5).
- Row 10, x-163-venus: when `Dec 27` (丁亥 of month 11, Yanxi 6).
- Row 38, x-aw-1580-sep: add "Jeremiah 1870 (Nature 3)" to the source field for the Maestlin/Backnang sentence, or drop the sentence.
- Row 27, x-aw-975-yr: Newton's Constantinople "aurora" of 975 may be the great comet of that year. Consider adding a note.
- Side observation, outside the sample: the merge text for 1737 Dec 16 says "Yau dates to 1738 Dec 16" while the row is in 1737. Worth a look.
