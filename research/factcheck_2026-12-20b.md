# Fact-check of gap2 rows, 2026-12-20 (b)

Sample: 24 rows drawn with `random.seed(20261220)`, 2 per file plus 4 more drawn at random from all the files together. Script: scratchpad `fc/sample_b.py`. Merge rows were left out of the draw except in gap2_rus, where only 5 of 19 rows are new, so the whole file was drawn from. Gregorian dates were converted again with sxtwl (scratchpad `kr1171/lib`, `cdate.py`). sxtwl gives Julian dates before 1582 Oct 15, which matches how the timeline gives its dates.

Result: **20 OK, 4 MINOR, 0 WRONG.**

| file | key | year | title | verdict | note |
|---|---|---|---|---|---|
| gap2_vietnam | x-1883-brooks-swift | 1883 | Comet Brooks-Swift | OK | Okazaki 2023 item (9): Tu Duc 35, 12th month = 9 Jan-7 Feb 1883, gone after three days, C/1883 D1. sxtwl agrees. |
| gap2_vietnam | x-1264-vn-comet-feb | 1264 | Broom star in the northeast | MINOR | Text is right (Ban ky 5, 甲子 1264: 二月，彗星見東北). But the 2nd lunar month of 1264 is Feb 29-Mar 29 (Julian), not Mar-Apr. |
| gap2_vietnam2 | x-1766-vn-meteor | 1766 | Meteor across the whole sky | OK | Tuc bien 5, 丙戌 1766: 五月，太白經天。流星竟天. 5th month = Jun 7-Jul 6. |
| gap2_vietnam2 | x-1644-vn-venus | 1644 | Venus crossed the sky | OK | Ban ky 18, 甲申 1644: 夏，四月，太白經天. 4th month = May 6-Jun 4. |
| gap2_korea_1047 | x-1118-tiangou | 1118 | Celestial dog fell in the southwest | OK | GRS 47, Yejong 13, 9th month 丙戌: 天狗墜坤方 = 1118 Sep 23. |
| gap2_korea_1047 | x-1128-yellow-red-vapor | 1128 | Yellow-red vapor across the sky | OK | GRS 55, Injong 6, 6th month 戊寅: 黃赤氣，東西竟天 = 1128 Jul 24. GRS 47 lists many large meteors on 丁丑, the day before. |
| gap2_korea_1171 | x-1249-red-ew | 1249 | Red vapor from east to west | OK | GRS 53, Gojong 36, leap 2nd month 甲辰: 赤氣橫亘東西 = 1249 Mar 17. |
| gap2_korea_1171 | x-1196-tiangou | 1196 | Celestial dog fell | OK | GRS 48, Myeongjong 26, 7th month 癸未: 天狗墜地 = 1196 Aug 1. |
| gap2_korea_1261 | x-1280-white-silk | 1280 | White vapor like silk across the sky | OK | GRS 54, Chungnyeol 6, 11th month 癸卯: 白氣亘天如練 = 1280 Nov 28. |
| gap2_korea_1261 | x-1358-venus | 1358 | Venus seen by day | OK | GRS 49, Gongmin 7, 7th month 己亥: 太白晝見，凡三月 = 1358 Aug 7. "On and off" is a free reading of 凡 ("in all"), but acceptable. |
| gap2_rus | merge:1366:Comet Tempel-Tuttle | 1366 | (merge) | MINOR | Vyssotsky p. 35: only the Simeon chronicle has the spear shape and "everybody could see it for many evenings". The Voskresensk, Novgorod IV, Avraamka and Nikon chronicles say only "a star with a tail". The row gives all of it to all three chronicles. |
| gap2_rus | merge:1028:Comet reported in Russia | 1028 | (merge) | OK | Vyssotsky p. 32: Lavrentievsky 6536; later copies have "like a serpent"; the Tver chronicle has 6535; "all over the land" favors a comet. |
| gap2_rus2 | x-1476-novgorod-pillar | 1476 | A fiery pillar over Novgorod | OK | Vyssotsky p. 44: Pskovsky 6984, Thursday 21 Nov; the 21st was a Wednesday, so it was Nov 22; a fireball, not an aurora. |
| gap2_rus2 | x-1144-kiev-fireball | 1144 | A fiery circle over the Dnieper near Kiev | OK | Vyssotsky p. 41, "Fireball of 1144", Hypatievsky 6652. The wording matches. |
| gap2_meteors_europe | x-1330-parma-long | 1330 | A long star over Parma | OK | Dall'Olmo 1978 p. 132, 1330 July 5: a stella longa one fathom long, like a comet or a burning torch, taken as an omen. Chronicon Parmense. |
| gap2_meteors_europe | x-1239-venus-star | 1239 | A great star like Venus, drawn by Matthew Paris | OK | Dall'Olmo p. 131, 1239 July 24: stella maxima ad instar Luciferi, seen at sunset, left fire and smoke, called a dragon or a comet, drawn in the margin. The Chronica majora gives the south-to-north path. |
| gap2_japan_edo | x-jp-1688-sasagase | 1688 | The Sasagase stone fell by a temple | OK | inseki-japan.blogspot.com #3: fell 1688 Feb 13, H chondrite, 695 g, Chubu, seen to fall near the Zofukuji temple. |
| gap2_japan_edo | x-jp-1886-kyushu | 1886 | Shower of stones over Satsuma | OK | inseki-japan #14: fell 1886 Oct 26, L6, more than 45 kg in many stones, Kyushu, also called Satsuma. |
| gap2_islamic_late | x-1880-veramin | 1880 | Stony-iron meteorite fell west of Tehran | MINOR | Holtstam & Hassani 2025 (HGSS 16, 23) support the cloud, nine reports, three hours before sunset, two cubits, tribespeople, AH 1297, Booghin in Zarand, and Feb-Apr 1880. But the label does not mention the Shah: it says Hedayatollah Khan Qajar took the stone and sent it to the capital, and the Shah comes from other sources such as Dietzsch. The masses are about 51.5 kg (Ward) and 17.5 man, about 52.5 kg (the label), not 54 kg. The 18 Apr 1880 date is Hassanzadeh's reading of the label's 8 Jumada I. |
| gap2_islamic_late | x-1621-jalandhar | 1621 | Iron meteorite fell at Jalandhar | MINOR | The Tuzuk passage matches (30 Farwardin, noise from the east, the collector Muhammad Sa'id, 160 tolas, two swords, a dagger and a knife, three parts to one). But "about 10 April, 1621" is the Rogers & Beveridge translation's own gloss. Kapoor cites Blochmann 1869 only for the 1.93 kg, and I could not confirm that Blochmann gives Apr 10. Kapoor calls the Freer object a dagger, not a knife. |
| gap2_korea_1047 | x-1117-moon-meteor | 1117 | Moon-like meteor fell in the southeast | OK | GRS 47, Yejong 12, 8th month 戊午: 黃昏，流星如月，落於巽方 = 1117 Aug 31. |
| gap2_korea_1261 | x-1289-venus | 1289 | Venus seen by day | OK | GRS 49, Chungnyeol 15, 7th month 壬午: 太白晝見 = 1289 Jul 23. |
| gap2_vietnam | x-1885-barnard | 1885 | Comet Barnard | OK | Okazaki item (10): Dong Khanh, At Dau year, 11th month = 6 Dec 1885-4 Jan 1886, C/1885 X2. sxtwl agrees. |
| gap2_korea_1047 | x-1169-torch-meteor | 1169 | Torch-sized meteor into Hegu | OK | GRS 48, Uijong 23, 5th month 壬戌: 流星出翼，入河鼓大星，大如炬，尾長五尺許 = 1169 Jun 3. |

## Fixes

### gap2_vietnam, x-1264-vn-comet-feb
- when: `Mar-Apr` -> `Feb-Mar`. The 2nd lunar month of 1264 ran Feb 29-Mar 29 (Julian). `Mar` alone would also do.
- Not in the sample, but seen while checking the conversion convention: `x-1361-vn-comet` has `Jan-Feb`. The 1st lunar month of 1361 is Feb 6-Mar 7 (Julian), so it should be `Feb-Mar`. The Vietnam writer may have shifted early months by one in other rows too, so the pre-1582 `when` values in gap2_vietnam are worth checking.

### gap2_rus, merge:1366:Comet Tempel-Tuttle
- detail: `The Simeon chronicle reports a star shaped like a spear that everyone saw on many evenings that autumn and the following winter; the Voskresensk, Novgorod Fourth, Nikon and Avraamka chronicles note only a star with a tail.`
- source: `Vyssotsky 1949, p. 35; Simeon chronicle 6875; Novgorod Fourth Chronicle 6876`

### gap2_islamic_late, x-1880-veramin
- detail: `A label kept with the main mass reports that tribespeople saw a small cloud in a clear sky between Booghin and Eshtehard some three hours before sunset, heard nine reports like cannon fire, and saw smoke and fire come down and bury itself about two cubits deep; the local official Hedayatollah Khan Qajar sent the stone, about 52 kg, to the capital, and other sources say it went on to Naser al-Din Shah. E'temad al-Saltaneh's memoir puts the fall in AH 1297. The date often given, Apr 18, 1880, comes from a reading of the label's date, and catalogs place the fall near Varamin, but Holtstam and Hassani place it near Booghin in the Zarand district, between February and April 1880.`

### gap2_islamic_late, x-1621-jalandhar
- detail: change the last sentence to `Rogers and Beveridge give about Apr 10, 1621 (Julian), and Kapoor Apr 19 (Gregorian); a dagger at the Freer Gallery may be one of these blades.` Keep the rest as it is.
- source: keep Blochmann 1869 only as the source for the 1.93 kg weight. If it is not used for anything else, drop it: `Tuzuk-i Jahangiri, 16th regnal year (Rogers & Beveridge 1914, vol. 2); Kapoor 2016; Meteoritical Bulletin Database (Jalandhar)`.
