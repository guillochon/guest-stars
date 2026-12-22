# Findings of our own

Results of this project that are in none of the sources we read: records we linked to one another, dates or kinds we corrected, and
tests we ran. `LEADS.md` holds open questions; this file holds what we concluded, including tests that found nothing.

**What belongs here.** A claim goes in only if the reasoning or the calculation is ours. If a source says it first, it stays in the
register with its citation. If we later find that someone published it before us, keep the entry, name them and mark it *known*.

**How sure.** *Strong*: a calculation or an original text settles it. *Likely*: the evidence points one way, but another reading is
possible. *Suggestive*: worth following, could be chance. *Null*: we tested it and found nothing.

**Is it new?** "Not found in SciX" means that a full-text search on 2026-12-21 found no paper that says it. "Not searched" means
only that our sources do not say it. Neither proves that a claim is new. None of this has been reviewed by anyone outside the project.

**An entry** has a number that is never reused, the claim, the evidence, what could be wrong, and where it is in the register.

## Records linked to one another

### 1. Tycho Brahe's red aurora of December 1590 and an English sailor's sunspots
*Strong for the dates, suggestive for the link. Added 2026-12-21. Not found in SciX.*
- **Claim.** Red auroras seen from Hven on 20 December 1590 fell between two naked-eye sightings of sunspots, on 17-18 and 26 December.
- **Evidence.** James Welsh, off West Africa, logged a great black spot on the Sun on 7 December and another on the 16th, old calendar
  (Simpson 2020). Tycho's observing log (Historia coelestis, 1666, p. 427) has red, blood-colored "chasmata" on 10 December. The same page
  gives Saturn 21° 13′ from Aldebaran at declination 22° 15′. We compute 21.4° and 22° 17′ for 10 December 1590, old calendar. The years on
  either side are some 15° off, and the new calendar would give 22.2°, so the date is safe.
- **Could be wrong.** Auroras and spots were both common in active years, so one pair can match by chance.
- **Added later.** Tycho's weather diary has another aurora on 27 December, the night after the second spot.
- **Register.** 1590 Dec 17-26; 1590 Dec 20; 1590 Dec 27.

### 2. The "supernova of 716" is the sign of 744-745
*Likely. Added 2026-12-21. Not searched.*
- **Claim.** The star that Samuel of Ani puts under the Armenian year 164 (715-716), read by Barsegian & Parsamian (1990) as an unknown supernova,
  is the star of January 745, copied under a wrong year.
- **Evidence.** Samuel's run of signs matches Michael the Syrian's for 744-745: dust from the air, three columns of fire in the north, a
  star as big as the Moon, then an earthquake.
- **Could be wrong.** Samuel has the star for three days, Michael for four. We read Samuel only in Russian translation.
- **Register.** 745 Jan 8.

### 3. The "two novae of 762" are Halley's comet of 760
*Likely. Added 2026-12-21. Not searched.*
- **Claim.** The two stars, one in the east and one in the west, that Samuel of Ani has under 762 and Mkhitar of Ayrivank under 737 are Halley's
  comet before and after it passed the Sun.
- **Evidence.** In 760 the comet was seen before dawn in the east and then after sunset in the west. Barsegian & Parsamian read two novae.
- **Could be wrong.** The years do not agree with 760 or with each other.
- **Register.** 760 May 16.

### 4. The Armenian "two comets of 1625" are those of November 1618
*Likely. Added 2026-12-21. Not searched.*
- **Claim.** A scribe's note under the Armenian year 1073 (1623-24) describes the comets of November 1618, not two of 1625 as Barsegian et al. thought.
- **Evidence.** One comet was like a sword, came from the east and moved south; the other had a tail and was seen for more than three months.
  Two comets were seen in November 1618, and the second was the great one.
- **Could be wrong.** The note's year is five years too late.
- **Register.** 1618 Nov 16.

### 5. A comet of 210 BCE in both China and Babylon
*Suggestive. Added before 2026-12-21. Not found in SciX.*
- **Claim.** The broom star that the Kaiyuan zhanjing puts in the 5th month of the year the First Emperor died may be the comet of the
  Babylonian tablet BM 45608, seen before about 6 July 210 BCE. Neither Ho (1962), Hasegawa (1980) nor Yau (1988) has a Chinese record for that year.
- **Could be wrong.** The Chinese text is a late omen book, the two places in the sky are some 50° apart, and the entry may double that of
  204 BCE. The full argument is in `LEADS.md`.

### 6. Comet Bennett and the bushy star of 19 November 374
*Suggestive. Added before 2026-12-21. Not found in SciX.*
- **Claim.** C/1969 Y1 (Bennett) last passed the Sun in about 374, give or take 7 years. With perihelion in late October 374 it would have
  come into view in Tianshi on about the day the Chinese saw a bushy star there.
- **Could be wrong.** We tried 55 comets, and 18 fell near a record where chance gives about 11. A chance match here is at least 1 in 7.
- **Register and code.** 374 Nov 19; `research/previous_visits.py`.

### 7. The aurora of 20 December 1118 is a copy of 16 December 1117
*Likely; known in part. Added before 2026-12-21.*
- **Evidence.** Guillaume de Nangis uses the same words as the older Gembloux chronicle, which has them a year and a few days earlier.
  Fritz (1873, p. 18) already thought that the auroras of December 1117 and December 1118 were one. The match with Guillaume's words is ours.
- **Register.** 1118 Dec 20.

### 22. Two more auroras in Tycho Brahe's log
*Strong. Added 2026-12-21. Not in Fritz's catalog (1873); other lists not searched.*
- **Claim.** The log has auroras at Hven on 28 May 1592 and 10 February 1595 (18 May and 31 January, old calendar).
- **Evidence.** Both are remarks beside planet measurements (Historia coelestis, pp. 539 and 699). The measured places of Jupiter and Saturn
  agree with ours for those dates to 0.05°, and not for the same dates in the new calendar.
- **Why it matters.** Tycho's weather diary, which has 77 aurora nights, has none in 1592 or 1595. Its silence after 1591 is short
  note-keeping, not a quiet Sun.
- **Could be wrong.** We found these by searching scanned text for "chasmata", so the log may well have more.
- **Register.** 1592 May 28; 1595 Feb 10.

### 23. A storm of November 1370, from Japan to Syria
*Suggestive. Added 2026-12-21. Not found in SciX.*
- **Claim.** The red skies over Japan on 24 and 25 November 1370 and the great red glow over Jerusalem, Damascus, Homs and Aleppo, between 25 and
  28 November, belong to one period of solar storms.
- **Evidence.** The Syrian glow began in the north-east, had white columns and lasted until dawn. China logged sunspots on 2 and 21 October and
  7 December of that year.
- **Could be wrong.** The Arabic weekday and date disagree, so the nights may not overlap.
- **Register.** 1370 Nov 25; 1370 Nov 27.

### 24. The aurora of 6 October 1138 was seen in China, Korea and Bohemia on one night
*Likely. Added 2026-12-21. Not found in SciX.*
- **Evidence.** The Songshi and the Goryeosa have a red vapor in the north, and Bohemian annals red shapes on the northern side of the sky, on
  6 October. John of Worcester has a red northern sky with rays on the 7th, and Michael the Syrian a red sign in the north that month.
- **Could be wrong.** The Bohemian date reaches us through Seydl and Fritz; the annal we read ourselves has other nights, from 14 October.
- **Register.** 1138 Oct 6; 1138 Oct 7.

### 30. The great sunspot of October 1604 came with three auroras
*Likely. Added 2026-12-21. Not found in SciX.*
- **Claim.** The spot "like a hen's egg" that Korean astronomers saw on the rising Sun on 24 and 25 October 1604 belongs with David
  Fabricius's auroras in East Frisia on the evening of 23 October, before dawn on 31 October, and on 8 November.
- **Evidence.** Fabricius dates them 13, 21 and 29 October, old calendar (he signs letters "v. s."), and says the first was seen in Lower
  Lusatia as well. Raffaello Gualterotti saw a spot from Florence around 25 September, about one turn of the Sun earlier.
- **Could be wrong.** The first entry reads only "evening" after a note of the 13th, so its day is not quite certain.
- **Register.** 1604 Sep; 1604 Oct 23; 1604 Oct 24-25; 1604 Oct 31; 1604 Nov 8.

### 29. Elias Olsen Morsing saw the comet of 1585 eight days before Tycho Brahe, and wrote it down that night
*Strong. Added 2026-12-21. Not found in SciX or OpenAlex; biographies, comet catalogs, and two papers that name Morsing (Granada 2006,
Vanden Broecke 2006) not read.*
- **Claim.** The entry "Stellam ignotam vidi", I saw an unknown star, for 10 October 1585 (20 October, new calendar) in the weather diary of
  Hven is a first sighting of the comet that Tycho met on 18 October (28 October).
- **Evidence.** Tycho's observing notes say a student named Elias had noticed it some nights earlier, unsure what it was, from the 13th on
  and in about the same place. The diary's editor says the entries from 6 October are in Elias's hand. By his own notes 10 October was the
  one fine night between the 6th and the 16th; on the 13th it rained most of the day and night, so Tycho's date is a slip.
- **Context.** China had the comet from 13 October, and the Tecamachalco annals of Mexico from the 20th, the same date as Elias.
- **Check.** The published orbit puts the comet on Tycho's first night at declination 4.4° and 5.2° from Saturn; he has 4° 24′ and a little
  over 5°. On Elias's night the same orbit has it in Cetus, 23° high in the south at Hven, 0.137 au from Earth (its closest was 0.136), with
  the Moon three days from new. Code: `research/comet_1585.py`.
- **Could be wrong.** The entry gives no place in the sky. The comet was then 18° from Saturn, so "about the same place" fits only the
  later nights.
- **Register.** 1585 Oct 13.

### 31. The aurora of 14 February 937 was seen in China and in France on one night
*Likely. Checked 2026-12-21. Not found in SciX.*
- **Claim.** The blood-red battle lines over Sens belong to the night of the great banded aurora in China, one of the first prolonged auroras in Chinese records.
- **Evidence.** The Historia Francorum Senonensis has 14 February (16 kal. Mar.), the annals of Sainte-Colombe 24 February (6 kal. Mar.),
  one X apart. The Chinese date favors the first. Kataoka et al. (2017), who study the Chinese record, mention no European one.
- **Could be wrong.** If the 24th is right, the two are ten nights apart.
- **Register.** 937 Feb 14; 937 Feb.

### 32. The comet seen by day in Kashmir under Haidar Shah is the great comet of January 1472
*Likely. Checked 2026-12-21. Not found in SciX.*
- **Evidence.** Srivara puts it in a reign that ran from May 1470 to April 1472 and says that its broad form was visible even by day. The Mingshi has
  the comet of 1472 seen at midday. Kak (2003) ties three other comets of the Kashmiri chronicles to 1468, 1531 and 1533, not this one.
- **Could be wrong.** Srivara gives no date, and we read him in Dutt's translation of 1898.
- **Register.** 1471 Dec 25.

### 33. The "auspicious star" announced at the Ming court in 1433 was a comet
*Likely. Checked 2026-12-21. Not found in SciX.*
- **Claim.** A Korean envoy's report (Sejong sillok, 18 January 1434) that Ming astronomers had announced a lucky star in the north-west on 21 September
  1433 is about the broom star at Guansuo, first seen on 15 September. A broom star was an ill omen.
- **Parallel.** In 1431 the court had also welcomed a "hanyu star". That one was already counted as a comet (Neuhäuser & Neuhäuser 2021).
- **Register.** 1433 Sep 15; 1431 Jan 4.

### 34. The writhing white vapor of 14 October 1489 may be a meteor's train
*Suggestive. Checked 2026-12-21. Not found in SciX.*
- **Evidence.** The Seongjong sillok has two entries for the day: a meteor with a tail of about 3 zhang that went into the horizon, and at sunset a
  white vapor hanging straight down in the west, thick as an arm, like a snake and moving as if alive, which faded after a long while. Trains twist in high winds just so.
- **Could be wrong.** The text does not join the two entries or give the hour of the meteor.
- **Register.** 1489 Oct 14.

### 35. Two auroras of December 1361 are one
*Strong for the year, likely for the link. Checked 2026-12-21. Not found in SciX.*
- **Claim.** The red sky and fiery arcs of St Lucy's night in the Zwettl annals, printed under 13 December 1360 by Dall'Olmo (1979), are of 1361 and
  belong with the display that Link lists in Switzerland on 12 December 1361.
- **Evidence.** The annals say the Moon was full. On 13 December it was 15 to 16 days old in 1361 and 5 days old in 1360.
- **Register.** 1361 Dec 12-13.

### 36. Smaller links
*Suggestive unless marked. Not searched in the literature, except where a source is named.*

| Records | What we think | Why |
|---|---|---|
| Burhan al-Futuh, comet of AH 442 (1050-51) | The tailed star seen by day over Baghdad in June 1051 | Next year in the calendar; the list is often off by a year |
| Burhan al-Futuh, "meteor" that hung over Ascalon, AH 237 | The comet of March 852 | It stayed for a long time |
| Matthew Paris, red sky of December 1114 | A copy of 16 December 1117 | Same month and words much alike |
| Novgorod's serpent sign of 1045 | A copy of the one the Laurentian text has in 1028 | The same sign, in another year |
| Srivara's successor Suka, stars falling on ripe rice, 1533 | The Leonids of 24-25 October 1533 | Season of the harvest. Kapoor (2022) prefers the Perseids, and Kak (2003) reads a comet |
| Yeonsangun ilgi, daylight fireball at Yeongchun, 1495 | The star falling by day in Kim Il-son's memorial, 4 March (likely) | Same month, both by day |
| Bare catalog auroras of 396, 512 and 560 in Italy | Marcellinus Comes 396.3 and 512.1 or Agnellus 39; Agnellus's red sign of 11 November 560 (likely) | Same year and place, and in 560 the same day |

## Dates corrected

### 8. Two of Matteo Villani's lights belong to later years than the catalogs give
*Strong. Added 2026-12-21. Not found in SciX for 1361; Chladni (1819) already had 1354.*
- **Claim.** Dall'Olmo's fireball of 1 March 1353 belongs to 1354, and his aurora over Florence of 9 February 1359 to 1361.
- **Evidence.** Florence began its year on 25 March. Villani's fireball (3.104) stands between a February of his year 1353 and May 1354. His
  aurora (10.31) stands between December 1360 and the death of the duke of Lancaster, which he dates 22 March 1360 and which was in March 1361.
- **What follows.** The Florence aurora came two nights after the red sky at Constance of 7 February 1361. The aurora that Link lists in Italy
  on 1 March 1354 is probably Villani's fireball.
- **Could be wrong.** Villani mentions moonlight. On 9 February 1361 the Moon was a crescent low in the west and near setting; in 1359 it was high.
- **Register.** 1354 Mar 1; 1361 Feb 9.

### 26. The Württemberg aurorae of 6-8 August 1583 were seen on 16-18 August, and Tycho Brahe saw them too
*Strong. Added 2026-12-21. Not found in SciX.*
- **Claim.** A Tübingen pamphlet (Hellmann 1921) has three great chasmata on 6, 7 and 8 August 1583 and a light at Munderkingen on the 9th.
  Württemberg kept the old calendar, so these are 16 to 19 August. The catalogs give 6 August as printed.
- **Evidence.** Tycho's weather diary at Hven has aurorae on 7, 8 and 9 August, old calendar, the last the finest, and none on nearby nights.
- **Register.** 1583 Aug 16-18; 1583 Aug 17-19.

### 27. The Nuremberg and Augsburg aurorae of 1591 are one night
*Strong. Added 2026-12-21. Not found in SciX.*
- **Claim.** Hellmann lists a Nuremberg aurora of 29 August 1591 and an Augsburg one of 8 September. Nuremberg kept the old calendar and
  Augsburg had the new one, so both are 8 September. Nuremberg's second, on 5 October, is 15 October.
- **Same rule.** The Havelberg fire signs of 16 November 1582 become 26 November.
- **Register.** 1591 Sep 8; 1591 Oct 15; 1582 Nov 26.

### 37. The red vapors of Kaesong were seen on 10 and 11 December 1367, not in June
*Strong. Checked 2026-12-21. Not found in SciX.*
- **Evidence.** Yau (1988, App. V) has 13 and 14 June. The Goryeosa (ch. 53) puts them in the 11th month, on the days xinmao and renchen.
- **Register.** 1367 Dec 10; 1367 Dec 11.

### 38. Small slips in the catalogs
*Strong for the reading. Not searched, so others may have seen them.*
- **1375.** Dall'Olmo translates "VI kal. Maii" as the sixth of the ides. The fiery trireme over Alessandria was seen on 26 April, not 10 May.
  The row still stands under 10 May, with a note.
- **1377.** Al-Trabulsy takes the month Tammuz for June. It is July, and his stars of 27 Tammuz over Egypt are Basurah's of 27 July.
- **773.** Ho dates the long star at Shen by the day jiazi, which is that of a Venus entry. Both Tang histories have bingyin, 17 January.
- `LEADS.md` ("Catalog errors corrected while extracting") lists misprints in Hasegawa and Yau.

### 9. The Dresden fire signs of 2 September 1583 were seen on 12 September
*Likely. Added 2026-12-21. Not searched.*
- **Evidence.** Protestant Dresden kept the old calendar. Its date is then the night on which Fritz has a burning sky over Zurich.
- **Could be wrong.** We have not seen the broadsheet, only Hellmann's (1921) entry for it.
- **Register.** 1583 Sep 12.

### 10. The fiery beam of 8 January 1466 may belong to 1467
*Likely. Added before 2026-12-21. Not searched.*
- **Evidence.** Angelo de Tummulillis says that the Moon was two days old. It was 22 days old on 8 January 1466 and about 3 in 1467.
- **Register.** 1466 Jan 8 (left under 1466, with a note).

## Kinds corrected

### 11. The guest star of January 1399 was probably Saturn
*Likely. Added before 2026-12-21. Not found in SciX.*
- **Evidence.** Saturn, at magnitude 0.4, stood within about a degree of the Moon before dawn on 5 January, the day the Korean record says
  that a guest star trespassed against the Moon. Stephenson & Green (2009) find a nova plausible.
- **Could be wrong.** Court astronomers should have known Saturn.
- **Register.** 1399 Jan 5.

### 12. The guest star of 5 April 1527 was probably Jupiter
*Likely. Added before 2026-12-21. Not found in SciX.*
- **Evidence.** The Moon passed about a third of a degree from Jupiter on the evening when a guest star "entered the Moon".
- **Register.** 1527 Apr 5.

### 13. The bright evening star of March 626 at Constantinople was probably Venus
*Likely. Added before 2026-12-21. Not found in SciX.*
- **Evidence.** Venus was at its brightest in the west, just past the Pleiades, which fits the Chronicon Paschale's star of four evenings.
  The Chinese star of the same days moved to Perseus by 31 March, so it was another object.
- **Register.** 626 Mar 26.

### 14. The "aurora" of Paris on 18 November 1465 was a fireball
*Strong. Added 2026-12-21. Chladni (1819) already counted it as a fireball.*
- **Evidence.** Link and Fritz list an aurora. Jean de Roye's chronicle has a "comet" that fell at Paris at ten in the morning.
- **Register.** 1465 Nov 18.

### 39. The "new star" of the canon of Vysehrad was Jupiter
*Strong for 1136 and 1137, likely for 1131. Checked 2026-12-21. Not found in SciX, OpenAlex or on the web; Czech studies not searched.*
- **Claim.** The new star that a canon at Prague saw in 1136, "which neither we nor our fathers nor their forefathers had seen" (our
  translation), and asked posterity to note, was Jupiter. So was the star he saw on 11 September 1137.
- **Evidence.** He says that it appeared behind the morning star, soon passed it, and went on to the west while the morning star turned back.
  Jupiter came out of the dawn at the end of July 1136, passed Venus about 20 August and by mid-September stood 26° west of it.
- **Also.** His two stars called Lucifer in 1131 fit Jupiter from February to December and Venus from July to January.
- **Register and code.** 1131 Feb 22; 1136 Jul-Aug; `research/planets_named.py`.

### 40. The Korean "guest star" of 23 December 1410 was a meteor
*Likely. Checked 2026-12-21. Not found in SciX.*
- **Evidence.** Hasegawa (no. 799) lists a guest star. The Taejong sillok says only 有星出于斗魁,入于貫索: a star came out of the bowl of the Dipper and
  entered Guansuo. "Came out of ... entered ..." is how these annals write of meteors.
- **Register.** 1410 Dec 23.

### 41. Venus was not seen by day on 11 March 117
*Strong. Checked 2026-12-21. Not found in SciX.*
- **Evidence.** The Hou Hanshu says it was, but Venus was then 3° from the Sun, behind it, and within 9° through February and March. The planet or the
  day in the text is wrong.
- **Register and code.** 117 Mar 11; `research/planets_named.py`.

## Texts: copies, readings and translations

### 42. The early Joseon annals repeat whole sets of meteors
*Strong that they are repeats, open which copy is right. Checked against the online Sillok on 2026-12-21. Not found in SciX.*
- **1397 and 1398.** Two meteors have the same words in the 2nd month of both years, the first on day 5 of each, the second on day 25 in 1397 and day 23 in 1398.
- **1413.** Meteors from mid-sky to the north-west and from Bi to Shi stand on days 29 and 30 of both the 4th and the 6th month.
- **1414 and 1415.** Three meteors in the same order stand in the 9th month of both years, on days 8, 18, 24 and 8, 19, 25.
- **Which copy.** For the third, 1415 has the right name of the asterism, 北河, and 1414 has it turned round, 河北. That may point to 1415 as the better text.
- **Why it matters.** Counts of meteors from the Sillok, used to study showers, count these twice.
- **Register.** 1397 Mar 4 and 24; 1398 Feb 21 and Mar 11; 1413 May 28 to Jul 27; 1414 Sep 21 to Oct 7; 1415 Oct 10 to 27.

### 43. David Fabricius saw that auroral rays do not meet at the zenith
*Strong for the text. Checked 2026-12-21. Not found in SciX or on the web. The letter has been in print since the 19th century, so Kepler scholars may know it.*
- **Text.** To Kepler, Easter 1607: "For I have several times observed that the point to which the darts run is not quite in the zenith but about 10 degrees
  from it toward the south, yet so that they do not wholly meet in the point itself but leave a certain round space free." (Our translation; Emden yearbook 7, p. 51.)
- **Why it matters.** This is the auroral corona, whose rays seem to meet where the Earth's magnetic field points. In northern Europe that is south of the zenith.
- **Could be wrong.** With a dip near 72°, as measured at London about 1600, the point should lie some 18° south. His "about 10" is too small, but on the right side.
- **Register.** 1612 Aug 29.

### 44. Passages we translated ourselves
We know of no English version of these, but have not searched for one, except where noted. The register paraphrases them; none has been checked by a specialist.
- Tycho Brahe's weather diary (Danish, German and Latin) and the auroras in his observing log (Latin): nos. 1, 22, 26 and 29.
- David Fabricius's calendar and his letter to Kepler (Latin and Low German): nos. 30 and 43. One date, 28 January 1604, is hard to read in the scan.
- The canon of Vysehrad (Latin): no. 39. Matteo Villani on 1354 and 1361 (Italian): no. 8.
- The Joseon Sillok for 1392-1499 (classical Chinese). An official Korean translation exists; we used it as a check.
- The Kaiyuan zhanjing on 210 BCE (classical Chinese) and the Babylonian tablet BM 45608 (from Oracc's transliteration): no. 5.

## Tests over many records

| No. | Question | Result | Code |
|---|---|---|---|
| 15 | Do red glows crowd around sunspots seen by eye, 300-1609? | *Suggestive.* 8 of 112 spots have a glow within three days, against 2.3 by chance; none of 68 shifts does as well. It was 7 before Fabricius's diary, which nobody chose for its sunspots, added the pair of 1604. Beyond a week or so the match may only show that both follow active decades. | `research/sunspots_auroras.py` |
| 16 | Do possible auroras of 960-10 BCE follow the solar cycle in tree rings? | *Null.* No closer to the peaks than chance. | `research/solar_cycles_bce.py` |
| 17 | The same for 976-1441 | *Suggestive.* European and Syrian glows fall in stronger cycles (2 of 116 random shifts do as well); East Asian glows show little. | `research/solar_cycles_medieval.py` |
| 18 | Do the records of 1559-1640 follow the cycles that Petrovay et al. (2026) found? | *Weak* for European glows (67% of years in the active part, 60% by chance, 7 of 80 shifts do as well), and the sources overlap. It was 71% and 4 of 80 before the diaries of Tycho and Fabricius were added. *Null* for sunspots and Korean glows. | `research/solar_cycles_1540_1640.py` |
| 19 | Did dimmed or blood-red Suns of 180-800 follow eruptions? | *Suggestive.* 6 of 17 fall near a large eruption in the ice record of Sigl et al. (2022), against 2.6 by chance. Two of the six, 536 and 626, were known. | see `LEADS.md` |
| 20 | Do great comets, taken back one orbit, match old records? | *Null* as a whole: 18 of 55, about 11 by chance. The best single case is no. 6. | `research/previous_visits.py` |
| 21 | When did the planets really gather in the years the texts name? | The Han founder's gathering came in May 205 BCE, not 207; that of 1186 was too near the Sun to see. The Songshu's undated gathering under Duke Huan fits best on 10 January 661 BCE. The figures are ours; we have not searched for earlier studies of these two dates. | `research/planet_gatherings.py` |
| 25 | Do East Asia and the West record glows on the same nights, 300-1770? | *Null.* 7 of 316 western nights have an East Asian glow within a day, against 4.1 by chance; 12 of 80 shifts do as well. A first run without Tycho's diary looked better (2 of 80), so do not lean on it. | `research/glows_two_continents.py` |
| 28 | Do the 77 aurora nights of Tycho's diary return after 27 days, as the Sun turns? | *Null.* 19 pairs of nights lie 25-29 days apart, against 17.7 by chance. The nights do favor a dark Moon: 28 in the week after new Moon, 11 in the week after full. | `research/hven_aurorae.py` |
