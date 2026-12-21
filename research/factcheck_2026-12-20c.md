# Third fact-check, 2026-12-20

Every row of data/timeline.csv was read, split into eight slices; about 1,700 rows were checked closely against Ho 1962, Hasegawa 1980, Yau 1988, the Goryeosa and Chinese dynastic histories (Wikisource, Kanripo), Pingré, Cook 1999, Dall'Olmo and others, with the lunar-date converter. About 215 field fixes were applied (merge.py, fc3 fixes). Two global corrections followed: Goryeosa astronomy citations after 1146 now cite juan 48 (to 1274) or 49 (from 1275), not Ho's 47; and nine rows whose Western months did not match the lunar month in the text were corrected. The slice reports follow.


---

## Fact-check, slice 0 (rows #0-#458, 687 BCE to 374 CE)

All 459 rows were read. Fixes are in `fixes0.csv` (45 lines, 29 rows). Every `old` string was checked by script against the dump (exact substring, or whole value for year/when/title).

Sources used: the Kanripo corpus in `corpus/` (Hanshu KR2a0007, Shiji Jijie KR2a0002, Hou Hanshu KR2a0009, Sanguozhi KR2a0012, Jinshu KR2a0015, Samguk sagi `corpus/samguk`); Ho 1962 (layout/ho.txt); Hasegawa 1980 Table 1 (layout/hasegawa.txt); Yau 1988 App. V; Barrett 1978 (PDF pages 86-102); Ramsey 2007 Table 1 (pdftotext); Imoto & Hasegawa 1958 Tables 1-2 (PDF pages 134-139); LEADS.md (Swift-Tuttle); sxtwl converter and a JDN cyclic-day script (`fc3w0/`, `fc3/jd0.py`).

## Rows checked closely

| row | year | title | verdict | note |
|---|---|---|---|---|
| 0 | -687 | Stars fell like rain | FIXED | Hasegawa -626 = 627 BCE (one cycle after 687); when "4th month" -> Mar 23 (I&H no. 4). |
| 8 | -645 | Five stones fell in Song | FIXED | Repeated YWY date sentence removed. 戊申 = Dec 24, 645 BCE checked. |
| 9 | -633 | Broom star before the battle of Chengpu | FIXED | Chengpu was 632 BCE; Ho (and Hasegawa) wrongly put it a year earlier. |
| 15 | -516 | Broom star in Qi | FIXED | Duke Zhuang -> Duke Jing (Ho's slip; Zhuang reigned 553-548). |
| 17, 22, 28, 38, 48, 49, 51, 54, 55, 56, 62 | | Shiji/Zhou comets | OK | Reign years checked against Ho nos 9-22. |
| 21-44, 57-90, 116-117, 123, 134, 149-160, 170-190, 194, 197, 202, 205, 218, 222, 240, 247, 250, 254, 257, 262, 266, 289, 297, 305, 315, 334, 344, 355, 440, 448, 452, 453 | | Greco-Roman rows | OK | Barrett and Ramsey catalog numbers and dates all match (Barrett 1-52, Ramsey 1-46 and app. 1a-19a). |
| 37 | -370 | Faint tail on a star in the Dog | FIXED | Hasegawa -370 = 371 BCE. |
| 69, 97, 98, 102, 104, 105, 120, 121, 122, 135, 146, 169, 172, 174, 175, 180, 182, 184, 186, 192, 195, 211, 214 | | Hanshu records | OK | Text checked in corpus KR2a0007 juan 26-27. #97 (158 BCE) and #102 (154 BCE) are two separate tiangou over Liang. |
| 111, 161, 171, 191, 195, 198, 199, 201, 203, 211, 212 | | Hanshu cyclic dates | OK | Converted; all fall in the stated month and match the when field. |
| 133 | -120 | Bushy star in the east | OK | Hanshu 6: 三年春有星孛于東方. |
| 145, 147 | -110, -108 | Heyun / Hegu | FIXED | The star is Heshu 河戍 (Hanshu 26, Shiji 27, Ho no. 45). |
| 171 | -74 | A star like the moon | FIXED | Empty trailing source entry. 甲申 = Apr 7, 74 BCE checked. |
| 175, 332 | -69, 188 | Swift-Tuttle | OK | Perihelia 27 Aug 69 BCE and 10 Jul 188 (LEADS.md, JPL); Ho dates Jul 23 / Aug 20, 69 BCE. |
| 193 | -32 | Flames in the north-west | OK | Hanshu 27 建始元年四月辛丑 = May 13, 32 BCE (Yau prints "6th year", a slip). |
| 203 | -15 | Stars fell like rain | OK | 癸未 = Mar 27; I&H give Mar 26 (row says so). |
| 206 | -12 | Red-white fireball | FIXED | 丁酉 = May 24, not May 23. |
| 231, 235, 244, 251, 272, 274, 280, 282, 284, 287, 290, 298, 301, 303, 306, 308, 312, 316, 318, 319, 323 | | Hou Hanshu cyclic dates | OK | All converted; fall in the stated months. |
| 239, 241 | 54 | both cite Ho no. 70 | OK | Ho no. 70 covers the Chinese comet and the Silla record together. |
| 245, 265, 268, 291, 296, 307, 309, 343, 369, 381 | | Silla records | OK | Checked in samguk/sg01-02. |
| 237, 310, 313, 326, 327, 354, 232, 329, 344 | | Goguryeo/Baekje | OK | Checked in samguk/sg14-16, sg23. |
| 249-300 | | Hou Hanshu comets | OK | Dates match Ho nos 72-99. |
| 277 | 104 | Stars fell like rain | FIXED | when winter -> Feb-Mar (Samguk sagi: spring, 1st month). |
| 294 | 127 | White vapor from Beilao to Nandou | FIXED | Record is in the Gujin zhu note to Hou Hanshu 21, not Hou Hanshu 28. |
| 299 | 132 | Guest star with a ray at Qianniu | FIXED | Repeated sentence about Ho no. 98. |
| 328 | 185 | SN 185 | OK | Ho: to the 6th month of the next year, so "at least eight months" holds. |
| 331, 332, 334, 337, 342, 344, 345, 346, 350, 355 | 188-218 | Hou Hanshu 20 | FIXED | These records are in the third part of the treatise (juan 22 in this timeline's numbering), as are #322-#326. |
| 340 | 195 | Red vapor through Zigong | OK | Hou Hanshu 9 is Xiandi's annal. |
| 356-458 | | Hasegawa-based Jin rows | OK (spot) | Dates and regions agree with Hasegawa nos 205-263; spot-checked #356, #358, #359, #362 cyclic days. |
| 361 | 235 | A stone fell at Shouguang | FIXED | 乙亥 = Apr 1, which falls in the 2nd month; the annal lists it after the 1st-month entries. |
| 388 | 269 | Bushy star in Ziwei | FIXED | Removed "First seen in Virgo" (Ziwei is circumpolar; Virgo is Hasegawa's region). |
| 403 | 288 | Stars fell like rain | FIXED | Duplicate "Jinshu" citation. 壬子 = Sep 26 checked. |
| 408, 410 | 299, 300 | Goguryeo records | FIXED | Samguk sagi 5 -> 17 (Ho cites the part number of the Goguryeo annals). |
| 417 | 304 | A star fell with a sound | OK | 乙丑 = Sep 15. |
| 435 | 329 | Sky split in the north-west | FIXED | Jinshu 9 -> Jinshu 7 (annal of Emperor Cheng). |
| 453 | 363 | Torch seen by Julian | FIXED | when spring -> Jun. |
| 457, 458 | 374 | Halley / Tianshi | OK | Ho no. 175: Mar 4, Apr 2, Nov 19; Halley perihelion Feb 374. |

## DOUBT items

1. **#336 vs #338 (193).** Both describe Dio's three stars around the sun at Didius Julianus's entrance sacrifices. #338 puts it in March (Julianus became emperor on 28 March), #336 says "April or May" after Pingré and Hasegawa. Dio 74.14.4 with Loeb notes would settle the day.
2. **#376 / #377 (254 Dec).** The same Jinshu 13 white vapor beside Nandou appears twice, once as a comet (Ho, Hasegawa) and once as an aurora (Yau). Whether to merge is an editorial choice.
3. **#123 (-134) and #134 (-120).** The rows use the years of Mithridates' birth and accession; Barrett puts them at 134 and 119, Ramsey at 135 and 119. Not changed.
4. **#10 (-618).** Fréret's "619 or 618 BCE" could not be checked; Hasegawa no. 24 is -619 (= 620 BCE).
5. **#8.** The Siku Shiji Jijie (corpus KR2a0002_038) reads 襄公五年 where the standard text has 七年 for the Song star fall. The row follows the standard text. A Zhonghua edition would confirm.
6. **#362 (236).** Ho reads Dachen 大辰 as Polaris; the usual meaning is Antares, but Antares was near the sun in late November, so Ho's reading is plausible. Hasegawa gives UMa.
7. **Days not in the stated month** (row text is right, not flagged in the rows): #172 三月丙戌 (74 BCE), #210 正月辛未 (8 BCE), #231 三月癸卯 (34), #243 十月戊子 (57), #273 十二月己卯 (95), #317 三月癸亥 (164), #321 八月辛未 (173). A note like the one in #234 could be added.

## Lead (not a fix)

Jinshu 8 (Aidi annal), Shengping 5 (361), 8th month, day jimao: at night the sky split open several zhang wide, with a sound like thunder (八月己卯夜天裂廣數丈有聲如雷; corpus KR2a0015_008 line 254). The timeline has no 361 row.

---

## Fact-check, slice 1 (rows 459-914, years 375-797)

456 rows read. Method:
- Every exactly dated row was converted to a lunar month and cyclic day with sxtwl, and the cyclic day was searched in the primary texts: Jinshu, Songshu, Nan Qi shu, Weishu, Suishu from `corpus/`, and Jiu/Xin Tangshu, Beishi, Nanshi and Chenshu fetched from Kanripo into `fc3/w1/`.
- Every Korean or Japanese month in a detail was converted and checked against `when`.
- Hasegawa numbers, country columns and Pingré pages were checked on the PDF pages (pp. 69-72).
- Yau App. V entries nos. 31-81 were read in full. Imoto & Hasegawa Table 1 was checked on the PDF scan.

## Rows checked closely

| row | year | title | verdict | note |
|---|---|---|---|---|
| 459 | 375 | Comets before the death of Valentinian | OK | Ramsey's table confirms Barrett dated it 364. |
| 462 | 381 | Running star with a sound like thunder | OK | Songshu 25: 太元六年十月乙卯 = Nov 20. |
| 466 | 388 | Celestial dog fell in the northeast | OK | Day wuchen of the intercalary 1st month = Mar 1. |
| 468 | 390 | White bushy star at Beihe | OK | Jinshu 9: 七月丁巳. |
| 476 | 398 | Great star fell in the army camp | FIXED | when Sep-Oct to Sep: the 8th month was Aug 29-Sep 26. |
| 477, 479, 480 | 400-401 | Kui / Guansuo / many stars west | OK | Jinshu 10 and 13, cyclic days match. |
| 488-503 | 414-423 | Comets of 414-423 | OK | Dates match Ho and the Jinshu, Songshu and Weishu texts. Ho 198 prints 473, as the row says. |
| 505, 507, 513, 515 | 424-433 | Weishu meteors | OK | |
| 506 | 426 | Dark vapor in the south-east | OK | Weishu 112's Shiguang 2 lacks the day jiayin in its 1st month, so Yau's 426 stands. |
| 510, 514, 518, 519, 520, 523, 538, 547 | 430-461 | | OK | Cyclic days found in the texts. |
| 522 | 441 | Yellow light shining at night | OK | Yau gives day renchen. The Kanripo Songshu 34 has no day, but it is not contradicted. |
| 542 | 459 | Comet in France listed by Pingré | FIXED | Source said p. 313. Hasegawa has P314, as the detail says. |
| 546 | 460 | Eight flickering clouds | FIXED | when Dec to Dec-Jan: the 12th month was Dec 29-Jan 26. |
| 556-587 | 466-492 | Songshu, Nan Qi shu and Weishu vapors and meteors | OK | |
| 577 | 483 | Stars fell like a rainbow | FIXED | Weishu has Taihe 7, 10th month, day jihai. I&H's Jan 18, 483 lies in Taihe 6 and is a jiachen day. when is now Nov-Dec, and Weishu 105 is added. |
| 594-632 | 501-538 | Weishu meteors | OK | |
| 600 | 511 | Meteor rumbling from Zhang to Shen | OK | The narrative context is Yongping (511). 515 has no day wuxu in its 1st month. |
| 623 | 532 | Stars fell like rain | OK | Suishu 21: 四年七月甲辰 = Aug 28. |
| 625 | 533 | Long star of 533 | OK | Ho lists Williams' Jan 16, 532 for revision. |
| 627 | 535 | Bushy star at Taiwei | FIXED | when Apr to Apr-May. |
| 634, 645, 647, 652, 653, 656, 657, 668, 669, 674, 680, 686, 687, 693, 701, 706 | 539-595 | Suishu, Chenshu and Zhoushu records | OK | |
| 641 | 555 | Venus seen by day | FIXED | when Dec-Jan to Dec. |
| 650, 667, 702 | 564-588 | Chenshu records | OK | Chenshu 3, 5 and 6. |
| 691 | 584 | Sky opened with a sound like thunder | FIXED | Day wuwu is Feb 11, 584, not Jan 11. Yau skipped the intercalary month. |
| 698 | 586 | Stars fell like rain | FIXED | when Jun-Jul to May-Jun. |
| 710 | 599 | Comet seen in Syria | FIXED | cultures Byzantium to Syria, per Hasegawa's country column. |
| 722, 724, 729-736 | 607-620 | Suishu, Beishi and Xin Tangshu records | OK | |
| 738-836 | 626-738 | Jiu Tangshu comets | OK | JTS gives lunar day numbers, and all of them match. |
| 748 | 640 | The sun had no light for three days | FIXED | when Oct-Nov to Sep-Oct. |
| 767 | 664 | A star fell north of the capital | FIXED | when Apr-May to Apr. |
| 776 | 673 | Great star fell at Hwangnyongsa | FIXED | when Feb-Mar to Jan-Feb. |
| 682 | 581 | Stars fell like rain | FIXED | Removed a sentence that repeated the one before it. |
| 787 | 681 | Celestial dog fell in the southwest | FIXED | when Jun-Aug to Jun-Jul (6th month). |
| 791 | 684 | Halley's comet | FIXED | Removed a repeated Michael the Syrian clause and kept its Elul date. |
| 795, 796, 753, 903, 892 | | I&H meteor dates | OK | Checked on the I&H Table 1 scan. |
| 820 | 716 | Meteor passed the moon | FIXED | when Feb-Mar to Feb. |
| 822 | 718 | A great meteor from Mao to Andromeda | FIXED | when Nov-Dec to Nov. |
| 823 | 719 | Comet in Sagittarius reported in Europe | FIXED | Detail said p. 335. Hasegawa has P334. |
| 835 | 737 | Meteor entered Taiwei | FIXED | when Oct-Nov to Oct. |
| 844, 856, 859, 860, 872, 878, 880, 883, 886, 902, 913 | 744-796 | Tang records | OK | |
| 801, 821, 824, 825, 845, 890, 901 | 702-781 | Shoku Nihongi cyclic days | OK | |
| 874 | 765 | Stars flew like rain | FIXED | Xin Tangshu's 12th month day bingyin is Dec 30, 764. I&H give Dec 31. |
| 876 | 765 | Meteor at Xin as the king died | FIXED | when Jul-Aug to Jun-Jul. |
| 879 | 767 | Three stars fell in the palace court | FIXED | when Aug-Sep to Aug. |
| 882 | 768 | Great star fell south of Hwangnyongsa | FIXED | when Jul-Aug to Jun-Jul. |
| 891 | 773 | Long star at Shen | FIXED | JTS and XTS both have day bingyin, Jan 17. Ho misread JTS's jiazi, which is the Venus entry two days earlier. |
| 896 | 775 | A falling star visible until sunrise | FIXED | Removed a duplicated sentence. |
| 908 | 787 | Venus seen by day | FIXED | when Jun-Jul to May-Jun. |
| 590, 595 | 499, 502 | Edessa dates | OK | Oct 23, 499 was a Saturday. Aug 23, 502 was a Friday. |
| 684 | 582 | Two fires in the sky at Soissons on Easter | OK | Easter 582 = Mar 29 (Sunday). |
| 461-737 | | Hasegawa numbers, dates, countries, P pages | OK | Checked on pp. 69-72, except the two page fixes and the culture fix above. |

## Doubts not settled

- **#528 and #531 (451/452), and #529:** both rows cite "Hydatius 151", one for the comet of 451 and one for the signs at Easter 452. One number is probably wrong under Burgess's numbering, but the Burgess 1993 edition was not available to check.
- **#803 (706, Jul 16):** the year is 706, but the detail dates the shower to 16 July of Seleucid 1019 (708). Cook 1999 no. 4 would settle which year he gives.
- **#778 (674 Mar 31):** Roman Easter 674 was Apr 2, so the "night before Easter" would be Apr 1. The Annals of Ulster may mean the Friday before Easter (Mar 31), which would make the date right but the detail's wording loose. The AU text was not reread.
- **#529 (451 Apr 3):** Newton's "4 April 450" was not checked.
- **#744 (635):** the 1st month of 635 was Jan 24-Feb 22, so `Feb` is acceptable. The detail's "3rd month (April)" was really Mar 24-Apr 22. Left as is.
- **A pattern:** the Korean Samguk sagi meteor and sky rows written as Silla or Baekje annals often have `when` shifted one month late (13 rows fixed). The same writer's rows in other slices are worth checking.

---

## Fact-check report, slice 2 (rows #915-#1372, years 798-1019)

I read all 458 rows. Fixes are in `fixes2.csv` (11 lines on 11 rows).

## Rows checked closely

| row | year | title | verdict | note |
|---|---|---|---|---|
| 917 | 801 | Stars fell like rain | FIXED | 9th month of Aejang 2 = Oct 11 to Nov 9, 801; the `when` was Sep-Oct. |
| 918 | 805 | Great star fell in the afternoon | OK | Enryaku 24, 1st month, renchen = Feb 24, 805. |
| 919 | 807 | Battle lines in the sky after an eclipse | OK | Lunar eclipse of Feb 26, 807 (ARF). |
| 922 | 809 | Comet with a conjunction of Saturn and Jupiter | OK | Pingré p. 337-338. |
| 923 | 809 | Venus seen by day | FIXED | 9th month of Daido 4 = Oct 13 to Nov 10; `when` Oct -> Oct-Nov. |
| 928 | 813 | Comet like two moons joined | OK | Pingré p. 337-338. |
| 929 | 814 | Broom star in the east | OK | Ho no. 281 really cites Ennin's diary (Reischauer p. 312). |
| 931 | 815 | Long star in Taiwei | OK | Ho no. 282; Samguk sagi Sep 7, 815. |
| 932 | 817 | Broom star south of Bi | OK | ARF 817: "cometes in signo Agitatoris" (Charioteer), eclipse on the Nones of February. Pingré instead has Sagittarius, from the Astronomer. |
| 936, 946, 958 | 818-830 | Pingré-only comets | OK | Checked against the page image of Pingré p. 339 (sources Lub., Alst., Hév., Zahn; Lavater after Seussanus). |
| 937, 938 | 821 | Bushy star at Yi; broom star at Mao | OK | Ho nos. 284, 285. The 6th month of 821 = Jul 3 to Aug 1. |
| 941, 942 | 822 | Meteors with faulty days | FIXED | `when` should cover the whole lunar month (Apr-May, Jul-Aug). |
| 944 | 823 | Meteor from Tianshi | OK | 4th month, day 12 of 823 = May 25. |
| 953 | 827 | Venus seen by day | FIXED | 8th month of 827 = Aug 26 to Sep 24; the `when` was Sep-Oct. |
| 964 | 836 | Bushy star in the east | OK | 6th month = Jul 17 to Aug 15. |
| 966-969 | 837 | Halley 837 and the three guest stars | OK | Ho no. 291 (CTS/HTS text, the Apr 29, May 3, Jun 26 and Jul 17 dates); Japan Apr 12. |
| 970 | 837 | A star fell; alarm in Raqqa | OK | Cook no. 17, 6 Rabi II = Mar 19. |
| 971 | 837 | Meteor with hundreds of small stars | OK | 9th month = Oct 4 to Nov 1, so Oct is close enough. |
| 973, 975, 976 | 838-839 | Comets of 838-839 | OK | Ho no. 292; Seleucid 1149 = 837/838. |
| 974, 980, 986 | 838-840 | Xanten annals | OK | Checked against the Latin text (dragon fire 838; VIII Kal. Apr. 839; eclipse of May 840). |
| 978, 984 | 839, 840 | Cook nos. 18, 19 | OK | |
| 989 | 841 | Broom star into Ziwei | OK | Ho no. 296. |
| 999 | 843 | Red sun without light | OK | Jowa 10, 5th month, day 1 = Jun 2. |
| 1004 | 847 | Stars fell all night | OK | AH 233 starts Aug 17, 847. |
| 1012, 1017 | 851, 855 | Cook nos. 20, 21 | OK | |
| 1021 | 858 | Comet at the death of Pope Benedict III | FIXED | Pingré's source is Ptolemy of Lucca, not Flodoard. |
| 1037 | 864 | Yellowish-white broom star at Lou | OK | Ho no. 300 and Hasegawa no. 469 (Hasegawa does print Peg). |
| 1046, 1047, 1048 | 868 | 868 comets and guest star | OK | Ho nos. 301-303. |
| 1050 | 869 | Comet in the north and west | OK | The Xanten text says "XV. Kal. Martii, id est nocte sancta septuagesimae" (Feb 15). Easter 869 was Apr 3, so true Septuagesima was Jan 30. The row follows the text. |
| 1066 | 875 | Red broom star | OK | Ho no. 306. |
| 1078 | 877 | Comet in Libra | OK | Charles the Bald died Oct 6, 877. |
| 1084 | 879 | A great red glow all night | OK | Oct 10, 879 was a Saturday; AH 256 Safar 21 = Jan 28, 870. |
| 1110-1113 | 891-893 | Comets of 891-893 | OK | Ho nos. 312-315 (Ho does number 892 before 891); 28 Muharram 278 = May 12 or 13. |
| 1120 | 897 | Darkness and a red sky over Egypt | OK | 28 Rabi I 284 = Thursday May 5, 897. |
| 1122, 1125, 1137 | 898-904 | Pingré comets | OK | Pingré p. 352. The 904 date rests on the baptism of Constantine VII (Pingré puts it on Jan 6, 905), and the row's "near the baptism" paraphrase is fair. |
| 1124 | 899 | Meteors from the pole | DOUBT | See below. |
| 1128-1175 | 901-925 | Cook nos. 23-34 | OK | All dates and wording match Cook's pages. |
| 1139 | 905 | Blood-red star | OK | Regino 905: "in mense Maio cometae stella apparuit"; 11 Rajab 292 = Sunday May 19. |
| 1153 | 913 | Stars scattered toward Khurasan | OK | Feb 3, 913 was a Wednesday; Dall'Olmo gives Feb 13. |
| 1185 | 929 | A great falling star | OK | 29 Dhu al-Qa'da 317 = Jan 3, 930. |
| 1195 | 934 | Broom star at Xu and Wei | OK | "Xu Tangshu 14" is Ho's source (the Hsü Thang Shu). |
| 1200 | 935 | Stars shooting as never before | OK | 6 Jumada II 323 = May 13, 935. |
| 1207 | 939 | Comet after the eclipse | OK | Jul 19, 939 was a Friday. |
| 1208 | 939 | Red vapor across the sky | OK | Yau no. 102 does cite the Azuma kagami (a retrospective mention). |
| 1209-1264 | 939-975 | Cook nos. 37-45 | OK | |
| 1210 | 939 | The sun blood-red | FIXED | McCarthy & Breen dated the eruption to 939. "Spring" comes from later ice-core work. |
| 1217 | 942 | Fire-red glow over Cordoba | OK | Apr 27, 942 was a Wednesday, so the night before Thursday. |
| 1222 | 945 | Globe of light like a town | FIXED | "Like a town" belongs to Dall'Olmo's 1101 record. Title changed. |
| 1229, 1302, 1166, 1189, 1196, 1132, 1062, 1052 | | Dall'Olmo 1978 meteors | OK | Checked against Dall'Olmo 1978 pp. 126-128. |
| 1248 | 966 | A slanting meteor | OK | 18 Rajab 355 = Tuesday Jul 10, 966. |
| 1263 | 974 | Meteor broke apart | FIXED | `when` Oct -> Sep-Oct. |
| 1273 | 981 | Comet in autumn at Rome | FIXED | Benedict VII was elected in October 974, not March 975. |
| 1275, 1287, 1289 | 983-989 | Cook nos. 46-47; al-Maqrizi | OK | 17 Dhu al-Hijja 378 = Mar 28; 2 Muharram 379 = Apr 12, 989. |
| 1277 | 985 | Comet reported at Rome | OK | The row paraphrases Pingré, who himself conflates the "son of Leo" and "son of Robert" Johns. |
| 1291 | 990 | Comet in the north | OK | Pingré p. 359. |
| 1292 | 990 | A star like a great minaret | OK | 23 Rajab 380 = Thursday Oct 16, 990. |
| 1293 | 990 | Meteor fell with a sound like a falling wall | OK | 12th month = Dec 20 to Jan 18. |
| 1303-1313 | 999-1003 | Cook nos. 48-50 | OK | |
| 1304, 1305 | 1000 | Comet of 1000; torch meteor | OK | Dall'Olmo 1980 p. 25 does print "13 December 999", even though 19 kal. Jan. is Dec 14. |
| 1314 | 1003 | Meteor whose light lit the ground | OK | Dingsi = Mar 2 (1st month) or May 1 (3rd month). |
| 1322 | 1006 | Supernova of 1006 | OK | G327.6+14.6; mid-Rajab 396 = Apr 17; 2 Sha'ban 396 = May 4 or 5. |
| 1325 | 1006 | Bright star in the west broke into three | FIXED | Eutychius died in 940. Cook's source is Yahya of Antioch's continuation. |
| 1358 | 1016 | Great meteor from east to west | OK | NASA: total lunar eclipse on May 24, 1016, inside the 4th month (May 9 to Jun 7). |
| 1372 | 1019 | A stone fell at Shenqiu | OK | The last day of the 1st month of 1019 = Mar 9. |

## DOUBT items not settled

- **#1124 (899), Meteors flowing from the pole to the horizon.** The row follows Dall'Olmo 1978 (p. 127), who cites the Annales Xantenses (MGH SS ii, 218) for 899-900. But the Xanten annals end in 873, so this citation is probably wrong in Dall'Olmo himself. **To settle it:** find the MGH SS ii page and see which annal it is (perhaps the Annales Vedastini or the Annales Colonienses).
- **#1210 (939), `when` = spring.** I could not confirm that the Chronicon Scotorum entry gives a season. **To settle it:** the CS 939 text, or McCarthy & Breen 1997 (VA 41, 117). The local copy has metadata only.
- **#1339 (1011), Stephenson & Green 2009 "no. 33" and the RA/dec.** The local copy is a scan with no text. Not checked.
- **#932 (817), constellation.** ARF says Charioteer, while the Astronomer, via Pingré, says Sagittarius. The row gives only the ARF reading. This is fine, but a note could mention the conflict.
- **Systemic `when` style.** Many Chinese meteor rows dated to a lunar month without a valid day carry a single Western month (the one that holds most of the lunar month), for example #971. I fixed only the cases where most of the lunar month falls outside the stated month or where it is split nearly evenly. The same pattern exists outside this slice (for example the rows for 307, 322, 482 and 757).

---

## Fact-check report, slice 3 (rows #1373-#1831, years 1020-1168)

459 rows read. Checks run on all of them where they applied:
- Every Korean row citing the Goryeosa (about 190 rows): its date matched against the Goryeosa 47/48/53/54/55 text
  (scratchpad kr800/gr*.txt), parsed by reign year, month and cyclic day and converted with cdate.py (fc3w/all.txt, fc3w/match.txt).
- Every row citing Yau App. III/V: Yau's entry and date compared, and the cyclic days of the Chinese entries reconverted.
- Comet rows against Ho 1962 (layout/ho.txt) and Hasegawa 1980 (Table I, notes, Table 2).
- Islamic rows against Cook 1999 (scanned PDF, pp. 142-147 and footnotes), with tabular AH conversions and weekday checks.
- European meteor rows against Dall'Olmo 1978 (scanned PDF, pp. 128-130); Pingré rows against the Pingré OCR (dl/pingre1/p1.txt).
- Imoto & Hasegawa 1958 Table 1 for the meteor-shower rows; Basurah 2012 for the 1026/1059-60 notes.
- Easter/weekday checks for 1054 Apr 24 (Sunday), 1077 Palm Sunday Apr 9, 1131 Jan 11, 1143 Holy Thursday Apr 1.

## Rows checked closely

| row | year | title | verdict | note |
|---|---|---|---|---|
| 1373 | 1020 | Broom star again in Tianshi | OK | GRS 47 顯宗10/12/辛亥 = Jan 26, 1020; Ho 363. |
| 1375 | 1021 | Moving guest star at Xuanyuan | OK | Ho 364; GRS 妖星 in Taiwei 壬戌 = May 31. |
| 1381 | 1024 | Comet reported in Poland | FIXED | Boleslaw I died 17 Jun 1025; Oct 28 is Pingré's date. |
| 1385 | 1025 | Fireball with thunder over Aleppo | FIXED | Source: Yahya of Antioch's continuation, not Eutychius himself (Cook fn. 77). |
| 1386 | 1025 | Great meteor from Jiao going west | OK | 甲辰 not in 6th month 1025, as stated. |
| 1387 | 1026 | Shooting stars ... Baghdad | OK | Rajab 417 = Aug 18-Sep 16, 1026; Basurah note matches. |
| 1398, 1413, 1427, 1452, 1463, 1468, 1477, 1481, 1483, 1488, 1525, 1640, 1804 | | Cook meteor rows | OK | Dates and details match Cook nos. 57-80. |
| 1404, 1409, 1410, 1419, 1437, 1438, 1492, 1534, 1541, 1547-1550, 1553, 1555, 1561, 1566, 1570, 1574, 1581, 1604, 1668, 1674, 1681, 1724, 1725, 1744, 1757, 1766, 1779, 1801, 1802, 1831 | | Dall'Olmo meteor rows | OK | Match Dall'Olmo 1978 pp. 128-130. |
| 1420 | 1034 | Bushy star at Zhang and Yi | OK | Ho 368; GRS 54 Sep 21 white vapor like a broom star, 27 days. |
| 1421 | 1034 | Two great fireballs terrified Baghdad | FIXED | Cook's 9 Nov is a slip; 23 Dhu al-Qa'da 425 = Wed Oct 9, 1034. |
| 1425, 1430, 1429, 1445, 1478, 1376, 1748 | | Imoto & Hasegawa rows | OK | Match I&H Table 1 nos. 75, 76, 50, 43, 51, 12, 6. |
| 1442 | 1041 | Broom star 30 chi long in the east | FIXED | when Sep -> Aug-Sep (8th month Aug 30-Sep 27). |
| 1443 | 1041 | Second broom star in the east | FIXED | when Nov -> Oct-Nov (10th month Oct 28-Nov 26). |
| 1448 | 1046 | Comet reported in France | OK | Henry I year 15 / indiction 14 = 1046. |
| 1449 | 1048 | Melon-sized meteor lit the ground | FIXED | Title said melon; text 木瓜 = quince, as the detail says. |
| 1459 | 1054 | Supernova of 1054 | OK | Ho 375; Japanese 4th month; gone Apr 1056. |
| 1460 | 1054 | A tower of fire over Ros Ela | OK | Apr 24, 1054 was a Sunday. |
| 1461 | 1056 | White broom star at Ziwei | OK | Ho 376/377; Cook 63. |
| 1462 | 1056 | Comet at Zhen | DOUBT | Not in Goryeosa 47 (see below). |
| 1466 / 1469 | 1059-60 | Falling stars before dawn | OK | Cook 64 fn. 86 gives the Feb 13, 1060 Christian date; Basurah's note matches. |
| 1474, 1475 | 1063 | Korean comets at Dajiao and Di | OK | GRS 47: 十七年五月庚戌 = Jun 8, 七月乙丑 = Aug 22. (Hasegawa's note misquotes "16th year".) |
| 1476 | 1063 | Comet in Tianshi as large as a bowl | FIXED | 十月己巳 is in the 10th month: Oct 25, 1063, not December. |
| 1482 | 1065 | Guest star at Tianmiao | OK | GRS 文宗19/6/乙卯 = Aug 1, 1065; Ho's 1064 noted. |
| 1485 | 1066 | Halley's comet | OK | Ho 380 details; Cook 69. |
| 1495 | 1069 | Fire-like red vapor | FIXED | when Dec -> Nov-Dec. |
| 1503 | 1073 | Guest star south of Dongbi | FIXED | 八月丁丑 = Sep 10, 1073 (Hasegawa right); Oct 9 is a bingwu day. |
| 1507 | 1073 | Venus seen by day | FIXED | Same GRS entry and day as the guest star, not a month earlier. |
| 1508 | 1074 | Guest star as large as a melon | OK | GRS 七月庚申 = Aug 19. |
| 1511, 1519, 1543, 1562, 1602, 1603, 1615, 1629, 1672, 1682, 1689, 1713, 1726, 1730, 1731, 1760, 1769, 1783, 1784, 1786, 1805, 1816, 1819, 1828 | | East Asian comet / guest star rows | OK | Details match Ho; Korean dates match GRS. |
| 1514 | 1077 | Object near the sun, possibly Venus | OK | Palm Sunday 1077 = Apr 9; Venus inferior conjunction about then. |
| 1532 | 1088 | Fire-like red vapor | FIXED | GRS 53 七月己巳 = Aug 14, 1088; Yau's Sep 4 is wrong. |
| 1536 | 1090 | Violet vapor scattered like flames | FIXED | 乙丑 not in 1st month 1090; Feb 25 is 己丑; when -> Feb-Mar with a note. |
| 1559 | 1096 | Stars fell like dust in the wind | FIXED | Source added: Annales S. Dionysii Remenses (the dust description). |
| 1560 | 1096 | Venus seen by day twice | OK | 己亥/癸卯 Feb 4/8 or Apr 4/8 confirmed. |
| 1562 / 1567 / 1602 / 1707 / 1785 | | Vietnamese lunar-month ranges | OK | Converter gives the same ranges. |
| 1585 | 1101 | Red vapor with white bands on New Year's night | OK | 1st month day 1 = Jan 31, 1101. |
| 1606 | 1106 | Meteors in every direction | OK | GRS 睿宗1/6/乙酉 has 枉矢 and 衆星流四方. |
| 1608 | 1107 | Torch-sized meteor into the pole | FIXED | Entry dated "12th year of Sukjong"; all its days fit 1105 (wuyin eclipse at full moon). Now 1105 Dec 28. |
| 1611 | 1108 | Venus crossed the sky by day | FIXED | Same entry: wuchen of 12th month = 1106 Jan 11. |
| 1615 | 1110 | Broom star at Kui and Lou | FIXED | Duplicate Hasegawa-misprint note removed; Cook 75 sentence given its place (Iraq). |
| 1646, 1652, 1715 | | Lunar-month whens | FIXED | Feb -> Jan-Feb; Jun -> Jun-Jul (twice). |
| 1667 | 1122 | Dark, blue and red vapors | FIXED | Noted that the text's 壬申 is not in the month; May 21 is Yau's 壬寅 reading. |
| 1695 | 1127 | Red vapor in the north-east | FIXED | "no. 185" replaced by the date it refers to. |
| 1739, 1751, 1763 | | Korean rows with two records per day | OK | Each matches a second record of the same day. |
| 1747 | 1136 | A stone the size of a head at Alsleben | FIXED | Dall'Olmo: Altesleibon, Alsleben or Oldisleben. |
| 1787, 1703, 1665 | | Long Venus runs | OK | Match GRS 47/48 wording. |
| 1803 | 1155 | Comet reported in Europe | OK | Pingré does say "probablement un retour de la Comète de Halley". |
| 1612 | 1109 | Comet in the Milky Way | OK | Pingré p. 390: Struyck took it for the comet of 1677. |
| All Yau App. V rows (nos. 127-222) | | | OK | Dates agree with Yau; Chinese cyclic days reconverted, all agree. Exceptions fixed above (142, 144, 177). |

## Doubts not settled

- **#1462, 1056 Dec, "Comet at Zhen"** (Hasegawa 586, Korean, "11th month of the 10th year of Munjong"). There is no such record in
  Goryeosa 47 or 48. The Goryeosa does have a comet at Zhen in the 10th month of Munjong 29 (1075 Nov 18, row #1511), so Hasegawa's
  Korean source (probably the Jeungbo munheon bigo) may carry a garbled copy of that one. Settle with the Jeungbo munheon bigo text.
- **#1608 / #1611** (fixed): the Goryeosa reading "十二年" under Sukjong should be checked in a second edition of the Goryeosa, and the
  lunar eclipse of 1106 Jan 21 confirmed in a canon (NASA five-millennium catalog), but the cyclic days already decide it.
- **#1503**: whether Stephenson & Green 2009 give Oct 9 or Sep 10 could not be checked: the PDF in scix_fulltext is a scan with no text.
  The new detail names only Ho and Yau for Oct 9.
- **Songshi meteor rows** (#1374, 1378, 1397, 1416, 1470, 1517, 1589, 1623, 1687, 1813, 1821): no local Songshi text (KR2a0032 is not in
  corpus/), so their dates were not reconverted. #1441's renxu-in-11th-month note was confirmed.
- **#1485** (Halley 1066): the Laurentian text's year for the "great star in the west" (6572 or 6573) was not checked against the chronicle.
- **#1672**: Cook gives Bar Hebraeus as the source for the 1123 Syrian star (fn. 106); fine, but whether it is a comet or the Korean
  bushy star is Cook's suggestion only.
- **#1642**: "a lunar eclipse confirms the date" (Dec 16, 1117) - the full moon was about Dec 10-11, so the eclipse was some days
  before the aurora; the wording comes from Link/Newton and was not checked.

---

## Fact-check report, slice 4 (rows #1832-#2287, years 1169-1351)

456 rows read. Checks run:
- Every row citing the Goryeosa that has a date was matched against the Wikisource Goryeosa text (juan 47-49, 53-55 in scratchpad kr800/, kr1171/, kr1261/), and the cyclic days were converted with cdate.py. Script: fc3/w4/gk.py.
- Every Yau App. V row was matched against Yau's list (fc3/w4/yau.py). All 77 dates agree with Yau. Three of Yau's dates are wrong when checked against the Goryeosa text.
- Pingré 1783 (OCR, pingre_dl/ping1.txt) was read for 1181-1351. Ho 1962 and Hasegawa 1980 notes were read for the comets. The Songshi 56/62/64 text was checked, and so were the Viet su luoc, the Toan thu (Ban ky 4-7) and Silverman's pre-1500 list.
- Spot checks covered Japanese era dates, Easter dates (1305, 1338), the new moon of 1285 and full moons near the eclipses of 1208 and 1215, weekdays (1179, 1215, 1263) and tabular Hijri dates.

## Rows checked closely

| row | year | title | verdict | note |
|---|---|---|---|---|
| 1832-1882 | 1169-1181 | Goryeosa sky/meteor/Venus rows (30 rows) | OK | Dates and wording match the Goryeosa text (e.g. 1178 Nov 12/15, Dec 11/14 in gr53 line 606; 1180 Venus "nine days later" = Dec 23). |
| 1869 | 1178 | Countless stars flew west | FIXED | Goryeosa 48 puts the shower on Sep 17 (8th month yiwei), not Oct 11. The note now gives that date. The Oct 11 date from Imoto & Hasegawa could not be checked. |
| 1879 | 1181 | Supernova of 1181 | OK | Songshi 185 days, Jinshi 156 days, Aug 6 (jisi) and Azuma kagami Aug 7 (Jisho 5/6/25) all check. |
| 1884 | 1182 | Comet in the reign of Alexios II | OK | Matches Pingré p. 395-396. Pingré thinks it was a meteor or an aurora. |
| 1889 | 1183 | Venus by day through the winter | OK | 11th month 1183 has no dingsi day (confirmed). |
| 1891 | 1184 | Comet reported in Europe | FIXED | Anselm of Gembloux died in 1136, so the 1184 entry comes from a later continuation. See DOUBT 1 for the eclipse. |
| 1894-1936 | 1185-1196 | Goryeosa rows | OK | 1188 Oct 29-31 (gengwu, three days), 1195 25th year, 1187 "four days later" all check. |
| 1933 | 1196 | Blood-red vapor across the sky | FIXED | wushen = Aug 26 (1st of 8th month); Yau's Aug 28 is a slip. |
| 1938 | 1198 | Comet reported in England | OK | Pingré p. 396; Richard I d. Apr 6, 1199. |
| 1943 | 1200 | Fire-like red vapor | OK | jiaxu of 12th month 1199 = Jan 4, 1200. |
| 1952-1953 | 1202 | Leonids / Russian aurora | DOUBT | See DOUBT 3. |
| 1955, 2016, 2049 | 1203, 1224, 1240 | Guest stars at Wei | OK | Yau App. III 68, 70, 71 and the Songshi dates all convert correctly. |
| 1970 | 1208 | Comet in the west | OK | Pingré p. 397. The full moon fell on Feb 3, 1208. |
| 1977 | 1210 | Daytime fireball | OK | gengxu = Feb 16, the 21st of the 1st month (the month began Jan 27). |
| 1983 | 1214 | Comet in the east | OK | Pingré p. 397-398. The full moon of Mar 16, 1215 fits the eclipse. |
| 1988 | 1217 | Comet in the southwest | OK | Pingré p. 398. |
| 1990 | 1217 | Violet vapor | OK | wuzi is not in the 6th month; the nearest dates are Jun 17 and Aug 16 (confirmed). |
| 1997 | 1219 | Meteor as big as an ox | OK | jichou of 8th month = Oct 6. |
| 1999-2004 | 1220-1221 | Korean comets | FIXED (source) | The records are in Goryeosa 48. |
| 2001, 2011, 2018, 2027, 2029 | 1220-1227 | Goryeosa red glows | OK | All dates convert correctly. |
| 2008 | 1222 | Halley's comet | FIXED (source) | Text checks with Ho 425 (Sep 3/8/9, Oct 23) and the Viet su luoc (8th month = Sep 7-Oct 6). The Korean record is in Goryeosa 48. |
| 2013 | 1223 | Comet in the west | OK | Pingré p. 400. Philip II d. Jul 14, 1223. |
| 2023 | 1225 | Comet in summer (VN) | FIXED | The 6th-month abdication is Hue Tong ceding the throne to his daughter, not the last Ly ruler abdicating. |
| 2034, 2038 | 1230, 1232 | Comets | OK | Ho 428-429. Kanki 2/10/28 = Dec 4. Nov 11 checks. |
| 2042, 2047, 2048 | 1238-1240 | Comets / meteor | OK | Pingré p. 402-404. Songshi Jan 31-Mar 31, 1240 checks. |
| 2062, 2067, 2076, 2081, 2086, 2096, 2107, 2109 | 1245-1262 | Pingré rows | OK | All match Pingré p. 404-405. |
| 2093 | 1257 | Yellow-red clouds | FIXED | jiaxu is not in the 6th month (Jul 13-Aug 11); Yau's Aug 2 is jiachen. |
| 2095 | 1257 | Pear-shaped red glow | FIXED (source) | The record is in Goryeosa 53, not 48. |
| 2102 | 1260 | Red vapors NW and SE | FIXED | jiwei is not in the 11th month (Dec 4-Jan 2); Yau's Dec 4 is the 1st of the month. |
| 2104 | 1260 | Red glow like a dragon | OK | yichou of 6th month = Aug 7. |
| 2111 | 1262 | Aurora "Southern, Germany" | FIXED | Silverman's place/country columns were misread. |
| 2117 | 1264 | Great comet of 1264 | FIXED (source) | Goryeosa 48. See DOUBT 4 for the weekday. |
| 2124, 2127, 2132, 2146, 2173, 2186, 2192 | 1265-1296 | Pingré rows | OK | Manfred d. Feb 26, 1266; Aquinas, return of the comet of 1661; new moon Apr 6, 1285: all check. |
| 2141, 2155, 2184, 2196, 2201, 2206, 2213, 2214, 2222, 2237, 2261, 2262, 2266, 2268 | 1273-1345 | Korean comets | FIXED (source) | 1273 is in Goryeosa 48; the rest are in Goryeosa 49. All dates match. In #2184 "near Zuozhifa" is corrected to the left gate of Taiwei. |
| 2154 | 1276 | Stars fought (VN) | OK | The Toan thu has the entry right after the 3rd-month sunspot, with no month of its own. |
| 2172, 2205 | 1284, 1300 | VN Venus / falling star | OK | 9/4 = Oct 13 and 6/24 = Jul 11 both check. |
| 2160-2167, 2171-2198 | 1278-1297 | Goryeosa rows | OK | All dates match. |
| 2207, 2209, 2210, 2218 | 1301-1305 | Pingré rows | OK | Easter Apr 18, 1305 checks. Pingré does say "probably a return of Halley's comet". |
| 2219, 2221, 2258, 2264, 2266, 2276 | 1305-1348 | Japanese records | OK | They match Hasegawa's notes 726, 727, 736, 741, 742 and 745, and the converted dates check. |
| 2240, 2242, 2244 | 1315-1317 | Comets | OK | Pingré p. 426-428: Oct 29, Nov 28, Mar 11, 1316 all check. |
| 2243 | 1316 | Torch-like red vapors | FIXED | The text has two torches; Yau has three. |
| 2264 | 1338 | Comet in Gemini | FIXED (source) | Easter Apr 12 checks. "Brother Giles" cannot be Giles of Lessines. |
| 2245, 2250, 2257, 2271, 2286 | 1320-1351 | Goryeosa rows | OK | 1319/12 renshen = Feb 1, 1320; 1347/7 bingwu = Aug 12; 1351/12 gengchen = Dec 23 all check. |
| 1883-2278 | various | European aurora rows (Link/Dall'Olmo/Seydl) | OK | All dates match Silverman's list. |

## DOUBT items not settled

1. **#1891 (1184, "Comet reported in Europe").** The description is a sign in the sun on May 1 at about the sixth hour, with the lower part darkened. That fits the solar eclipse of May 1, **1185**. The mean new moon fell on May 1, 1185; in 1184 it fell on May 12. The row could say so, but no source in hand makes the link. A check of the continuation's text (MGH SS 6) would settle the year.
2. **#1869 (1178 Oct 11).** The Goryeosa date is Sep 17. Imoto & Hasegawa 1958 (no. 69) and the Jeungbo munheon bigo were not available. If they also give the 8th month yiwei, the row's `when` should be Sep 17.
3. **#1953 (1202 Feb 16, Rus aurora).** Link/Silverman give 1202-02-16. The row puts the Tver entry under 6711, and #1952 ties the Laurentian 6711 stars to Oct 1202. On either the March or the ultra-March reckoning, a Feb 16 in 6711 falls in 1203 or 1204, not 1202. Vyssotsky 1949 pp. 41-42 would settle it.
4. **#2117 (1264).** The row calls "Tuesday 12 Sha'ban AH 661" Jun 21, 1263, but tabular Jun 21, 1263 is a Thursday, and the Tuesday is Jun 19. Rius 1998 no. 10 would show which date it gives.
5. **#2196 (1297 Mar 13).** The Goryeosa day xinhai is Mar 12 (Ho 442 also gives Mar 12). Hasegawa gives Mar 13, perhaps from Kanda's Japanese record. This was left unchanged.
6. **#1939 (1198, stars over Egypt).** Basurah 2012 says Rada & Stephenson date it August 1197. "Early in AH 594" is Nov-Dec 1197, so the year 1198 may be wrong. Rada & Stephenson 1992 is not available here.
7. **#1959 (1204).** Pingré names only "a contemporary author". The attribution to Sicard of Cremona could not be checked.
8. **Cook 1999 rows (#1849, 1923, 1966, 2039, 2125, 2174, 2201-2202).** The PDF is a scan with no text layer, so these rows were not checked.
9. **Translation of 缶.** Several rows translate 缶 as "jar" (#1941, 2131, 2134, 2150, 2246, 2282), while most use "pot"; 甕 is also "jar". This is a style inconsistency, not a factual error.

## Project-wide note

Ho 1962 and Yau 1988 cite every Korean comet as "Koryo-sa ch. 47". In the text, juan 47 holds only the solar records plus the moon, planet and star records up to Injong (1146). The 1146-1274 records are in juan 48, and those from 1275 on are in juan 49. The timeline already cites 48/49 for meteors and Venus. 34 rows in the whole timeline cite "Goryeosa 47" for events after 1146. This slice fixes 19 of them. The rest are in other slices (years 1156-1168 and 1352-1392).

---

## Fact-check slice 5 (rows #2288-#2750, 1352-1532)

Read all 463 rows. Checked closely: about 150 (all Goryeosa rows 1352-1392 against the Wikisource text, the Yuanshi 51 vapors and stone falls, Ho/Hasegawa entries for every comet, Vietnamese and Chinese lunar-month `when` values, Islamic month conversions, Vyssotsky pp. 43-44, Pingré on 1353, 1382 and 1531).

| row | year | title | verdict | note |
|---|---|---|---|---|
| 2292 | 1353 | Comet in Europe | FIXED | Pingré's "about Mar 15" is his guess; the 3rd month of 1353 began Apr 5. |
| 2293-2304, 2310-2313, 2318, 2332 | 1353-1361 | Goryeosa Venus, meteors, vapors | OK | Cyclic days match Goryeosa 49/53/54. |
| 2298, 2324-2328, 2340-2344, 2350, 2378 | 1354-1368 | Yuanshi 51 vapors | OK | Days check against the Yuanshi 51 text (Wikisource SKQS edition). |
| 2308, 2320, 2347 | 1356-1363 | Yuanshi stone falls | OK | 1356 11th month, 1359 4th month 己丑 = May 24, 1363 6th month 庚戌 = Jul 23. |
| 2336, 2348, 2356, 2374, 2381, 2401, 2408, 2412, 2424, 2427-2429, 2451, 2454 | 1362-1392 | Goryeosa comets | FIXED | Source "Goryeosa 47" changed to 49. Ho (and Yau) cite ch. 47, but these records are in 卷49 (天文三). This is probably systemic in other slices too. |
| 2351 | 1364 | Rainbow-like red vapor | FIXED | Four days after the Feb 26 vapor (1364 is a leap year), not three. |
| 2370, 2371 | 1367 | Red vapor NW / NE | FIXED | Goryeosa has 11th month 辛卯/壬辰 = Dec 10/11; Yau misread it as the 5th month. Resolves the LEADS.md item. |
| 2397 | 1373 | Broom star entered Ziwei | FIXED | when May -> Apr-May. |
| 2401 | 1374 | Broom star in the east | OK | Mar 11 is Kanda's date (Hasegawa note 765). The Goryeosa day 戊戌 is Mar 15 (Ho 473) and the Japanese record is Mar 8-9. You could mention this. |
| 2405 | 1375 | Broom star at Nandou | FIXED | when Nov -> Oct-Nov. |
| 2408 | 1376 | Star at Tiancang | FIXED | when Jun 12 -> Jun 22 (Mingshi 戊子; Ho 474). |
| 2409 | 1377 | Stars fell over Egypt | DOUBT | "Tuesday 20 Rabi' I 779": Jul 27, 1377 was a Monday. Tuesday's Islamic day began Monday evening, so Jul 27 works as an evening date. |
| 2429 | 1382 | Broom star at east wall of Taiwei | OK | Aug 19 is the European (Vicenza) date in Pingré p. 443; the Goryeosa day is Sep 19. |
| 2517, 2518 | 1432 | Broom stars east/west | FIXED | 壬戌 = Feb 3, not Feb 2. The second comet's 戊子 = Feb 29 is correct. |
| 2519, 2530, 2513, 2447, 2410 | 1377-1439 | Islamic month ranges | OK | The tabular calendar agrees. The 1433 intercalary 8th month exists. |
| 2565 | 1468 | Star at Xing | FIXED | Added the Korean record of Sep 18-Oct 15, 1468, which Ho misplaces in 1469. The "Korean report of August" is from 1467 (row #2564, Sejo 13), not 1468. |
| 2568 | 1469 | Broom star in the east | FIXED | Removed the Korean record, Korea from cultures, and Sejo sillok 47 (they are dated Sejo 14 and Yejong's accession year, so 1468). |
| 2564 | 1467 | Red light over a large star | OK | Sejo 13 7th month 癸未 = Aug 19, 1467. |
| 2567 | 1469 | Guest star | FIXED | when Mar-Apr -> Feb-Mar (2nd month of Bunmei 1 = Feb 12-Mar 13). |
| 2581 | 1476 | Fiery pillar over Novgorod | FIXED | Nov 21, 1476 (Julian) was a Thursday, as the chronicle says; Vyssotsky's move to Nov 22 is an error. Note: research/factcheck_2026-12-20b.md repeated Vyssotsky's error. |
| 2503 | 1421 | Stones at Novgorod | OK | All Saints' Sunday was May 18, 1421, as Vyssotsky says. |
| 2465, 2469, 2493 | 1401-1411 | Nikon chronicle | OK | Matches Vyssotsky p. 43. |
| 2624 | 1506 | Stars fell like rain | FIXED | when Apr -> Mar-Apr. |
| 2665 | 1520 | Broom star | FIXED | when Feb -> Jan-Feb. |
| 2424 | 1381 | Broom star at Di | FIXED | Rewrote the verbless Sha'ban sentence and added the date range. |
| 2333, 2407, 2446, 2535, 2588, 2617, 2619, 2632, 2634, 2662, 2744 | 1361-1532 | Vietnamese lunar dates | OK | All match the converter. |
| 2622 | 1506 | Sky split open | OK | New Year of Zhengde 1 = Jan 24, 1506. |
| 2724 | 1529 | Long star across the sky | OK | Ho's Feb 9 kept. The lichun date in Julian 1529 is about Jan 25, so the record's month or day is odd, but Hasegawa and Ho agree. |
| 2734 | 1531 | Halley's comet | OK | "Jul" follows Pingré (end of July). The Asian records start Aug 5-10. |
| 2744 | 1532 | Broom star at Dongjing | OK | Ho 550, 115 days to Dec 21, matches. |
| 2606 | 1492 | Ensisheim | OK | 127 kg, Nov 7. |
| 2467, 2490, 2552, 2580, 2605, 2651 | various | Deaths of rulers | OK | Gian Galeazzo Sep 3, 1402; Rupert May 18, 1410; James II Aug 3, 1460; Galeazzo Maria Sforza Dec 26, 1476; Casimir IV Jun 1492; Ferdinand Jan 23, 1516. |

## Doubts not settled
- #2409 (1377): the weekday does not fit Jul 27 exactly. Needs Basurah 2012's own conversion.
- #2730 (1530): Margaret of Austria is usually said to have died on Dec 1, 1530 (just after midnight). The row has Nov 30, following Pingré/Hasegawa. Settle with Pingré p. 486.
- #2526, #2305, #2459, #2509, #2609 (novae): S&G 2009 is a scanned PDF with no text layer here, so the S&G numbers and positions (e.g. "half a degree north of zeta Scorpii" for 1437) were not checked.
- Goryeosa 47 vs 49: if the project follows Ho's chapter numbers on purpose, drop those 14 lines. The local Wikisource text puts all 1352-1392 star records in 卷49.
- #2447 (1389): Hasegawa's table gives Ophiuchus, but his note puts the comet beside Ziwei in Niu (Capricornus). The source itself is inconsistent.

---

## Fact-check report, slice 6 (rows #2751-#3208, 1533-1624)

458 rows read. Every row was checked against Hasegawa 1980 Table 1, pp. 85-86 (page images) for comet numbers, countries and dates.
Comet and nova rows were checked against Ho 1962 nos. 551-581. Many aurora rows were checked against Silverman's notes (scratchpad/dl_silverman/silvnts.txt).
A sample of Yau App. III and App. V entries was checked, and all Vietnamese and Korean lunar months were run through the converter.
Rus chronicle weekdays and butter-week dates were computed by hand.

| row | year | title | verdict | note |
|---|---|---|---|---|
| 2751 | 1533 | Broom star at Wuche | OK | Ho 551: 16 Sep end, Korean and Japanese records match |
| 2765 | 1533 | Leonid storm of 1533 | OK | Oct 24, 1533 (Julian) was a Friday |
| 2771 | 1534 | Thousands of flames lit the sky | FIXED | 1st month = Feb 14-Mar 15, when -> Feb-Mar |
| 2782 | 1535 | Comet in Milan | FIXED | Sforza died Nov 1, 1535, not Oct 24 |
| 2808, 2809 | 1536 | Aurorae (Sep 16, Dec 12) | OK | Silverman: one cited in the 1581 pamphlet, the other in the 1561 pamphlet, both 6-7 pm |
| 2810 | 1537 | Broom star in the northwest | OK | Ho misprints it as 544 (Hasegawa Table 3) |
| 2815, 2816 | 1538 | Comets | OK | Hasegawa 904 J,K,E; 905 E "?" |
| 2827 | 1539 | Broom star at Xuanyuan | OK | Ho 556 |
| 2837 | 1539 | Stars fell like rain | OK | 5th month, day 13 = May 30 |
| 2864 | 1545 | Star at Tianbang | OK | Ho 557, Hasegawa 909 C,E |
| 2884 | 1549 | Dawn-like light | OK | Easter Apr 21, so butter-week starts Feb 25 |
| 2909, 2941, 2967, 2975 | 1554-58 | Comets | OK | Ho 559-562 |
| 2969 | 1557 | Sky split open ... candles | FIXED | Title mistranslated "candle lit" (lit the ground) |
| 3000-3007 | 1560-61 | European aurorae | OK | Silverman: the 1560 Dec 28 and 1561 Dec 28 aurorae are separate events |
| 3005 | 1560 | Red and blue pillars | OK | Dec 29, 1560 (Julian) was a Sunday |
| 3036 | 1567 | Long star in the south | FIXED | ding-hai, 1st day of 12th month = Jan 10, 1567 (Hasegawa prints Jan 19) |
| 3054 | 1572 | Supernova of 1572 | FIXED | Cexing is gamma Cas, not alpha Cas |
| 3056 | 1572 | Colored lights over Novgorod | DOUBT | see below |
| 3061-3063 | 1574-75 | Aurorae | OK | Silverman/Lowe |
| 3064-3073 | 1576-80 | Comets | OK | Hasegawa 929-934, Ho 566-570 |
| 3069 | 1578 | Large star like the sun | OK | Hasegawa Table 3 says it is a fireball |
| 3073 | 1580 | Broom star in the southeast | DOUBT | Pskov year 7088, see below |
| 3078, 3048, 3103, 3117, 3118, 3140, 3182 | various | Vietnamese rows | OK | Converter matches every date |
| 3083 | 1582 | Broom star like a chain | OK | Hasegawa 937 May 12, E,C,J |
| 3085, 3086, 3089, 3090 | 1582-83 | Aurorae | OK | Silverman |
| 3100 | 1588 | Lump of fire | OK | L6 day 2 = Jul 24 (the report is dated Aug 15) |
| 3108 | 1591 | Red vapor in three branches | FIXED | 7th month = Aug 19-Sep 16 |
| 3112-3115 | 1592 | Korean guest stars | OK | Yau III 82-85 |
| 3116 | 1592 | Broom star | FIXED | Hasegawa 946 lists China only; the row contradicted itself |
| 3119, 3129 | 1593, 1596 | Comets | OK | Ho 578, 579 |
| 3125 | 1594 | Great light before dawn | DOUBT | Julian or Gregorian date, see below |
| 3143 | 1600 | P Cygni | OK | Wikipedia: 3rd magnitude, about 6 years, returned 1655 |
| 3148 | 1602 | Broom star between Santai and the pole | FIXED | "moved below Langwei" |
| 3154 | 1604 | Supernova of 1604 | FIXED | SN 1604 is in Ophiuchus, not Scorpius; the Korean dates match Yau |
| 3164-3176 | 1607-18 | Comets | OK | Hasegawa 954-964 countries and dates; Nov 26, 1618 was a Monday |
| 3169 | 1612 | Comet seen from England | FIXED | cultures Europe -> England |
| 3193 | 1621 | Jalandhar iron | OK | 30 Farwardin = about Apr 10 (Julian) / Apr 19-20 (Gregorian); 160 tolas = about 1.9 kg |

## DOUBT items

1. **#3056 (1572 Feb 9, Novgorod lights).** Orthodox Easter 1572 (Julian) fell on Apr 6, so Clean Monday was Feb 18. The Saturday of butter-week was then Feb 16, not Feb 9. Feb 9 is a Saturday, but it falls in meat-fare week. Either the chronicle gives Feb 9 explicitly and "butter-week" is loose, or the date was misconverted. To settle it, read Vyssotsky 1949 p. 47, or the Novgorod Second Chronicle under 7080 (PSRL vol. 30).
2. **#3073 (1580 comet, Pskov First Chronicle 7088).** Year 7088 runs from Sep 1579 to Aug 1580, but the comet appeared from October 1580, which falls in 7089. The chronicle may file it under the wrong year, or the year in the row may be a typo. To settle it, read Vyssotsky 1949 p. 40.
3. **#3125 (1594 Aug 4, Greek chronicle light).** The Greek short chronicle dates are Julian, so Aug 4 (Julian) is Aug 14 (Gregorian). After 1582 the timeline uses Gregorian dates. On Aug 14 the Perseids are more likely than Roupas's Southern Delta Aquariids. To settle it, check whether Roupas 2010 p. 28 converted the date.
4. Minor, left as is: in #3061, Lowe dates the Burton upon Trent display to Nov 15/16, while the row puts it in a sentence about the nights of Nov 14 and 15.

---

## Fact-check report, slice 7 (rows 3209-3659, years 1625-1899)

451 rows read. Checks run:
- Every Hasegawa 1980 row (nos. 971-1184) against the PDF table pages 87-90: date, region, countries, magnitude, tail, remarks.
- Every Yau App. V row (nos. 726-847) against the thesis text. Cyclic days and lunar days converted with cdate.py (sxtwl).
- Every Vietnamese Toan thu and Dai Nam lunar-month range and cyclic day, with cdate.py.
- Spot checks of the modern claims (aurorae, meteorites, novae, meteor storms), from memory and the web.

| row | year | title | verdict | note |
|---|---|---|---|---|
| 3209 | 1625 | Comet Crommelin | DOUBT | Hasegawa no. 971 does say P/Crommelin. 27P's accepted apparitions begin in 1818, so the link is Hasegawa's own and not secure. Left as is. |
| 3210-3262 | 1625-1627 | Injo flame-like vapors (Yau 726-776) | OK | Every date and direction matches Yau. Cyclic days agree with sxtwl. Yau's month numbers for nos. 767-770 are off by one, but his Gregorian dates are right. |
| 3230 | 1625 | Many meteors over the whole sky | OK | Imoto & Hasegawa no. 86. The date fits the Leonids of that era. |
| 3258-3277, 3279, 3283, 3292, 3299-3300, 3305, 3311-3312, 3314-3316, 3321, 3324, 3326, 3331-3333, 3338, 3343, 3348, 3352-3353, 3355, 3357-3358, 3360, 3362, 3364-3369, 3372-3374, 3380, 3390, 3392, 3400, 3406-3407, 3409, 3413-3419, 3422-3426, 3428-3431, 3433-3439, 3445, 3448-3449, 3453-3454, 3456-3457, 3459-3461, 3464-3465, 3468-3473, 3476-3479, 3481, 3484, 3486, 3488, 3490-3493, 3495-3498, 3501-3504, 3506-3509, 3511-3524, 3528-3529, 3533-3534, 3537-3541, 3543-3544, 3546, 3549-3553, 3555, 3558-3562, 3565-3579, 3582, 3584-3588, 3590-3594, 3596, 3602, 3607, 3610-3611, 3614-3615, 3617-3618, 3621, 3623, 3625-3626, 3632-3633, 3637-3640, 3642-3643, 3645-3648, 3651-3652, 3654-3655, 3659 | 1627-1899 | Hasegawa comet rows | OK | All match Hasegawa's table: dates, constellations, countries, magnitudes, tails and remarks. |
| 3266 | 1629 | Blue-red vapor in the southwest before dawn | DOUBT | Yau prints "Injo 1st year, 3rd month, xinsi", but dates it 1629 Sep 4, which is a gengzi day. Neither 1623 month 3 nor 1629 month 7 has a xinsi day. The sillok text is needed. |
| 3268 | 1631 | Blue-green vapor over a battle | OK | Tiancong 5, month 8, dingmao = 21 Sep 1631. |
| 3274 | 1635 | Flame-like vapor in the east | DOUBT | Yau has Injo 13, 10th month, wushen. That month has no wushen day, and Dec 15 is a guichou day. The sillok text is needed. |
| 3275 | 1635 | The whole sky turned red over Kyoto | OK | Kan'ei 12, month 7, day 26 = 7 Sep 1635. |
| 3278, 3284, 3288-3289, 3291, 3304, 3306, 3317, 3320, 3327, 3334, 3340, 3401, 3450-3451 | 1638-1770 | Chinese Yau rows | OK | Reign dates convert to Yau's dates. |
| 3293 | 1648 | Hanging white sheets of cold light | FIXED | Yau's text says Shunzhi 5, month 12, day 30, which is about 10 Feb 1649, not Jan 1648. Changed the year to 1649 and `when` to Feb. |
| 3296 | 1650 | Blue vapor west of the Wang River | FIXED | The Qingshi gao 42 text is 望江西方, "west of Wangjiang" county. Title and detail now say Wangjiang. |
| 3297 | 1651 | White sheets of cold light in Xiao district | DOUBT | Yau's text says Shunzhi 7, month 12, day 30. That month ended on 20 Jan 1651. Yau's Feb 19 is the last day of the next month. The wording is very close to no. 791 (row 3293). The source text in the Qingshi gao could not be found in vols. 40, 42 or 44. |
| 3290, 3303, 3319, 3329, 3335, 3342, 3361, 3405, 3410, 3420, 3432, 3440-3444, 3446-3447, 3455 | 1644-1772 | Vietnamese Toan thu rows | OK | All lunar-month ranges and cyclic days agree with sxtwl. |
| 3354 | 1687 | Blue vapor across the sky at Qiongzhou | DOUBT | Yau's text says "last day of the 5th month" of Kangxi 26. That day is about 8 Jul 1687, but Yau dates it Jun 24, which is the 15th of the month. The gazetteer text is needed. |
| 3358 | 1690 | Unusual star at Ji | OK | Matches Yau App. III no. 87 and Hasegawa's Oct 23. |
| 3377, 3396, 3408 | 1716-1737 | European aurorae | OK | Old Style to New Style dates are right. Qianlong 2, month 10, day 25 = 16 Dec 1737. |
| 3401 | 1730 | Violet light over an army camp | OK | Hayakawa et al. 2018 (A&A 616, A177) report 29 East Asian auroral records, consistent with 22 + 7. |
| 3407 | 1737 | Comet 1737 II | OK | Swift-Tuttle perihelion in June 1737 (Marsden). |
| 3412, 3427, 3466, 3480, 3482, 3489, 3494, 3595, 3603 | 1741-1868 | Meteorite falls and the 1783 fireball | OK | Dates and the main facts check out. |
| 3495, 3515, 3539, 3582, 3585, 3621, 3624, 3626, 3631, 3636 | 1811-1885 | Dai Nam and Okazaki lunar months | OK | Converted ranges agree. The 1881 7th month ends Aug 24 in sxtwl (row 3624 says Aug 25), a one-day difference that may come from the Vietnamese calendar; not changed. |
| 3539 | 1843 | Great March comet of 1843 | FIXED | "$35,000" (Harvard Magazine) conflicts with the observatory's record of $25,730 from 94 donors. The figure is dropped. |
| 3541, 3556, 3598, 3613, 3635, 3649 | 1843-1892 | Novae and S And | OK | Discoverers, dates and magnitudes are right. |
| 3597, 3600, 3608, 3634, 3527, 3487 | 1799-1885 | Meteor storms | OK | |
| 3622 | 1881 | Comet 1881 V | FIXED | Old designation 1881 IV is Schaeberle's comet and 1881 V is Denning's (found in October and faint). Hasegawa's mag 3, 10-degree-tail August object is Schaeberle's. Title and detail fixed. |
| 3630 | 1883 | Krakatoa's red twilights | OK | |

## DOUBT items not settled
- 3209 (1625 "Comet Crommelin"): the identification rests on Hasegawa alone. Kronk's Cometography vol. 1 on the 1625 comet would settle it.
- 3266 (1629): Yau's reign date and his Gregorian date disagree. To settle it, check Injo sillok, 7th year, around the 7th month (sillok.history.go.kr).
- 3274 (1635 Dec 15): Yau's wushen day is not in the 10th month. To settle it, check Injo sillok, 13th year, 10th and 11th months.
- 3297 (1651 Feb 19): the stated reign date (Shunzhi 7, month 12, day 30) gives about 20 Jan 1651, and Yau's own conversion gives Feb 19. This may also be the same report as row 3293. The Qingshi gao passage (probably in 志 天文 or 灾异) would settle it.
- 3354 (1687 Jun 24): the "last day of the 5th month" gives about 8 Jul 1687. The Qiongzhou fuzhi text would settle it.
- 3624 (1881): the end of the lunar month is Aug 24 in the Chinese calendar against Aug 25 in the row. Okazaki 2023's table would settle it.
- Japanese meteorite rows (Inseki-japan: Fukutomi masses, Takenouchi class): not re-checked, because the Meteoritical Bulletin site refused automated access.
