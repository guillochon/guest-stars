# Findings of our own

Results of this project that are in none of the sources we read: records we linked to one another, dates or kinds we corrected, and
tests we ran. `LEADS.md` holds open questions; this file holds what we concluded, including tests that found nothing.

**What belongs here.** A claim goes in only if the reasoning or the calculation is ours. If a source says it first, it stays in the
register with its citation. If we later find that someone published it before us, keep the entry, name them and mark it *known*.

**How sure.** *Strong*: a calculation or an original text settles it. *Likely*: the evidence points one way, but another reading is
possible. *Suggestive*: worth following, could be chance. *Null*: we tested it and found nothing.

**Is it new?** "Not found in SciX" means that a full-text search on 2026-12-21 found no paper that says it. "Not searched" means
only that our sources do not say it. Neither proves that a claim is new. None of this has been reviewed by anyone outside the project.

**Planet positions.** Every planet position quoted here was checked on 2026-12-21 with the Swiss Ephemeris, a standard package
(`research/ephemeris.py`), except the Saturn measurements used for the comet of 1585 in no. 29. Five numbers were corrected; no conclusion changed.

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
  204 BCE. The full argument is in `research/closed_leads.md`.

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
- **Register.** 1117 Dec 16, which now names the copy. The row of 1118 was removed on 2026-12-24.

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

### 24. The aurora of 6 October 1138 was seen in China and Korea on one night, and in England on the next
*Likely. Added 2026-12-21, corrected 2026-12-22: Bohemia is out (finding 105). Not found in SciX.*
- **Evidence.** The Songshi and the Goryeosa have a red vapor in the north on 6 October. John of Worcester has a red northern sky with rays on the 7th, and Michael the Syrian a red sign in the north that month.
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

### 55. The star over the Moon's horn at Prague and "Saturn at midday" at Constantinople, April 1283, are both Venus
*Strong for the astronomy. Checked 2026-12-21. The Prague star as Venus is known (Martínez Usó & Marco 2019); Constantinople and the link not found in SciX or on the web*
- **Claim.** Pachymeres (Andronikos I.16) reports a star seen at midday about Easter 1283, which experts said was Saturn. It was Venus, the star that the
  Prague annals put over a horn of the Moon at the start of that April.
- **Evidence.** Saturn was at magnitude 0.5 and below the horizon at noon all through April. Venus was at -4.6, 38° to 44° east of the Sun and more than 50° high at noon. At
  Prague the Moon came within 0.3° of Venus on the evening of 2 April; by 5 April, the day in the text, it was 41° away.
- **Also.** Pingré has the Prague star under 1285 and doubted it, because the Moon was new then. The year is 1283.
- **Could be wrong.** Failler's chronology for 1264-1282 (1981) stops before the star; the edition and the later chronology are unread and may discuss it.
- **Register and code.** 1283 Apr 2; 1283 Apr; 1285 Apr 5; `research/ephemeris.py`.

### 57. The star that Caesarius of Heisterbach's Jews took for a sign of the Messiah was probably Halley's comet in 1222
*Likely. Checked 2026-12-21. Not found in SciX or on the web*
- **Text.** Dialogus miraculorum X.26: "similarly this year", for two weeks after sunset, a star so large that it gave light like a fire.
- **Claim.** Pingré put it under 1208 and could not rule out Venus; Hasegawa's comet no. 665 rests partly on it. The year is 1222.
- **Evidence.** The same book, chapter 48, says "in the present year, which is 1222". Halley's comet was an evening object in the west from about 5 September 1222, and at
  its best for the next two weeks.
- **Could be wrong.** Venus was a brilliant evening star too from about April to July 1222. But it stays for months, not two weeks, and comes back every 19 months, so nobody would take it for a new sign.
  The work grew over several years (about 1219-1223), so "this year" in one chapter need not be the year of another.
- **Left for 1208.** One chronicle's bare comet.
- **Register.** 1222 Sep 10; 1208.

### 60. The French comet of July 1223 may be Halley's comet of 1222
*Suggestive. Checked 2026-12-21. Not found in SciX.*
- **Claim.** Pingré held the comet that "foretold" the death of Philip Augustus to be distinct from Halley's. The two may be one.
- **Evidence.** The canon of Tours (Recueil 18, p. 303) has the comet "in those days", eight evenings running, directly after the crowning of the boy king Henry, which was in May
  1222 although he tells it under 1223. He gives no month. The date "early July" first stands in Nangis, who repeats him decades later. Several
  annals have the comet of 1222 and the king's death side by side, and the Recueil's own index files the Tours passage under autumn 1222.
- **Could be wrong.** The canon was a contemporary. A Japanese chronicle has a comet in August 1223, although Ho counts that too as Halley's.
- **Register.** 1223 Jul; 1222 Sep 10.

### 256. The comet that Hevelius dates to 1200 is Ibn Ridwan's supernova of 1006

*Strong. Not searched; earlier studies of the supernova may say it already. Added 2026-12-27.*

- **Evidence.** The *Cometographia* (1668, p. 824) lists under 1200 a round comet three times as large as Venus, as bright as a quarter of the Moon, at 15 degrees of Scorpius, which was seen by "Haly Ben Rodoan" in his youth. These are Ibn Ridwan's words on the star of 1006, and Hevelius cites the same book and chapter (Quadripartitum 2.9).
- **What follows.** A comet of 1200 in later lists that rests on this passage should be deleted.
- **Register.** 1006 May 1.

### 257. The comet of September 1647 stood in Coma Berenices, not in Corona Borealis

*Strong for the place, likely for how the mistake arose. Not searched. Added 2026-12-27.*

- **Evidence.** Hasegawa (1980, no. 980) has it first seen in Corona Borealis. Hevelius, who had the observer's drawing, puts it in Coma Berenices, about 10 degrees from Arcturus, in his text (pp. 456, 886) and on his chart (p. 457).
- **Could be wrong.** The two names may have been confused by Hasegawa or by a source between, which we have not seen. The p. 456 text prints "ab Austro" for "ab Arcturo".
- **Register.** 1647 Sep 29.

### 258. The Chinese star shower of spring 1506 is a misquotation: the chronicle has one star like the Moon

*Strong for the reading. Not searched. Added 2026-12-28.*

- **Evidence.** Imoto & Hasegawa (1958, no. 17) list a shower for the 3rd month of Zhengde 1, from the *Ming zhaodai dianze*. The Gujin tushu jicheng (1726) quotes that chronicle with 隕星如雨, "stars fell like rain". The edition of 1600 prints 隕星如月, "a fallen star like the Moon" (book 24, folio 6; https://archive.org/details/02079796.cn/page/n12).
- **What follows.** The entry should leave the lists of showers. It was probably one fireball.
- **Could be wrong.** The two characters look alike, so the printer of 1600 could have made the slip, and not the encyclopedia. We have not seen a second edition of the chronicle.
- **Register.** 1506 Mar-Apr.

### 259. The comet that sentries saw at Kupang on 12 December 1682 was not Halley's

*Strong that it was not Halley's comet, likely that it was a comet. Searched in the VOC archive and the web, not in SciX. Added 2026-12-28.*

- **Evidence.** The journal of fort Concordia reports a comet in the southeast at half past two in the morning, with its tail upward to the northwest. By the orbit of 1682, Halley's comet stood 1 degree above the horizon at that hour, at about magnitude 8 to 10. The same calculation puts it in the west-northwest on the evening of 7 September, where the journal reports it.
- **No second witness.** The machine-read text of the Dutch East India Company's archive gave no other comet for November 1682 to January 1683. Its dated reports are of August and September. The *Qingshi gao* and Hasegawa (1980) list none.
- **Not the banner star of Vietnam.** The *Dai Nam thuc luc* has a banner star in the southeast on a wuyin day of the 11th month of 1683 (28 December). It is not the same comet entered a year late: the 11th month of 1682 has no wuyin day.
- **Could be wrong.** The sergeant passed on what the sentries said, and nobody else saw it. Machine-read text misses words. An outburst of Halley's comet by several magnitudes is not excluded, only unlikely.
- **Register and code.** 1682 Dec 12 (new); `research/comet_timor_1682.py`.

### 284. The comet of 1590 was probably seen in Yunnan before Tycho Brahe found it
*Likely. Added 2026-12-31. Not found in SciX (2026-12-31); Kronk (1999) is not checked.*
- **Claim.** The gazetteer of Yunnan reports a broom star in the southeast in the 18th year of Wanli, gone after 10 days, without a month. Hasegawa (1980, no. 944) takes it for Tycho's comet. But from 5 March on that comet was in
  the northwest in the evening. It fits the southeast only in the weeks before.
- **Calculation.** By Hind's orbit it stood low in the southeast before dawn at Kunming from about 5 to 24 February, at most 7 degrees up when the Sun was 9 degrees below the horizon, at a bearing of 118 to 134 degrees. It then passed
  within about 10 degrees of the Sun near 28 February. The year Wanli 18 began on 4 February, so the season agrees. Several hundred orbits that stay within a quarter of a degree of Hind's on Tycho's days all give the same.
  Hind's orbit fits Tycho's places to 0.1 degree ([Hind 1846](https://scixplorer.org/abs/1846MNRAS...7..168H/abstract)), so that margin is wide.
- **Why it was missed in Europe.** It was at declination -34 to -22 degrees, too low for Hven.
- **What was known.** That the two are one comet is Hasegawa's. Hasegawa does not say that the direction fits only February. Hind and Green (2004, thesis, section 8.8.4) mention no Chinese record of it.
- **Could be wrong.** The record has no month and may be of another comet. Green suspects that the comet flared up near the day on which Tycho found it; then it may have been too faint in February. Without a flare, Green's figures
  (absolute magnitude 5, give or take 1) make it about magnitude 2.4 on 10 February and 1.7 on the 20th, before the loss of light near the horizon.
- **Not checked.** The entry for 1590 in Kronk (1999), of which we have only the first pages, and the Beijing compilation of 1988. Hind's paper also names Martin Mylius's annals of Görlitz and a treatise by Matthias Menius (1591),
  which might report an earlier sighting.
- **Register and code.** 1590 Mar 5; `research/comet_1590.py`.

### 286. A Spanish ship saw the sungrazing comet of 1618 off Brazil days before anyone else is known to have
*Likely. Added 2027-01-02. Not found in SciX (2027-01-02).*
- **Claim.** The "very large comet" that the brothers Bartolomé and Gonzalo García de Nodal logged in the southwest on 6, 7 and 8 November 1618, at 14 to 18 degrees south, was C/1618 V1, at its passage by the Sun.
- **Calculation.** By the orbits of Meyer and Kronk (2026), the comet stood at azimuth 245 to 253 degrees at dusk, its head at the horizon and within 0.1 au of the Sun on those evenings, with the tail upward on the 6th. The great comet
  C/1618 W1 was then only in the morning sky, in the southeast.
- **What was known.** Markham (1911) took it for the great comet of that winter. Meyer and Kronk give 9-10 November for the first certain sight. Struyck (1740, as Pingré cites it) already had reports of 7 November from Speyer and from a Dutch ship near Jacatra.
- **Could be wrong.** The log gives no hour. On the evening of the 7th the comet was at the Sun, and two of the three orbits tried turn the tail below the horizon; only the third leaves it up. The ship's longitude is our estimate.
- **Register and code.** 1618 Nov 10; `research/comet_nodal_1618.py`.

### 287. The comet of a Dutch sailor at the Cape in April 1748 was one of the two known comets, not a third
*Likely for the Cape, open for Dresden. Added 2027-01-02. Not found in SciX (2027-01-02).*
- **Claim.** The comet seen at the Cape of Good Hope at four in the morning on 24 April 1748 fits C/1748 H1. Pingré (1784) joined it with Kindermann's sights of 28 April and 3 May as a third comet, and Hasegawa (1980, no. 1028) follows him.
- **Calculation.** C/1748 H1 rose there just before three, at azimuth 74 degrees, and was 13 degrees high at four, at azimuth 65. The sailor says that it rose in the east by north (79 degrees). It was going north by about 4 degrees of latitude a day, which explains why it was lost.
- **Could be wrong.** The sailor puts it near the beginning of Aries; the orbit puts it in longitude 344 degrees, 20 degrees north of the ecliptic. Kindermann's places fit neither known comet well, and do not agree with each other (Pingré).
- **Register and code.** 1748 May "Comet 1748 a" and "Comet 1748 I"; `research/comets_struyck_ships.py`.

### 288. Sailors reported Halley's comet, in 1759, among the first after it had passed the Sun
*Strong. Added 2027-01-02. Not found in SciX for CLIWOC and comets (2027-01-02); Kronk (1999) is not checked.*
- **Claim.** The Dutch ship *Noordbeveland* logged a comet in the east in the night of 28 March 1759, in the southern Indian Ocean at 40 degrees south. That is the third known sight of Halley's comet after its passage on 13 March, three or four days before Messier's.
- **Evidence.** By the orbit it rose there between three and four in the morning in the east, 9 degrees high at four. Pingré has only La Nux on Bourbon (26 March) and sailors at Lisbon (27 March) before that.
- **More logs.** The *Haarlemmerhout* (4 April) and the *Suriname* (26-28 April, 10 to 13 degrees high in the south) also fit the orbit.
- **Could be wrong.** "Third known" rests on Pingré's list. Other ships' journals may hold earlier sights.
- **Register and code.** 1759 Apr; `research/comets_ship_logs.py`.

### 289. C/1853 G1 was an easy sight for ships in the far south, though lists put it at magnitude 6
*Strong. Added 2027-01-02. Not found in SciX for CLIWOC and comets (2027-01-02).*
- **Claim.** Five ships noted this comet between 29 April and 3 May 1853, when it was 0.09 to 0.2 au from the Earth. One calls it bright and one good-sized, and HMS *Rattlesnake* measured a tail of 4 degrees 52 minutes.
- **Evidence.** All five places fit the orbit. The *Rattlesnake*'s distance from Sirius is 34.3 degrees against 35.4 calculated. Its distance from Pollux does not fit (52.3 against 63.6) and is probably a misprint or another star.
- **Why it matters.** Hasegawa (1980, no. 1125) gives a maximum of magnitude 6. Magnitudes of southern comets in such lists rest on northern observers.
- **Could be wrong.** No log gives a magnitude.
- **Register and code.** 1853 Apr; `research/comets_ship_logs.py`.

### 290. HMS *Niger* found the great comet of 1861 for itself
*Strong. Added 2027-01-02. Not found in SciX (2027-01-02).*
- **Claim.** Officers of HMS *Niger*, between New Zealand and Cape Horn, found the comet on 3 June 1861 without knowing of Tebbutt's discovery of 13 May. On 10 June they measured it 39 degrees 46 minutes from Achernar and 35 degrees 21 minutes from Canopus.
- **Calculation.** The orbit gives 39.8 and 35.4 degrees.
- **What was known.** The letter was printed in the *Nautical Magazine* of 1863 (pp. 304-306). We have not seen it used.
- **Register and code.** 1861 Jul; `research/comets_ship_logs.py`.

### 291. Dutch company journals place six comets in the sky of the Indies, and the places fit the orbits
*Strong. Added 2027-01-02. The archive's transcriptions were searched; not found in SciX for CLIWOC and comets (2027-01-02).*
- **Claim.** Ships and posts of the Dutch East India Company noted the comets of 1664, 1680, 1689, 1723, 1742 and 1744, and their directions, heights and distances from stars fit the known orbits.
- **The best series.** For 1689 the head's bearings from the sea near Ternate on 11, 15, 18 and 22 December are 125, 131, 140 and 146 degrees; the orbit gives 128, 136, 142 and 150. For 1742 five posts from Masulipatnam to Java and the Moluccas saw the comet between 1 and 12
  March, from the east to the north-northeast. For 1723 Cheribon and Bantam saw it on 12, 15 and 17 October, when it crossed the whole southern sky.
- **Why it matters.** The Ternate bearings of C/1689 X1 and the distances of C/1680 V1 are measurements that we have not seen in the literature on these comets; Kronk (1999) is not checked.
- **Could be wrong.** The text was read by machine and checked only where we use it. Ship's bearings are good to about 5 degrees at best, and the compass error is not known.
- **Register and code.** 1664 Nov 17, 1680, 1689 Dec, 1723 Oct, 1742 Mar, 1744 Feb; `research/comets_company_journals.py`, `research/comets_struyck_ships.py`.

### 292. La Nux's measurements of the comets of 1766 and 1770 were good, and may improve the orbit of a lost comet
*Strong for the quality, suggestive for the orbit. Added 2027-01-02. Not found in SciX (2027-01-02).*
- **Claim.** Pingré (1784, pp. 78-82) found La Nux's distances of Helfenzrieder's comet (D/1766 G1) from the island of Bourbon up to two degrees wrong, and denied that the star beside the comet on 8 May was Mu Piscium. The modern orbit shows that La Nux was right.
- **Calculation.** Ten distances from Gamma Pegasi and Beta Ceti, 29 April to 6 May 1766, differ from JPL's orbit by 0 to 11 arcminutes. Mu Piscium stood about a third of a degree from the comet on 8 May. Of 30 distances of Lexell's comet in June 1770, 25 are right to 16 arcminutes;
  four are off by 20 to 38, and one is 5 degrees too small, a slip of writing or of our reading.
- **A new piece of orbit.** From 9 to 13 May La Nux timed the comet and Mu Piscium as they rose over the same mountain. By JPL's orbit the comet should then have come up sooner behind the star: it would have stood 12 to 28 arcminutes higher than La Nux's times allow. JPL's orbit rests on 9 April to 3 May, so these notes lie beyond it. One orbit that
  also fits them has a period of 4.40 years in place of 4.35, which is within its error.
- **Could be wrong.** Messier's own positions were not fitted; JPL's orbit stood in for them, so the fit is a test and not a new orbit. JPL's arc probably includes La Nux's points up to 3 May, so the agreement up to that day is not independent. The comet was faint and its center hard to see after 9 May.
- **The Cape.** A measurement at the Cape of Good Hope on 8 May (Venus to the comet 16 degrees 46 minutes) is 2 degrees too large.
- **Register and code.** 1766 Apr, 1770 Jun; `research/comets_la_nux.py`. The notes are Ms. 2319 of the Bibliothèque Sainte-Geneviève (https://archive.org/details/BSG_MS2319).

### 293. Two Spanish ships support the aurora of Senegal on 28 June 1778
*Likely. Added 2027-01-02. Not found in SciX for CLIWOC and aurora (2027-01-02).*
- **Claim.** Angot's list has an aurora in Senegal on 28 June 1778, without a source. The *Astuto* (36 degrees north) and the *Liebre* (31.5 degrees north) logged the same aurora at sea that night. The *Astuto* saw red from 10 to 50 degrees high.
- **Could be wrong.** Senegal is 15 degrees farther south than the *Liebre*. The logs make the report easier to believe but do not prove it.
- **Register.** 1778 Jun 28.

### 294. On 13 July 1787 auroras were seen in both hemispheres
*Likely. Added 2027-01-02. Not found in SciX for CLIWOC and aurora (2027-01-02).*
- **Claim.** The East India ship *Lord Walsingham* saw southern lights at 37.6 degrees south in the Indian Ocean in the night in which Angot lists an aurora from Rome to Berlin.
- **Chance.** An aurora on a random night of those years would match a night in Angot's list this well about once in 50 times.
- **Could be wrong.** The log is dated 14 July. British logs ran from noon to noon, so the night is that of the 13th.
- **Register.** 1787 Jul 13.

### 295. A great naked-eye sunspot seen from a ship in Japan on 10 and 11 May 1731
*Likely. Added 2027-01-02. Not found in SciX among 17 papers on naked-eye sunspots that name 1731 and Japan; their tables are not all read (2027-01-02).*
- **Claim.** The journal of the Dutch post at Nagasaki reports a dark brown ball in the middle of the rayless, blood-red Sun before sunset on 10 May 1731, seen by three people in the Inland Sea, and again the next morning.
- **Calculation.** The Sun's disk turns by about 110 degrees for an onlooker between that evening and the next morning. That explains why the ball, first a little to the west, was then a little to the east.
- **Could be wrong.** A planet is excluded, because no transit fell in 1731. That it was a spot rests on the same mark on two days.
- **Register and code.** 1731 May 10-11; `research/ship_log_checks.py`.

### 299. A second comet of April 1742 is missing from the modern list
*Suggestive. Added 2027-01-02. Not found in SciX (2027-01-02); Kronk (1999) is not checked.*
- **Claim.** Three Dutch ships between Batavia and the Cape saw a comet low in the southeast and east by south on the mornings of 11 and 14 April 1742, with a tail of 30 degrees on the 14th. Struyck collected the reports and Pingré (1784, pp. 47-49) repeats them. Hasegawa (1980) lists none.
- **Calculation.** The comet that Europe was watching (C/1742 C1) was about 45 degrees below their horizon.
- **Could be wrong.** All three reports come through Struyck, and the originals are not found. The tail's length is from one ship.
- **Register and code.** 1742 Apr 11-14; `research/comets_struyck_ships.py`.

### 300. A white sword over the fleet off Bombay in February 1529 was the long light of China
*Strong. Added 2027-01-02. Not found in SciX (2027-01-02) or in Pingré (1783); Kronk (1999) is not checked.*
- **Claim.** In the night before Ash Wednesday 1529, off Bombay, Portuguese and Gujarati crews saw a white shining sign like a broad sword from northwest to southeast (Couto, Década 4, book 5, ch. 5, pp. 356-360). It is the long light that China reports from Kui to Shen, which finding 227 dates to these weeks.
- **Calculation.** On 9 February 1529 at half past six in the evening Kui stood at azimuth 298 and Shen at about 150 over Bombay, so the Chinese line ran from northwest to southeast there. The thin Moon set less than an hour after the Sun.
- **Date.** Couto writes 6 February, but names Ash Wednesday, which was the 10th.
- **Could be wrong.** The zodiacal light lies along much the same line on a moonless February evening, though not as far as Shen. Couto wrote some 70 years later, and the other chroniclers of the battle do not mention the sign.
- **Register and code.** 1529 Jan 24; `research/comets_portuguese_fleets.py`.

### 301. The comet that Cabral's fleet saw on the South Atlantic in May 1500 was the comet of China
*Strong. Added 2027-01-02. The comet of the fleet is known from Barros; the link was not found in SciX (2027-01-02) or in Pingré (1783). Kronk (1999) is not checked.*
- **Claim.** Barros (1.5.2) and Castanheda (vol. 1, pp. 97-98) tell of a great comet seen from 12 May 1500, for eight or ten days, between Brazil and the Cape of Good Hope. China reports a broom star at Leibizhen from 8 May.
- **Calculation.** At 30 degrees south and 25 degrees west, the stars of Leibizhen rose in the east-southeast about midnight. Castanheda puts the comet in the east, and Barros toward the Cape.
- **Use.** It is the only southern sighting that we know of this comet, which Hasegawa & Nakano (1995) identify with C/1861 J1.
- **Could be wrong.** Neither chronicler sailed with the fleet, and neither gives a place among the stars.
- **Register and code.** 1500 Apr; `research/comets_portuguese_fleets.py`.

### 302. Las Casas's burning sword over Hispaniola was probably the light of November 1509
*Likely. Added 2027-01-02. Not found in SciX (2027-01-02) or in Pingré (1783).*
- **Claim.** Bartolomé de las Casas, who lived on Hispaniola, remembered a comet like a burning sword from the time when Diego de Nicuesa's men were leaving (Historia de las Indias 2.68). Nicuesa sailed in late November 1509. Cairo reports a light like a ship's mast at dawn in October or November, and Zabid one like the end of a rainbow from 11 November, for about thirteen nights.
- **Could be wrong.** Las Casas gives no date, no direction and no hour, and adds "if I have not forgotten". The comet of the Vietnamese annals, in the west from 12 November, would also fit.
- **Question.** Mexico's light in the east, seen for more than 40 nights "about 1509", may be the same object. Its date is too loose to decide.
- **Register.** 1509 Oct-Nov; 1509.

### 303. Knox's comet dates the revolt at Nilambe to the last days of December 1664
*Likely. Added 2027-01-02. Not found in SciX (2027-01-02).*
- **Claim.** Robert Knox dates the revolt against the king of Kandy to 21 December 1664. That is 31 December in the new calendar. Knox says that the comet stood overhead and that its tail turned from west to east on the very night after.
- **Calculation.** By the orbit of C/1664 W1 the tail swung from west to east over Ceylon between 29 and 30 December.
- **Could be wrong.** The king's own letter, in Dutch translation (VOC 1245, scans 921 and 1031), gives a Tuesday and the fifth day of the Moon in January. 20 January 1665 fits both, but the news could hardly have reached Cochin by 7 February, when the Dutch there wrote of it. 30 December was also a Tuesday.
- **Register and code.** 1664 Nov 17; `research/comet_1664_kandy.py`.

### 304. The aurora seen at Sydney on 5 September 1788 was followed the same day in Europe
*Likely. Added 2027-01-02. Not found in SciX (2027-01-02).*
- **Claim.** John White saw an aurora australis at Sydney Cove about half past six in the evening on 5 September 1788. European observers report an aurora on the evening of the same date, about eleven hours later.
- **Use.** It is an early pair of southern and northern displays from one magnetic storm.
- **Could be wrong.** Auroras were frequent near the sunspot maximum of 1788, so the match may be chance.
- **Register.** 1788 Sep 5.

### 305. A fireball of 17 August 1686 was seen over 400 kilometers of the Moluccas
*Likely. Added 2027-01-02. Not found in SciX (2027-01-02).*
- **Claim.** The journal of Banda reports a lump of fire from the east that broke up near Gunung Api at half past six. A letter from Ambon of 9 October 1686, with Rumphius among its signers, says that the fire was also seen at Hila and on Buru, without a bang.
- **Could be wrong.** The letter gives no date, and puts Buru an hour earlier, which one fireball cannot be. Hours were kept by sandglass.
- **Same letter.** It says that the comet stood by the Great Dog on 26 August. By calculation it passed Sirius on the 17th and was 40 degrees away on the 26th.
- **Register and code.** 1686 Aug 17; 1686 Aug; `research/comets_southern.py`.

### 306. The "comet" under the Pole Star on 14 November 1895 was probably the trail of a Leonid meteor
*Suggestive. Added 2027-01-02. Not found in SciX (2027-01-02).*
- **Claim.** At 4:30 in the morning the log of USS Essex (23.8 N, 28.8 W) reports an object like a comet, with a tail of about 3 degrees, 8 to 10 degrees under the Pole Star. It was probably the trail of a Leonid fireball.
- **Calculation.** The comets Perrine (C/1895 W1), Brooks (C/1895 W2) and Swift (D/1895 Q1) stood in the east, the southeast and the west. The point from which the Leonids come was 61 degrees high.
- **Evidence.** The logs of 15, 16 and 17 November, with clear skies, do not mention the object.
- **Parallel.** On 12 April 1894 the trail of a meteor over the German bark *Gotha* in the South Atlantic drew together around a starlike point until it "looked exactly like a comet", and passed behind a cloud after about three minutes (*Annalen der Hydrographie* 24 (1896), pp. 330-331).
- **Could be wrong.** The officer does not mention a meteor, or say how long the object lasted. A comet seen once cannot be excluded.
- **Register and code.** 1895 Nov 14; `research/comets_uss_essex.py`.

### 307. The comet logged on USS Essex on 24 November 1886 was Barnard-Hartwig's, not Finlay's
*Strong. Added 2027-01-02. Not found in SciX (2027-01-02).*
- **Claim.** The library catalog of the ship's logs names Finlay's comet. The log gives a comet 12 degrees high in the east-northeast at 4:30 in the morning, in the Arabian Sea, and this fits only comet C/1886 T1 (Barnard-Hartwig).
- **Calculation.** Barnard-Hartwig stood 13 degrees high at azimuth 76, where the log has about 73. Finlay's comet was 78 degrees below the horizon.
- **Register and code.** 1886 Nov; `research/comets_uss_essex.py`.

### 308. The fireball of Moshi dated 5 December 1895 may be the one of 5 December 1896 over Dar es Salaam
*Suggestive. Added 2 January 2027. Not found in SciX (2 January 2027).*

- **Claim.** Hans Maurer (1901, p. 33) prints 5 December 1896 for the fireball seen from Pangani to Mikindani at 6:35 p.m., and in the next sentence 5 December 1895 for a fireball as large as the Moon at Moshi "at the same time", half past six. The second year may be a slip or a misprint, and the two reports one fireball.
- **Calculation.** The directions from Dar es Salaam (southwest) and Pangani (south-southwest) cross 237 km from Dar es Salaam, and 115 km if Pangani's is half a compass point off. The direction from Moshi (south) crosses that from Dar es Salaam at 303 km, and at 163 km if it is half a point off. A burst 30 degrees high at Dar es Salaam was then 68 to 98 km up in the nearer cases, which is a usual height for a fireball, and 144 to 188 km in the others, which is too high. At 6:35 the Sun was 7 degrees down and lit everything above 54 km, which explains the white cloud after the burst; by 6:50 it lit only what was above 115 km.
- **Could be wrong.** Maurer may mean the same hour a year earlier, and both dates are in bold type. The Moshi direction fits only with a shift of about half a point, and the colors differ (red at Moshi, red or green at Dar es Salaam). The logbook of the Moshi station would settle it.
- **Register and code.** 1896 Dec 5; `research/fireball_1896_east_africa.py`.

### 309. Some of the meteors that James Ross counted in the Arctic on 12 December 1824 may have been Geminids
*Suggestive. Added 2 January 2027. Not found in SciX (2 January 2027).*

- **Claim.** William Parry's third voyage reports five meteors in less than a quarter of an hour at Port Bowen at 11:15 p.m. on 12 December 1824, and "several very bright meteors" on the evening of 14 December, in a month with more falling stars than his men had ever known. This is the season of the Geminids, which were not recognized as a shower until the 1860s (a Chinese record of 1077 is the oldest proposed, by Hasegawa 1999).
- **Calculation.** The solar longitude was 263.7 degrees, 1.5 degrees after today's peak. The radiant stood 44 degrees up in the southeast. The bright third meteor ran slowly from near Beta Tauri to the Pleiades; its path drawn backward passes 5 degrees from the Geminid radiant.
- **Could be wrong.** The same path also passes 5 degrees from the radiant of the weaker northern Taurids. The fourth meteor went from nearly the same place toward Gemini, so it was no Geminid, and the fifth, low in the east, is undecided. Two observers and a quarter of an hour give a rate with a large error.
- **Register and code.** 1824 Dec 12; `research/geminids_1824_parry.py`.

### 310. The stars that shot over HMS Furious off Japan on 9 August 1858 were probably Perseids
*Suggestive. Added 2 January 2027. Not found in SciX (2 January 2027).*

- **Claim.** Sherard Osborn wrote that between 11 p.m. and 1 a.m., on the way to Shimoda, "hundreds" of stars shot "from the north-east to the west overhead". He took it for a sign of a storm. The British Association's catalog of 1865 lists only the one great meteor of that night.
- **Calculation.** The Perseid radiant stood 23 to 38 degrees up at azimuth 35 to 41 degrees (northeast) in those two hours, and the Moon was new and below the horizon. Meteors from there would cross the zenith toward the southwest and west. The night is two or three days before the usual peak.
- **Parallel.** On the night of 28 July 1840 meteors "in great numbers" were seen from HMS Erebus at 47 degrees south, 97 degrees east. The committee of 1865 compared them with a shower from near Fomalhaut. The radiants of the southern Delta Aquariids and of the Piscis Austrinids stood 48 and 58 degrees up there at midnight, also without a Moon. Ross says that the meteors went in all directions, so the record cannot tell the two apart.
- **Could be wrong.** "Hundreds" is a word and not a count. If it is right, the rate was well above what is usual two or three days before the peak. Osborn wrote for general readers, and no log of the ship has been checked.
- **Register and code.** 1858 Aug 9, 1840 Jul 28; `research/showers_over_warships.py`.

### 311. The fireball of 19 March 1849 burst about 30 km above the Deccan, west-northwest of Aurangabad
*Likely. Added 2 January 2027. Not found in SciX (2 January 2027).*

- **Claim.** George Buist (1850, pp. 209-211) printed letters about this fireball from nine or more places between Bombay and the Narmada. One writer guessed that it had gone from the Malsej Ghat toward Ellora, and another that it was 10 to 30 miles up. No path was worked out.
- **Calculation.** The directions of the burst in seven letters from six places, with three altitudes, fit one point well (chi-squared 7.8 for seven degrees of freedom, with 15 degrees allowed for a compass point and 10 degrees for an altitude). It is at 19.7 N, 75.05 E, 32 km up, about 35 km from Aurangabad. Leaving out any one letter moves it by 30 km at most on the ground, and by 13 km in height.
- **Check.** At Aurangabad, which was not used in the fit, the meteor passed overhead and thunder came after "some minutes, say three". The sound would have needed 2.4 minutes.
- **Could be wrong.** The height is poorly fixed (7 to 60 km at about 68 percent). The directions of the beginning do not agree with one another, so the path before the burst is unknown. Some of the letters answer earlier letters, so they are not fully independent.
- **Register and code.** 1849 Mar 19; `research/fireball_1849_deccan.py`.

### 312. The fire spirit that passed over Malacca belongs to 14 May 1828
*Strong. Added 2 January 2027. Not found in SciX (2 January 2027).*

- **Claim.** Buist's list of meteors (1850, p. 197) gives this fireball the date "14th ----, observed at Malacca", without a month or a year.
- **Evidence.** The Asiatic Journal for February 1829 (vol. 27, p. 231) reprints the same notice from the Malacca Observer of 20 May, among news of May to July 1828. The newspaper came out every second Tuesday. The issues of 12 and 26 August 1828, which the same volume quotes (p. 509), were Tuesdays, and 20 May 1828 was a Tuesday 12 weeks before the first of them. In 1827 the day was a Sunday.
- **Register and code.** 1828 May 14.

### 313. The falling stars that Charles Masson saw in Afghanistan were the Leonids of 13 November 1832
*Strong. Added 2 January 2027. Not found in SciX (2 January 2027).*

- **Claim.** Masson (1839, p. 98; again in 1842, vol. 2, pp. 419-420) tells of numberless falling stars before daybreak at Seghan, near Bamian, seen also at Kabul and on the Jhelum, without a date.
- **Evidence.** Masson's narrative gives Islamic dates for the first marches: the party left Kabul on 4 Jumada I and was at the Helmand on the 8th (29 September and 3 October 1832, within a day). After the shower the Hazara chief Yezdanbakhsh was put to death on a Friday in Rajab (24 November to 23 December). The great Leonid shower of 13 November 1832 is the one storm known in between, and it was seen in Arabia and India the same morning. Snow and an early winter fit too.
- **Could be wrong.** The shower is fixed only between early October and the end of December. Another unknown storm in those weeks is very unlikely.
- **Register and code.** 1832 Nov 13.

### 314. The comet reported from Canton in May 1820 was probably the star cluster Omega Centauri
*Likely. Added 2 January 2027. Not found in SciX (2 January 2027).*

- **Claim.** The Asiatic Journal (vol. 12, 1821, p. 487) prints a comet that Mr. Reeves found at Canton on 5 May 1820 in the body of the Centaur, tailless and "one of those called Hairy". No comet of May 1820 is in our register from any other source.
- **Calculation.** Reeves's line through the foot and the eastern arm of the Southern Cross passes 1.1 degrees from Omega Centauri. A line through the western foot of the Centaur (Hadar) and Epsilon Centauri passes 0.3 degrees from it. The cluster (magnitude 3.9) is the one object in that part of the sky that looks hairy and tailless to the naked eye. At Canton it stood 20 degrees up between 10 and 11 in the evening. The Moon was past full, and from 5 May to 12 May it was below the horizon in the evening, which explains why the object was noticed then and "has become of late more visible".
- **Could be wrong.** Reeves reports a small movement to the northeast, which a cluster does not have. Mu, Nu and Phi Centauri lie near the line of the Cross as well, so the lines alone do not fix the place, and a faint comet near them cannot be ruled out.
- **Register and code.** 1820 May 5; `research/comet_1820_canton.py`.

### 315. Kotzebue's second voyage is dated in the Julian calendar, and a meteorite confirms it
*Strong. Added 2 January 2027. Not found in SciX (2 January 2027).*

- **Claim.** The dates in Otto von Kotzebue's *A New Voyage round the World* (1830), on the Russian ship Predpriyatie, are
  Julian, 12 days behind ours. Kotzebue first saw the great comet of 1825 (C/1825 N1, Pons) on 10 September, not on 29 August.
  Our register had taken the printed date as Gregorian.
- **Evidence.** The introduction to volume 1 (p. 3) says that the voyage is reckoned in the "old style". Two events in the sky
  confirm it. Kotzebue watched the Honolulu meteorites fall on the morning after the ship anchored on 13 September (vol. 2, pp.
  250-251), so on 14 September. The missionaries William Richards (*Missionary Herald* 23, p. 43) and Hiram Bingham (*American
  Journal of Science* 49, pp. 407-408) both date the fall to 27 September 1825. At Kamchatka the ship's astronomer observed an
  eclipse of the Sun, printed as 14 July 1824 (vol. 2, p. 23). The only eclipse there that summer was on 26 June, which is 14 June in the old
  style, so that only the month is a slip.
- **Calculation.** The comet itself could not show the error. On the orbit it stood 5 degrees from Aldebaran on 29 August and 6
  degrees on 10 September, and the book says only that it was in the neighborhood of that star.
- **Could be wrong.** By Kotzebue's count the meteorites fell on 26 September, a day before the missionaries' date. We cannot say
  which count slipped. The comet may therefore have been seen a day later, on 11 September. The voyage of the Rurik (1815-1818)
  is different: in January 1817 the crew kept Christmas "according to the old style" in the days before 12 January, so that
  journal is in the new style, and the fireball of 2 March 1818 keeps its date.
- **Register and code.** 1825 Oct "Great comet of 1825 (Pons)", 1825 Sep 27 "Meteorites fall in the streets of Honolulu" (new);
  `research/comets_ship_logs.py`.

### 316. Sailors in the Arctic counted the Quadrantids at about 64 an hour on 2 January 1851
*Likely. Added 2 January 2027. Not found in SciX (2 January 2027).*

- **Claim.** A count in the handwritten newspaper of Horatio Austin's Franklin search ships, at Griffith Island in the Canadian
  Arctic, is an early rate for the Quadrantids: 16 shooting stars in a quarter of an hour on 2 January 1851 (*Arctic
  Miscellanies*, 1852, p. 251). The shower was first noticed in Europe about 1835 (Murray et al. 1980), and its narrow core is
  thought to be only 200 to 300 years old (Abedin et al. 2015), so rates from its first decades are of use to the models.
- **Calculation.** The civil day of 2 January 1851 at Griffith Island began at solar longitude 283.41 (J2000), 6 hours after the
  peak of the modern shower, and ended 30 hours after it. The Sun did not rise, the Moon was new, and the radiant never sets
  there and stood 36 to 60 degrees high. Ordinary nights of the Arctic winter gave about one tenth as many: Elisha Kent Kane
  counted 51 in eight hours on 14-15 November 1854 and "as many" in December and February (*Arctic Explorations* 1, p. 428).
- **Evidence.** The newspaper calls the first week of January "remarkable for the number of falling stars". It knew no name or date for
  the shower, so that the day was not chosen to fit one. On 2 January 1876 eight meteors in half an hour were counted from HMS
  Discovery, also in the high Arctic.
- **Could be wrong.** The hour is not given, and a quarter of an hour may have been picked because it was rich. The radiant is not
  given either: the meteors were seen in all parts of the sky, most of them in the southwest. 16 meteors alone leave an error of
  about a quarter in the rate.
- **Register and code.** 1851 Jan 2 "Sixteen shooting stars in a quarter of an hour in the Arctic night" (new), 1876 Jan 2-4,
  1854 Nov 14 (new); `research/quadrantids_arctic.py`.

### 317. A merchant captain's sextant followed the great comet of 1861 for a month, right to about a degree
*Strong. Added 2 January 2027. Not found in SciX (2 January 2027).*

- **Claim.** James Baillie of the British ship Saladin measured how far the comet of 1861 (C/1861 J1, Tebbutt) stood from bright
  stars on four dates between 8 June and 5 July, on the way from the Cape to Calcutta. The distances fit the modern orbit. The
  American ship Rival had met the comet in the South Atlantic on 30 May, and both logs are printed in the *Journal of the Asiatic
  Society of Bengal* 30 (1861), pp. 405 and 410.
- **Calculation.** Log and orbit: 8 June, Canopus 34 and 34.8 degrees, Achernar 37 and 38.6; 22 June, Canopus 44 and 43.3,
  Achernar 53 and 53.3; 27 June, Aldebaran 13 and 12.8; 5 July, Dubhe 6 and 5.8. From the Rival the comet was judged 10
  degrees high in the south-southeast at five in the morning. We calculate 7 degrees, and a direction nearer southeast by east.
- **Evidence.** Baillie's estimates on 8 and 27 June also follow the comet's approach to the Earth, from 0.66 to 0.16 astronomical units: first
  a star of the second magnitude, then a head two thirds as wide as the full Moon. Baillie recognized the comet of the northern evening sky on 5 July as
  the one of the southern mornings, six days after it had passed between the Earth and the Sun.
- **Could be wrong.** The printed log gives whole degrees. "Eridani Depernon" for Achernar is our reading of a misprint, and the distance
  on the same line supports it.
- **Register and code.** 1861 Jul "Great comet of 1861 (Tebbutt)"; `research/comets_ship_logs.py`.

### 318. The Wilkes expedition counted the Orionids on 18 October 1838, a year before the earliest sighting on Denning's list
*Likely. Added 2 January 2027. Not found in SciX (2 January 2027).*

- **Claim.** The 30 falling stars counted in half an hour from the USS Vincennes before dawn on 18 October 1838, "shooting in all
  directions from the constellations Gemini and Taurus", were Orionids (Wilkes, *Narrative* 1, 1845, p. 38). Denning (1888, MNRAS 48,
  112) credits Schmidt and Herschel with identifying the shower in 1863-65 and names Herrick's shower of 20-26 October 1839 as the
  only earlier one.
- **Calculation.** At 6.7 degrees north the radiant of today (94, +16), on the border of Orion, Gemini and Taurus, was 52 to
  78 degrees high from two to five in the morning. The Moon was one day before new and below the horizon. The solar longitude was 206.6
  (J2000), near the modern peak at 208, and 205.9 is the peak in Denning's own list. 30 meteors in half an hour is a rate of about 60 to
  75 an hour for a radiant overhead, about three times a modern Orionid return.
- **Evidence.** The observers named the radiant themselves, without knowing of a shower, and rightly placed it between the two
  constellations. On the USS Peacock, 60 miles away, the meteors were "much more brilliant and in greater numbers". On 14 November
  the same log puts the Leonids in Leo, so the watch knew how to trace meteors back.
- **Could be wrong.** We do not know how many people counted, and several would make the rate too high. Sporadic meteors and the Taurids are
  in the count. The printed log of the Vincennes does not mention the meteors on the 18th, only "several meteors" late in the evening
  before. Charles Erskine, a sailor, remembered "sixty or eighty falling in a minute" in 1890, which Wilkes does not support.
- **Register and code.** 1838 Oct 18 "Thirty falling stars from the Twins and the Bull" and 1838 Nov 13-14 (both new);
  `research/showers_wilkes.py`.

### 319. Most of the "August meteors" that Wilkes's officers counted in 1839 were not Perseids
*Strong. Added 2 January 2027. Not found in SciX (2 January 2027).*

- **Claim.** The 170 meteors counted from the USS Vincennes early on 9 August 1839, and the 105 of the next night, came mostly from southern
  showers and from no shower at all, although the watch was set for the August meteors. A rate for the Perseids must not be taken from them.
- **Calculation.** At 18.2 degrees south the Perseid radiant rose at about two in the morning and was 7 degrees high at three and 12 at four,
  when the count ended. It was below the horizon for nearly half the count, which began at half past twelve. If all 170
  had been Perseids, the rate for a radiant overhead would have been several hundred an hour.
- **Evidence.** Wilkes's order gave each watcher one quarter of the sky, so four people counted together. 49 an hour for four is
  an ordinary rate on a moonless night in early August, when the Southern Delta Aquariids are still active.
- **The same on HMS Erebus.** Ross set a watch for the August meteors on 8 and 9 August 1841 at 33.7 degrees south. 15 falling
  stars were counted from ten to eleven in the evening of the 9th, under a half-clouded sky, when the Perseid radiant was 34 degrees
  or more below the horizon.
- **Could be wrong.** The count for each hour is not printed: it may have risen steeply at the end. The notes of the watchers, with the place
  of each meteor among the stars, may survive in the papers of the expedition and would settle it.
- **Register and code.** 1839 Aug 9-10 "Four quarters of the sky watched for the August meteors" (new) and 1841 Aug 9 "Sailors posted to count falling stars on the Erebus" (new);
  `research/showers_wilkes.py`.

### 320. The comet in James Brooke's journal puts the voyage to Singapore in March 1843, not February
*Likely. Added 2 January 2027. Not found in SciX (2 January 2027).*

- **Claim.** In Mundy's edition of 1848, Brooke's journal has a date of 9 February in the text and the margin for the day after the
  Royalist left the Sarawak River. The same entry says that "every evening the comet is seen with a tail of at least twenty degrees".
  That is the great comet of 1843, and the entry was written about 9 March. Later lives of Brooke (St. John 1879, for example)
  take the February date from the journal.
- **Calculation.** On 9 February the comet was 0.76 au from the Sun, 18 days before it passed the Sun, and stood in the southwest
  at dusk (azimuth 233, 35 degrees high). On 9 March it was 0.49 au from the Sun and at azimuth 256 to 257. Brooke gives "west-south by
  half south". If that is west by south, half south, it means azimuth 253. Tails of 20 to 50 degrees were reported all over the world
  in the first half of March, and none before the last days of February.
- **Could be wrong.** If "west-south" means west-southwest, the bearing is azimuth 242, between the two. The comet may have been noticed
  from the first week of February, so a faint comet on the 9th is possible, but not with such a tail. The ship's arrival
  in the Singapore Free Press would settle it.
- **Register and code.** 1843 Feb "Great March comet of 1843"; `research/comets_ship_logs.py`.

### 321. Ships' officers measured comets with the sextant to about 4 arcminutes, and 20 of their figures can be corrected
*Strong. Added 2 January 2027. Not found in SciX (2 January 2027).*

- **Claim.** Monthly Notices printed tables of the distances of comets from bright stars and planets that captains and officers
  measured at sea. The Royal Society printed one from HMS Penguin (1853) and Nature four from the liner Oceanic (1882). We compared 305 distances from 23 or 24 ships and 11 comets, from the great comet of 1843 to Swift's comet of 1892, with
  the orbits. The median error is 4.4 arcminutes as printed, and 4.0 after the corrections below; 296 of 305 are then right to half
  a degree. The best sets are those of HMS Amethyst (0.3 arcminutes) and A. S. Thomson (0.7) in January 1884, and of Captain Metcalf on the Oceanic (0.8) in September 1882. A ship's sextant
  distance of a comet from this time can be used to check dates, places and orbits.
- **Corrections.** Eleven distances have a wrong star: Markab on the Earnock in January 1884 is Algenib (five distances),
  Bellatrix on the Earl of Shaftesbury in May 1886 is Betelgeuse (two), and on the Superb on 7 to 8 November 1882 "Achernar" is Canopus and
  "Canopus" is Sirius; for the other two see Main below. Seven have a wrong figure: Superb, 13 October 1882, Sirius 53°50'29" for 53°0'29"; 5 November 1882,
  Canopus 50°40'4" for 50°4'40"; 16 February 1884, Aldebaran 72°47'34" for 72°7'34"; Thomson, 17 January 1884, Markab 22°20'51" for 21°20'51";
  British Envoy, 26 January 1884, Canopus 75°27' for 85°27'; Anonyma, 30 December 1844, Fomalhaut 26°32' for 28°32'; Malabar, 13 March 1843,
  Canopus 65°30' for 69°30'. The Marco Polo distances of 22 October 1858 (Venus and Antares) fit 21 October, to 2 and 12 arcminutes.
- **Evidence.** For the comet of 1843, R. Main reduced the distances in 1847 and made three of these corrections (Regulus on the
  Malabar is Rigel, Fomalhaut on HMS Dublin is Achernar, and the Canopus distance above). We found the same three from the orbit before we read
  Main's memoir. R. L. Branham (2005) used sextant distances from Monthly Notices for the orbit of the comet of 1854; we
  know of no comparison of the ships.
- **Could be wrong.** A star or a figure was changed only where one simple change brings the distance to within about 20 arcminutes.
  Nine errors of 30 arcminutes or more are not explained. The largest are Thomson, 18 January 1884 (Markab, 53 arcminutes), Almora, 14 October 1882 (Procyon, 68), Superb,
  14 November 1882 (Canopus, 35), and all three distances of the Eaton Hall on 6 April 1892 (50 to 149). Ship's times and places are as printed,
  and for a few dates the place is ours; this matters only for refraction. Some tables are means of several readings.
- **Register and code.** The comets of 1843, 1844, 1853, 1858, 1881, 1882, 1884, 1886 (two), 1888 and 1892; `research/comets_sextant.py`.

### 322. The ship Superb may have met a strong shower of Southern Delta Aquariids in July 1879
*Suggestive. Added 2 January 2027. Not found in SciX (2 January 2027).*

- **Claim.** On 28 July 1879, at 7 degrees south in the Atlantic, D. W. Barker counted an average of three meteors a minute from midnight to
  four, and two a minute on the 29th. Barker printed the paths of 17 of them from star to star (Monthly Notices 40, pp. 364-365), without a word
  on where they came from. The date is that of the Southern Delta Aquariids, and the paths agree with that shower better than with chance.
- **Calculation.** Of 17 paths, 15 run away from the radiant, and five of these pass within 10 degrees of it when they are drawn backwards. For
  a random point of the sky the mean is 1.5, and the same meteors sent in random directions give five or more in 11 of 4,000 trials.
- **Evidence.** Other people far from Europe met many meteors on the same dates: HMS Erebus on 28 July 1840 (see finding 310), the Austrian
  frigate Novara in the tropical Atlantic between 27 July and 2 August 1857, and A. Poey at Havana on 27 and 28 July 1862. Neumayer found a
  maximum at Melbourne on 27 July to 2 August in 1858-1862 (British Association Report for 1868, p. 407).
- **Could be wrong.** Several places between Pisces and Phoenix do slightly better (seven paths), so more than one shower was probably
  active, and the rest were not members. Three a minute is many times the usual rate of this shower; the count may be of more than one
  watcher, or a guess. The Moon, 69 percent lit, set only after one in the morning on the 28th. A few star names are uncertain ("τ Eridani" stands for nine stars).
- **Register and code.** 1857 Jul 27-Aug 2, 1862 Jul 27-28, 1879 Jul 28-29; `research/aquariids_1879.py`.

### 323. The great meteor over the steamer Prometheus on 6 April 1888 probably grazed the Earth
*Likely. Added 2 January 2027. Not found in SciX (2 January 2027).*

- **Claim.** C. Weatherall Baker saw a meteor as large as the Moon cross the whole sky from the Prometheus in the Arabian Sea (10°20' N, 62° E). It
  rose in the north by west, passed over the ship and was last seen as a dull red ball a few degrees above the horizon in the south by
  east, after about 30 seconds (Nature 38, p. 203). Only a body that flies almost level through the upper air can do so, as the
  fireballs of 1783, 1860 and 1972 did.
- **Calculation.** For a level flight 50 to 70 km up, the path between 3 degrees on one side and 3 degrees on the other is 1,070 to 1,340 km, which
  takes 30 seconds at 36 to 45 km/s. The body came from near right ascension 43, declination +75, 75 degrees from the direction
  of the Earth's motion. From there a body on a closed orbit arrives at 40 km/s at most, so the time and the path agree if the height was nearer
  50 km, or if the time was a little longer.
- **Could be wrong.** One witness gives the time as "about" 30 seconds. If the meteor was lost at 10 degrees and not at 3, the path was much shorter and a
  steeper flight is possible. Nobody else is known to have reported it. Ships between Socotra, the Maldives and Bombay, and people in
  Sindh and Gujarat, may have seen it at about 11 p.m. Indian time.
- **Register and code.** 1888 Apr 6 "A meteor crosses the whole sky over the Arabian Sea"; `research/fireball_1888_prometheus.py`.

### 324. From a liner near the Azores the Leonid storm of 1866 was seen just as its source rose
*Likely. Added 2 January 2027. Not found in SciX (2 January 2027).*

- **Claim.** Edm. Guillemin was on the French liner Impératrice-Eugénie, 45 miles northeast of Flores, on the evening of 13 November 1866 (Comptes
  rendus 63, pp. 961-962). The falling stars all came from one point behind a low band of cloud, in the direction N 59° E. Those that passed overhead went
  from horizon to horizon and took six seconds. These were meteors that grazed the upper air while the radiant of the Leonids, the
  point in the sky from which they come, stood on the horizon.
- **Calculation.** We moved the radiant of the storms of 1999 to 2001 back to 1866. It rose at the ship at about 23:10 ship's time, at azimuth 59 to
  60 degrees, the direction that Guillemin gives. A Leonid that flies level 110 km up crosses the sky within 60 degrees of
  the zenith in 5 seconds.
- **The peak.** The stars fell fastest before 11 p.m., one in seven or eight seconds, and then slowed, although the radiant was climbing.
  That is 1 hour Universal Time, and the storm is usually put at its peak a few minutes after it.
- **Could be wrong.** Guillemin has the stars begin at about 10 p.m., when the radiant was still 11 degrees below the horizon; none could then have passed
  overhead. The ship's clock may have been up to an hour slow, or the times are rough.
- **Register and code.** 1866 Nov 14 "Leonid storm of 1866"; `research/leonids_1866_azores.py`.

### 325. The white band over Hobart on 8 June 1864 may have been a STEVE
*Suggestive. Added 2 January 2027. Not found in SciX (2 January 2027).*

- **Claim.** Francis Abbott at Hobart watched a narrow white band cross the whole sky from east to west for 55 minutes, apart from a strong aurora low in the south. It has the place, shape, time and length of life of the phenomenon that has
  been called STEVE since 2016.
- **Calculation.** Abbott says that at 8:45 pm the band ran from alpha Capricorni to alpha Leonis over Scorpius, Libra, Virgo and Jupiter. By our calculation its ends then stood 6 degrees high a little south of east and 13 degrees high in
  the west-northwest, and its middle 55 to 61 degrees high in the north. Abbott also gives an altitude of 60 degrees. So the band lay on the side of the equator as seen from the aurora, where STEVE and the red arcs are found. The Sun was 45
  degrees below the horizon and the Moon had set. At a height of 130 to 270 km the band would have been 75 to 155 km north of Hobart, and its width of 8.5 degrees would be 20 to 45 km.
- **Could be wrong.** Abbott calls the band white and silvery and names no purple. A quiet auroral arc that had moved north, or a proton arc, could look alike. No second observer is known.
- **Register and code.** Event of 8 June 1864; `research/band_1864_hobart.py`; Abbott, Proceedings of the British Meteorological Society 2 (1864), pp. 274-275.

### 326. The Suez Canal meteor of 1876 fell on 14 June, not on the 15th
*Strong. Added 2 January 2027. Not found in SciX (2 January 2027).*

- **Claim.** Ferdinand de Lesseps gave the French academy 15 June 1876 as the date of the great meteor over the Suez Canal, and the English Mechanic repeated it. It fell on the evening of 14 June.
- **Evidence.** The telegrams from the stations are printed with the note and are dated 15 June. Five of the seven say "hier" or "hier soir" (yesterday evening); the other two give only the hour.
- **Could be wrong.** Only if all five stations wrote on the 16th and the date of the telegrams was printed wrongly.
- **Register and code.** Event of 14 June 1876; Lesseps, Comptes rendus 83 (1876), p. 28. The thunder came two minutes after the light at kilometer 133 and almost at once at Deversoir, so the meteor ended nearer to Deversoir: two minutes
  of sound are about 40 km.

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
- **458, 464.** Imoto and Hasegawa (1958) date three meteor showers of the Weishu (ch. 105) too early. The countless meteors of the 3rd
  month (their no. 15) and the many meteors of day jimao of the 6th month (no. 46) belong to the 6th year of Heping, so to April-May and
  26 July 465, not 464, as Ahn (2005) also dates them. The tens of thousands of meteors "in the 3rd month of that year" (no. 13) follow a
  campaign in the 6th month of Heping 1, so by our reading they belong to about April 460, not 458, the date that Ahn gives too.
- **1261, 1518, 1568.** Yau (1988, App. V) converts three days wrongly. No. 287, the red vapor of day xinwei of the 1st month of Zhongtong 2
  (Yuanshi 4), belongs to 9 February 1261, not 1262. No. 398, day guiyou of the 4th month (Jungjong sillok, year 13), is
  13 May 1518, not 18 May. No. 664, day jiachen of the 8th month (Mingshi 27), is 18 September 1568, not 25 August.
- `research/closed_leads.md` ("Catalog errors corrected while extracting") lists misprints in Hasegawa and Yau.

### 9. The Dresden fire signs of 2 September 1583 were seen on 12 September
*Likely. Added 2026-12-21. Not searched.*
- **Evidence.** Protestant Dresden kept the old calendar. Its date is then the night on which Fritz has a burning sky over Zurich.
- **Could be wrong.** We have not seen the broadsheet, only Hellmann's (1921) entry for it.
- **Register.** 1583 Sep 12.

### 10. The fiery beam of 8 January 1466 belongs to 1467
*Strong. Added before 2026-12-21, settled 2026-12-31. Not searched.*
- **Evidence.** Angelo de Tummulillis says that the Moon was two days old. It was 21 days old on 8 January 1466 and nearly 3 in 1467. The same chapter (168, p. 139) begins with an earthquake on Saturday 20 December and calls
  the beam's month "the January that followed". 20 December was a Saturday in 1466 and a Friday in 1465.
- **Register.** 1467 Jan 8 (it was under 1466, as in Dall'Olmo 1979).

### 59. The "comet" of 1 May 1184 was the solar eclipse of 1 May 1185, and it had been foretold
*Strong. Checked 2026-12-21. Not found in SciX.*
- **Text.** The annals of Anchin (continuation of Sigebert, SS 6, p. 422) have a sign in the Sun on 1 May about the sixth hour: the lower part dark, a beam across the middle, the rest
  pale. "A certain master Odo" had foretold it in a letter to the archbishop of Reims.
- **Claim.** Pingré wondered about a comet before the Sun, and Hasegawa lists comet no. 655 of 1184. It is the eclipse of 1 May 1185.
- **Evidence.** That eclipse hid 78% of the Sun's width near Anchin, from 1:20 to 3:35 pm. There was none on 1 May 1184. The annalist runs one year into the next.
- **Why it matters.** Someone near Reims could announce an eclipse in the 1180s. But the text also speaks of a coming wind, so the letter may be a copy of the "Toledo letter" of those years,
  which foretold storms for 1186.
- **Register.** 1185 May 1 (moved from 1184).

### 61. The European comet of March 1214 belongs to 1215
*Likely. Checked 2026-12-21. Not found in SciX. Pingré knew that the eclipse belongs to 1215 but kept 1214*
- **Evidence.** The Cologne annals have the comet on 6 March and a lunar eclipse on 17 March under 1214. The Moon was eclipsed on 17 March 1215 (total, before dawn), not in 1214. Their next
  year opens with 1 May, as if the year began at Easter; then both notices fall in 1215 by our count.
- **Register.** 1215 Mar 6 (moved from 1214).

### 62. Smaller corrections
*Strong unless marked. Checked 2026-12-21.*
- **Soissons, 29 March 1000.** The dragon in a cloud stood in the register twice, under 996 after Martínez Usó & Marco Castillo and under 1000 as an aurora with fiery lances. The chronicle has the
  year 1000, when 29 March was Good Friday, and no lances: those are from Sens.
- **Thang Long, 1284.** The Moon and Venus were 2° apart by day on 14 October, not 13 October.
- **Vietnam, 11 October 1772.** The "eclipse of the Sun" at full Moon was an eclipse of the Moon (日 for 月).

### 67. The comet of "869" at Xanten is that of January-February 868
*Strong. Checked 2026-12-21. Not found in SciX*
- **Text.** Annals of Xanten, year 869: "on 15 February, that is, on the holy night of Septuagesima", a comet in the north and west; then storm, flood, and a famine worst in Burgundy and Gaul.
- **Evidence.** Septuagesima fell on 15 February in 868; in 869 it was 30 January. China saw a comet from 29 January 868, and the annals of Sens have it from about that day for 25 days, moving to
  the Triangle, with a famine worst in Aquitaine and Burgundy in the same year.
- **Could be wrong.** Editors of the annals may have noted the year; we have read only the text.
- **Register.** 868 Jan 29 (the row of 869 is merged into it).

### 68. The European comet of October 942 is probably that of 941
*Likely. Checked 2026-12-21. Not found in SciX*
- **Claim.** The register had three October comets, 937, 941 and 942. They are one.
- **Evidence.** Widukind (II.32) has comets from 18 October to 1 November, then a cattle plague, in the year when a plot against Otto I failed at Easter: 941. The annals with 942 have "a star like a comet for 14
  nights" and the same plague. The annals of Corvey, Widukind's own house, and of Prague have a comet in 941. China watched one for 70 days from August or September 941, and Cordoba saw one in the
  west from about 16 to 23 October 941. No court in Asia has a comet in October 942. The date 937 came from a modern list.
- **Could be wrong.** One annalist with 942, the continuator of Regino, lived at the time and puts the plot in 941.
- **Register.** 941 Aug-Sep; 942 Oct 18.

### 69. Two more comets one year late
*Likely for 1265, suggestive for 1269. Checked 2026-12-21. Not found in SciX. Struyck, in Pingré, tied the comet of 1269 to 1264*
- **Arabic, July 1265.** A star with a tail in the east from the 8th of Shawwal AH 663. Two other writers have the great comet of 1264 in the east from the end of Ramadan to the start of Dhu al-Qa'da
  AH 662, the same weeks of the Muslim year. Nobody else has a comet in the summer of 1265.
- **Morocco, 1263.** Hasegawa already moved the Rawd al-qirtas's comet of Tuesday 12 Sha'ban AH 661 to 1264. The weekday supports him: the day was a Thursday in 1263, but a Tuesday, to within a day, in Sha'ban and Ramadan of
  AH 662 (10 June, 8 July 1264). A random date would pass this 3 times in 7.
- **Scotland, August-September 1269.** Boece dates it to the 20th year of Alexander III, which ran from July 1268 to July 1269. That makes it 1268, when Japan logged a comet on 27 August.
- **Register.** 1265 Jul 25; 1269 Aug.

### 279. Fifteen western comets that follow an Asian one by a year: seven are the same comet, entered late
*Strong for 1403 (Zwettl), 1472-73 and 1298; likely for 1382, 1352 and 1458. Added 2026-12-31. Not searched in SciX. For 1403 (Zwettl) it is known: Meyer & Kronk 2025. Pingré already said it of 1352 and
thought it possible for 1473.*
- **Claim.** Test 70 found too many western comets one year after a comet in East Asia. We read the sources of the 15 pairs that had not been settled. Seven are the Asian comet entered a year late, two are
  second entries of a comet that we already had, five are rightly dated, and one is open.
- **1403, Austria, is the great comet of 1402.** The calendar of Zwettl (MGH SS 9, p. 696) has a comet seen near the Sun at midday, in the same year as the capture of King Wenceslas, his move to Vienna and a full year in
  prison there until Martinmas. The annals of Melk (p. 514) put the capture in 1402 and the escape on 11 November 1403, so the year of the comet is 1402. Melk's own comet, from the beginning of March 1403, has no such
  anchor and is only probably the same. The star at Bologna in January and February 1403 is Venus (no. 71).
- **January 1473, Scotland, is the great comet of 1472.** The appendix to Boece has it from 17 January to 18 February between the pole and the Pleiades. Balfour (1824, p. 196) has the same place from 27 January to
  8 February 1471, a year that ran to 24 March 1472 in Scotland. On Celoria's orbit the comet dropped from declination +75 on 22 January 1472 to +20, west of the Pleiades, on 27 January. The "second comets" of January
  and March 1472 are the same one after it passed from the morning to the evening sky.
- **October 1298, Egypt, is the comet of January 1299.** Ibn Taghribirdi names three months for one star: Muharram, the second Kanun and Tuba. The last two agree on late January. The middle ten days of the
  fourth Muslim month of that year were 16-25 January 1299, so only the name of the Muslim month is wrong. Al-Trabulsy (1993) made two comets of it.
- **November 1382, Saxony, is the comet of 1381.** The Saxon chronicle has 14 days about St. Martin's day; Korea has 15 days from 7 November 1381. Rockenbach has the deaths of two archbishops of Magdeburg follow the comet:
  Ludwig of Meissen died on 17 February 1382 and Friedrich of Hoym on 9 November 1382, both before St. Martin's day of 1382. Walsingham's comet, in the west in December 1382, does not fit that of 1381 and keeps its year.
- **October 1352, Bologna, is probably the comet of December 1351.** Ghirardacci has a star in the north, hot winds and a burning beam; the compilers in Hevelius (p. 831) have the same three in the same order under 1351.
- **July 1458 is probably the comet of June 1457.** Only compilers of 1602 and later have it, in the sign of Taurus. On Celoria's orbit the comet of 1457 was in that sign from 4 to 14 July 1457.
- **Settled before.** 1269 (no. 69) and January 500 (the Chronicle of Edessa has 499; Sicoli et al. 2023) make up the seven.
- **The year stands.** 1042: Skylitzes puts it after the first acts of Constantine IX, crowned in June 1042, and gives indiction and year of the world to match. 375, 1274 and 1570 are tied to the death of Valentinian, the death of Thomas
  Aquinas and the earthquake of Ferrara, though the first two are omens and may be literary. 1385 is Pons-Brooks (Meyer et al. 2020).
- **Open.** January 1371: Bonincontri has the deaths of Philip of Taranto (1374 for Pingré) and Boccaccio (1375) under the same year, so his date is worth little.
- **What it changes.** Nine of the 15 pairs were not separate comets, about the excess that test 70 found. But with a window of 45 days as many pairs (16) lie a year the other way as this way (17), against 9 by chance, and
  no. 280 looks at those 16.
- **Could be wrong.** The Saxon chronicle was read only in Hevelius. No comet orbit of the 14th century is known well enough to test 1352, 1371 or 1382.
- **Register and code.** 1299 Jan 6 (the row of 1298 is merged into it); 1402 Feb 8; 1403 Jan 10; 1471 Dec 25 (the rows of March 1472 and January 1473 are merged into it); 1381 Nov 7; 1382 Dec; 1352 Oct 15; 1458 Jul; 1371 Jan 15;
  1042 Oct 6. `research/comets_year_late.py`.

### 280. Sixteen western comets that come a year before an Asian one: two are the same comet, entered early
*Strong for 1096; 890 is Schove's (1984). The rest is a survey. Added 2026-12-31. Not searched in SciX.*
- **Claim.** With a window of 45 days, 16 western comets fall a year before a comet in East Asia, against about 9 by chance (no. 279). Two are the Asian comet entered a year early, three may be, four belong to
  another comet, five are rightly dated and two are open. The slip is no commoner this way than chance allows.
- **October 1096, Germany, is the comet of October 1097.** Ekkehard of Aura saw a comet like a sword in the south "about 7 October" (MGH SS 6, p. 214), in a list of signs before the crusade that gives no year. The Annalista
  Saxo copied the list under 1096, and Pingré and Hasegawa follow. Ekkehard's annals have "a comet appeared" under 1097 (p. 209) and none under 1096. The comet of 1097 was seen in the west from about 30 September to 14 October.
- **May 890, England, is the comet of May 891.** It is only a line in Chambers's list; Schove already took it for the comet of the Anglo-Saxon Chronicle.
- **It may be the same (3).** 519: the Byzantine comet stood in the east, as China's of October 520 did, and Sicoli et al. (2023) treat them as one; John of Nikiu puts it in 518, Zonaras in 520. 1460: Boece ties it to the
  death of James II (3 August 1460), but the compilers in Hevelius put it before the death of Charles VII (22 July 1461), and China saw one from 5 August 1461. January 1528: Littara's comet at Noto was whitish and low in the west
  in the evening, like the long light of January 1529 (no. 227). His dates are loose here: "Saturday 5 June", which he puts in 1527, fits 1518, 1529 or 1535.
- **Another comet (4).** 942 is that of 941. January 500 is that of winter 498-99, October 1298 that of January 1299 and the comet of 1403 that of 1402 (no. 279).
- **The year stands (5).** 389: Marcellinus has both this comet and that of 390. 1347: Giovanni Villani died in 1348, before the comet of that September. 1467: the comet of 1468 was never near Pisces
  (`research/comets_year_early.py`). 1503: the chronicle of Waldsassen has it a year before the war of 1504. 1508: a prodigy of one hour, not a comet.
- **Open (2).** 1302: tied only to the fall of Matteo Visconti, in a chronicle of about 1402. 1314: Villani (9.65) has it before the death of Philip IV in November 1314, but its month and its place, the end of Virgo, are also
  those of the comet that China found on 29 October 1315, and he has no comet under 1315.
- **Could be wrong.** The chronicle of Waldsassen was read in machine text, since the scan of the page is broken, and Schove's book has been seen only in snippets.
- **Register and code.** 1097 Oct 2 (the row of 1096 is merged into it); 891 May 12 (the row of 890 is merged into it); 519; 520; 1096 (Egypt); 1314; 1460; 1467; 1503; 1528; 1529 Jan 24. `research/comets_year_early.py`.

### 282. Dates that do not fit the weekday in their text: four of 22 were a day early
*Strong for 942, 1009 and 1216, likely for 1223. Added 2026-12-31. Not searched in SciX.*
- **Claim.** Of the events with an exact day whose description names one weekday, 22 did not fit it. Nine are nights counted with the day after them, as in Arabic, Syriac and Old English (502, 916, 1002, 1032, 1066, 1131, 1179,
  1430, 1522). In seven the weekday belongs to another date in the text, which it fits (947, 1033, 1299, 1580, 1582, 1596, 1652). Four were a day early, and two contradict themselves.
- **942, Cordoba: 28 April, not 27.** Ibn Hayyan has the glow in the dark before dawn of Thursday, seven nights into Sha'ban. Thursday was the 28th, as Bekli & Chadou (2020) have it.
- **1009, Baghdad: 2 March, not 1.** Ibn al-Jawzi has the fireball at sunset on Wednesday, the first of Rajab. His next note, Tuesday 13 Sha'ban, fits a Rajab that began on that Wednesday, and the new Moon was on 27 February.
- **1216, England: 31 January, not 30.** Ralph of Coggeshall has it a little before dawn, in the night before Sunday 31 January. Dall'Olmo (1978) lists the 30th, probably for the evening before.
- **1223, Damascus: 27 October, not 26.** The light was seen on the eve of the feast. Ibn Kathir says that the feast was a Saturday, so it was 28 October. Basurah (2006) has a Friday night but gives the 26th, a Thursday; Bekli & Chadou have the 27th.
- **Open (2).** 1008: the annals of Quedlinburg have Monday of Easter week and 8 April; Easter Monday was 29 March. Venus was 46 and 44 degrees from the Sun on the two days, at magnitude -4.5 and -4.6, so it was probably Venus on either.
  1421: the Nikon chronicle has All Saints' Sunday and 19 May, but the feast was on the 18th; the storm came around midnight.
- **Could be wrong.** For 1223 the crescent might have been seen a day earlier in places, and the Saturday rests on Ibn Kathir, a century later.
- **Register and code.** 942 Apr 28; 1008 Apr 8; 1009 Mar 2; 1131 Jan 11; 1216 Jan 31; 1223 Oct 27; 1421 May 19. `research/weekdays.py`.

### 73. The "comet of 1298" is that of January-March 1299
*Strong for England, likely for Trier. Checked 2026-12-21. Not found in SciX.*
- **England.** The Flores historiarum (Merton copy) has the comet under 1298, for three days after sunset, with rays toward the east. It stands between an earthquake on the eve of Epiphany and the
  second Sunday of Lent, so in January-March 1299; the English year ran to 24 March. Worcester has the same comet on 1 February with rays pointing east.
- **Trier.** A comet for twelve nights at the third hour of the night, "in the year before" Archbishop Boemund died, on 9 December 1299. The chronicle says elsewhere that it writes dates in the Trier manner, in which
  the year also began on 25 March.
- **Could be wrong.** Both say north, though the comet began far south; it was moving north. "The year before" at Trier could mean any month of 1298.
- **Register.** 1299 Jan 6 (the row of 1298 is merged into it).

### 74. A comet in Virgo in January 1313, seen from Henry VII's camp in Tuscany
*Strong for the date. Checked 2026-12-21. Not found in SciX; Pingré knew only later compilers, under 1312.*
- **Text.** Gesta Trevirorum: "in this year on Epiphany and many days after" a comet "as if set in Virgo", and an eclipse of the Moon. The archbishop of Trier was with the emperor near Florence.
- **Evidence.** The passage follows a letter of 8 December 1312 and comes before 15 January "in the same year", "in the Trier manner". The Moon was totally eclipsed on the evening of 14 December 1312,
  34° high in Tuscany; the eclipse of the winter before was partial and below the horizon there. No planet was in Virgo in January 1313.
- **Why it matters.** It gives a day and a place for a comet that had neither, three months before China, Korea and Japan saw one in Gemini on 13 April 1313. We have not tested whether one orbit fits both.
- **Register.** 1313 Jan 6 (moved from 1312).

### 75. The omens at Branas's revolt were probably the solar eclipse of 4 September 1187
*Likely. Checked 2026-12-21. Not found in SciX, OpenAlex or by one web search; the notes of the modern editions (van Dieten, Magoulias) are not checked.*
- **Text.** Niketas Choniates (Bonn edition): "at that time" stars appeared by day, the air looked disturbed, and things happened around the Sun "which they call halos", so that its disk gave
  not a clear and untroubled light but a paler one.
- **Evidence.** The eclipse hid 96% of the Sun's width at Constantinople in the early afternoon, with the Sun 48° high and Venus 27° up in the west. It is the only eclipse of 1186-1188 that hid more
  than half the Sun there.
- **Could be wrong.** Conrad of Montferrat, who helped to beat Branas, reached Tyre in mid-July, so the eclipse came after the revolt. Niketas would have moved it back as an omen. He does not
  call it an eclipse. Venus by day in spring and a real halo remain possible.
- **Register.** 1187 spring.

### 76. Baghdad fireballs of 999, 1002, 1010 and 1032, dated by weekday and lunar date together
*Strong to a day. Checked 2026-12-21. Differs from Al-Trabulsy (1993) and, where he dates the day, Cook (1999).*
- **Dates.** 12 March 999 (they give 2 and 11 March), night of 13 September 1002 (12), 5 October 1010 (6 and 4), night of 10 September 1032 (12 and 9).
- **Method.** The chroniclers give a weekday and a day of the lunar month. We take the day within two days of the tabular calendar that has the right weekday, and start the day at sunset. No published date of these four
  has the weekday of the text. For 916 (28 March), 1051 (19 June) and 1060 (5 July) the same method agrees with Al-Trabulsy against Cook.
- **Could be wrong.** We read the weekdays in Al-Trabulsy's translations, not in the Arabic.
- **Register.** All seven rows.

### 77. Romuald of Salerno's comet of 990 is Halley's comet of 989
*Likely. Checked 2026-12-21. Pingré already set a Chinese comet of autumn 989 beside it, before anyone knew that one was Halley's.*
- **Evidence.** A star in the north, then after a few days in the west with its tail to the east. In August 989 Halley's comet was in the north-east at dawn and then in the north-west at dusk (Songshi). China's
  guest star of February 990 does not move this way.
- **Could be wrong.** We have the text only through Pingré. Romuald's year may be right and the comet otherwise unknown.
- **Register.** 989 Aug 13 (the row of 990 is merged into it).

### 78. The comet of 9 December 1524, which Pingré could not trace, was a light of one hour in a storm
*Strong for the date, open for what it was. Checked 2026-12-21. Not found in SciX, OpenAlex or a web search. From Marin Sanudo's Diarii, vol. 37*
- **Evidence.** Later lists have a comet on the night of 9-10 December 1524. Pingré looked for their source, Luther, in several editions and did not find it. A letter from Zara of 12 December 1524 tells of a violent
  storm at the seventh hour of the night on "Friday just past". The 9th was a Friday. That night a large bright comet, almost like a cart, went from east to west in an hour.
- **Could be wrong.** The German report may be of something else seen that night. The Moon was a day from full and high up; seen through racing clouds it may be all there was.
- **Register.** 1524 Dec 9.

### 79. The two long stars of 1529 in China were also seen from Italy and the Levant
*Likely for August, suggestive for January. Checked 2026-12-21, corrected 2026-12-24. Not found in SciX, OpenAlex or a web search. Pingré has the summer comet from later writers. From Sanudo's Diarii, vols. 49 and 52*
- **August.** The Mingshi has a long star in the 7th month (from 4 August) and Korea a white broom star from 1 September. A letter written in Alexandria in September has a comet like a sword, seen every night for forty days.
  Pingré's bearded comet of July and August was seen in Italy, Germany and France.
- **January.** Chinese texts have a long star on 24 and 26 January; the Mingshi's date of 9 February is a slip (no. 227). A letter from Brescia of 19 February says a comet had been seen on two nights.
- **Could be wrong.** None of the letters gives a direction. The Alexandria letter was copied without its day, and part of it is hearsay from Jerusalem. "Long star" can also mean an aurora.
- **Register.** 1529 Jan 24; 1529 Aug.

### 80. Sanudo's two comets of 2 December 1510 look like an aurora
*Suggestive. Checked 2026-12-21. Not found in SciX, OpenAlex or a web search. From the Diarii, vol. 11*
- **Evidence.** Sanudo saw two "comets" side by side, very long, starting from the north, at the second hour of the night; many saw them before dawn. He never mentions them again. The Moon had set.
- **Why it matters.** This is the middle of the Spörer minimum, when few aurorae are recorded.
- **Could be wrong.** He gives no color or movement. A friar near Vicenza had seen a comet at midnight a few days before, so a real comet is possible.
- **Register.** 1510 Dec 2.

### 81. The Arabian comet of 1479 has a contemporary source, with a drawing
*Likely. Checked 2026-12-21. The edition of 1887 does not mention Lycosthenes. Not found in SciX, OpenAlex or a web search*
- **Evidence.** Pingré knew this comet only from Lycosthenes (1557) and later writers: seen in Arabia, like a very sharp beam sprinkled with small points, with a sickle. Johannes Knebel's Basel diary has the
  same picture for the spring of 1479: a body narrowing to a point, half of it filled with small circles, and across it a scythe and two sickles. He adds the date, about carnival (before 24 February).
- **What it means.** The report was going round Basel, where Lycosthenes later worked, within months. The sickles point to a prodigy sheet rather than an observation.
- **Register.** 1479, 1478.

### 82. The "great new star" of autumn 1505 was Venus
*Strong. Checked 2026-12-21. Not found in SciX or a web search; read in Pingré's translation, not the original*
- **Evidence.** Pingré (p. 480) asks whether this star, from a continuation of Rolewinck's chronicle, was the comet of 1505. It came about 29 September, some four hours before day, lasted into the
  morning, lit the road for travelers and moved from south toward west. A lesser star went ahead of it, and two smaller ones ahead of that.
- **Test.** On 29 September 1505 Venus was at magnitude -4.7 and 45 degrees from the Sun. It rose at Cologne four hours before the Sun and stood in the south two hours after sunrise. Regulus was 7
  degrees ahead of it, Saturn 17 and Mars 30. Venus comes back to the same place every eight years, but of the seven such autumns from 1481 to 1529 only 1505 has two planets close ahead of it.
- **What it means.** The star says nothing about the comet of 1505, which Trithemius saw in the west.
- **Register.** 1505 Sep 29 (new row).

### 83. Toulouse saw Venus beside the Sun, and a fire-red crescent, in the total eclipse of 1239
*The date and Venus: strong. The red crescent as the chromosphere: weak. Checked 2026-12-21. Not found in SciX, OpenAlex or a web search; Martínez Usó et al. (2016) read; Celoria (1875) and Newton (1972) not read*
- **The slip.** The Latin chronicle of Toulouse (Catel; Recueil, vol. 19) has an eclipse "from the sixth to the ninth hour" on Friday, 3 June 1229. That day was a Sunday without an eclipse. In 1225-1244 the 3rd of June is a Friday
  in 1233, 1239 and 1244, and 3 June 1239 brought the total eclipse of southern Europe, total at Toulouse at noon. An X was lost. A short Occitan chronicle there has the same eclipse on a Friday, the 3rd, but in July. The editors
  of the Recueil looked for it in 1228 and 1229.
- **The star.** The chronicle says that a very bright star stood right beside the Sun, and that Moon and star then drew away from it together. By our own calculation Venus was 1.0 degree from the Sun, at magnitude -3.9, and
  the next planet 20 degrees off.
- **What it means.** Martínez Usó et al. (2016) know only one report that names a body beside this eclipse, from Arezzo, which calls it Mercury; Stephenson took it for Venus, and they doubt that Venus could be seen so close to
  the Sun. Toulouse is a second witness, and it favors Stephenson.
- **The crescent.** The disk was pale like dead flesh, and in it was the sign of a crescent moon, red as fire. At Cesena the same eclipse showed a fiery hole at the edge of the Sun, which is read as a prominence. Toulouse lay
  well off the center line, where a red arc of the chromosphere stays in view for longer. But the crescent could also be the last or first sliver of the Sun, reddened by haze. A Limoges chronicle (Recueil, vol. 21) likens the Sun
  that day to the Moon on its first or second day, and there, by our calculation, the eclipse reached only magnitude 0.93, so its crescent was the uncovered Sun.
- **Another slip.** A note in the annals of Tortosa (España sagrada, vol. 42) has the same eclipse under 1230: Friday, 3 June, after noon, with stars. The Sunday letter it gives, B, is that of 1239; the letter of 1230 was F. We
  get magnitude 0.99 at Tortosa, so the note, which has stars and the darkest of darkness, probably describes a very deep partial eclipse. The 2016 list does not have it.
- **What they say about the Earth's rotation.** Toulouse lay near the northern edge and Tortosa near the southern. By our calculation Toulouse was total only if delta T was below about 885 s, and Tortosa only if it was above about
  1,020 s, so both cannot have been total. The usual value for 1239 is 630 to 730 s. Toulouse, whose text has the whole disk covered, gives nearly the same upper limit as the 900 s that Martínez Usó et al. find from other towns.
- **The moons of Coimbra.** The chronicle of Santa Cruz has "moons" four or five days old on the choir and wherever sunbeams came through a hole. A Portuguese web page on eclipses already reads them as pinhole images of the crescent
  Sun; that is not our finding. Ours is the check: the Sun had that shape 13 to 20 minutes after totality ended, so the chronicler described the images correctly.
- **Register.** 1239 Jun 3 (two rows).

### 84. Two forgotten blue Suns, April 1095 at Angers and May 1270 at Limoges
*Readings and dates: strong. The cause: open. Checked 2026-12-21. Not found in SciX, OpenAlex or web searches; Bauch's 2017 and German 2023 articles not read*
- **1095.** The annals of Saint-Aubin at Angers (Recueil, vol. 12) say that eight days after the star shower of Wednesday 4 April the Sun was blue (*caeruleus*) all day, and that the Moon shone the same the next night. The weekday fits.
  On 11 and 12 April the Moon was 60 to 72 degrees from the Sun and 50 to 60 degrees high at nightfall, so it could well be seen.
- **1270.** The Limoges chronicle (Recueil, vol. 21) has a Sun blue all Saturday, 17 May, red and dull enough to look at on Sunday morning, blue again by day, blood red in the evening, and weak for four days or more. The lunar eclipse of
  7 April that opens the passage is real, which confirms the year.
- **Is it blue?** *Caeruleus* can also mean dark. But the same Limoges chronicle uses it for the color of the sky in the eclipse of 1239, sets it against red here, and at Angers Sun and Moon share it.
- **Why it matters.** Bauch (2023) knows blue Suns before 1500 only from 1465 and from vague mentions in the decades around it. Cassiodorus calls the dimmed Sun of 536 bluish. These two fall in between, and they have exact days.
- **A doubtful third.** A note added to the chronicle of Rainald of Angers has a bloody and *caerulea* Moon in the first watch at the end of February 1066. No eclipse fits. The year comes from the weekday of the two false suns
  before it, Wednesday 1 February; the note gives the Moon's age as 6 where 4 is right.
  Ademar of Chabannes writes of the Moon around 1023 as now bloody, now *caerulea*, now failing, among eclipses, so the word alone proves little for the Moon.
- **Cause.** Fine dust of one size, from smoke or an eruption, turns the Sun blue. In September 1950 smoke from Canada did so over Europe for a day or two, which is much like Angers. Polar ice has no fitting eruption for either (no. 246), and no second
  witness turned up in about 850 chronicle texts, so smoke is the likelier cause.
- **Register.** 1095 Apr 11-12, 1270 May 17-20; 1465 Sep 13-15 was missing and is added from Bauch.

### 85. The solar eclipse of 5 August 1282 at Padua was a forecast
*Likely. Checked 2026-12-21. Not found in a web search; Newton (1972) not read*
- The *Liber regiminum Padue* has a solar eclipse on Wednesday 5 August 1282, before terce. The weekday is right, and an eclipse did take place, greatest at 3.4 h UT. By our calculation it was total over
  the western Pacific, and its western edge at sunrise ran near the 37th meridian east at Padua's latitude, some 25 degrees of longitude away. Changing delta T from 500 to 1,000 s moves that edge by only two degrees.
- So the writer copied a computed eclipse as if it had been seen. No. 59 is a case of the reverse: a foretold eclipse that was seen, and that a copyist turned into a comet. It is a warning for studies that take a medieval eclipse with a
  correct day and hour as an observation.
- **Register.** 1282 Aug 5.

### 86. The burning beam over Cambrai fell on 6 April 1038, not 1039
*Strong for the year, likely for the eclipse, suggestive for the comet. Checked 2026-12-21 in the texts only*
- **Claim.** The deeds of the bishops of Cambrai (SS 7, p. 487) list the signs before the death of Emperor Conrad on 4 June 1039. The beam that fell at sunset on 6 April came "in the year before". Sigebert of Gembloux, who
  copied the passage, put all of it under 1039, and Dall'Olmo and our register followed.
- **The eclipse beside it.** The text adds a solar eclipse on *pridie Idus Maii*, 14 May, of 1039. There was none, and the MGH editor thought of 22 August 1039. A slip from *XIV Kal. Maii*, 18 April, is easier: an eclipse on that day in 1037 hid
  78% of the Sun's width at Cambrai, and another chronicle in the Recueil (vol. 11) has it under exactly that day, a year early (1036).
- **The comet of 1038.** Pingré has a bare comet of 1038 from Alsted, Lubienietzki, Hevelius and Zahn, with no detail. It may be this beam.
- **Register.** 1038 Apr 6 (moved from 1039).

### 87. One aurora under four years: 1 February 919
*Strong. Checked 2026-12-21. One web search found nothing*
- **Claim.** Lists of aurorae have a night of many-colored battle lines on 1 February in France under 917 (Orderic Vitalis, in Martínez Usó & Marco Castillo 2017), 918 (Link), 919 (annals of Sainte-Colombe at Sens) and 923 (Newton). It is one night, and 919 is right.
- **Evidence.** The words are nearly the same in all the texts we could read (the annals of Sens, SS 1, p. 104, and the Historia Francorum Senonensis, SS 9, p. 365). The history gives no year, but says the quarrel of king and magnates came then and
  that Duke Richard died in the third year after it. He died on 1 September 921. The annals have 919 outright. Link reaches 918 by the same count, back from a death in 921.
- **Why it matters.** Counts of aurorae by year took this one as two to four.
- **Register.** 919 Feb 1 (merged from 918 and 923).

### 88. Hugh of Fleury's comet of "918" is the comet of May 905
*Strong for the copy. Checked 2026-12-21. One web search found nothing; Newton (1972) known only through the lists*
- **Claim.** Newton lists a comet of March 918 from Hugh of Fleury and doubts Hugh's dates. The passage comes from the history of Sens, where a star with great rays appears on the north-western side in the middle of March, for 14 days, with famine the next year.
  The annals of Sainte-Colombe have the same star, the same side and the same famine, but in the middle of May, for about 25 days.
- **The year.** The MGH editor put "909(?)" in the annals. Two texts in the Recueil (vol. 8), a short chronicle of Fleury (p. 253) and a fragment of a history of the Franks (p. 298), have the same sentence under 905, and China, Japan and Iraq saw a great comet from 18 May 905.
- **What the text adds.** The star was first seen on a Thursday. In 905 that is 16 May, two days before the first dated sighting in China. The ray between Leo and Gemini, across the zodiac and to the south-east, fits the Chinese path from Gemini past the bowl of the
  Dipper, and about 25 days fits its end by 18 June.
- **Register.** 905 May 18 (Hugh's comet of 918 merged into it).

### 89. Italy saw Halley's comet before dawn on 13-15 April 1066
*Likely. Checked 2026-12-21. Not found in SciX or one web search, nor in Lewis & Portegies Zwart (2025); the wider literature on 1066 not searched*
- **Claim.** The annals of Niederaltaich (SS 20, year 1066) tell of two things: a star of wondrous size with one ray like a spear, seen through all Italy on the three days before Easter, and a comet after Easter, "in the days of the rogations", seen
  through the whole kingdom for 14 days. Both are Halley's comet, on the two sides of the Sun.
- **Evidence.** Easter was 16 April. By our calculation the comet then stood 45 degrees west of the Sun, its greatest distance that spring, and 18 degrees high at dawn in Italy. It passed the Sun on 22-23 April and stood high in the evening from the 24th, as the
  Chinese, Arabic and English texts have it. The greater litany is 25 April; the Anglo-Saxon Chronicle dates the comet by its eve.
- **Why it matters.** The dated sightings from western Europe that we know all begin on 24 April. This one is ten days earlier.
- **Could be wrong.** The text has the ray point east, where a comet west of the Sun should point it west. The three lesser rogation days fell on 22-24 May, which is late for a first sight. The elements are recalled values (perihelion 20.9 March), good to a degree or two.
- **Register.** 1066 Apr 2.

### 90. The "aurora" of 13 January 888 is a sign of heaven at an emperor's death
*Strong for the source. Checked 2026-12-21 in the text only*
- **Claim.** Link lists an aurora on 13 January 888, from this same passage. That is the day Emperor Charles the Fat died. The Bavarian continuation of the Annals of Fulda (SS 1, p. 405) says that many saw "the sky open" from then until his burial at Reichenau, to show that God
  took him in. It gives no color or light and no single night. An aurora may lie behind it, but it should not be counted as a dated one.
- **Register.** 888 Jan 13 (now uncertain).

### 91. The aurora of "953" over Brescia was seen on 31 October 970
*Strong that it is one text, likely for the year. Checked 2026-12-21 in the texts; Link's entry read 2026-12-25: it quotes Malvezzi, and dates the words to February 962 by the coronation of Otto I*
- **Claim.** Jacopo Malvezzi's fifteenth-century chronicle of Brescia has a white pillar up to the pole star in a flaming, dawn-like sky, in a chapter that opens with Otto I and "about 953". Dall'Olmo and our register had it there. The words come from a note in a
  Monza manuscript of Paul the Deacon, which Muratori printed in the preface to his edition (RIS 1): 31 October, indiction 14, "in the reign of Otto, father of Otto the younger".
- **The year.** Otto I was emperor from 962 to 973. Indiction 14 then ran from September 970 to August 971, or through 971 where it began in January. North Italy commonly began it in September, so 970 is likelier. The Moon was nearly new in 970, and had set by cockcrow in 971.
- **Can the notes be trusted?** Two others stand beside it, and both hold. A comet in August, indiction 3, is the great comet of 975. "On 20 January, indiction 4, the Moon lost its light, about cockcrow": by our calculation it was totally eclipsed on the night of 19-20 January 976, but at
  21.2 h UT, so the hour is wrong or belongs to the earthquake named with it.
- **What the text adds.** An exact day for an aurora seen as far south as Lombardy, from a writer of the time.
- **Register.** 970 Oct 31 (merged from 953).

### 92. The light and thunder of the Novalesa chronicle belong to 4 January 878
*Likely. Checked 2026-12-21 in the text only*
- **Claim.** Dall'Olmo (1979) and the register put it in 877. The chronicle first tells of a comet in March of the second year after Charles the Bald came to Italy, of his death that year (6 October 877) and of Carloman's entry, and then of a sign "in the next" one, on 4 January.
  That is January 878.
- **Register.** 878 Jan 4 (moved from 877).

### 112. The yellow star of 396 is told in the words of Cao Cao's yellow star
*Strong for the copied words, likely for the doubt. Added 2026-12-23. Not found in SciX.*
- **Claim.** The "large yellow star" of the Weishu, listed as a possible recurrent nova (Stephenson 1976) and as a nova or supernova of
  magnitude -2 or brighter (Hertzog 1986), cannot carry that weight. Its brightness is a misreading, and the star may be a literary omen.
- **Evidence.** Weishu 105.3 has an astronomer say 當有真人起於燕代之間…其鋒不可當, and ends 黃星又見，天下莫敵. Sanguozhi 1 tells of
  the yellow star of Emperor Huan's reign with 當有真人起於梁沛之間，其鋒不可當 and 天下莫敵矣. There the last phrase is about Cao Cao, whom nobody
  could match after his victory of 200. Hertzog read it, in translation, as the star's brightness. This part of the Weishu is also not the
  original of 554 but a later replacement, as the editors of the standard edition show.
- **Planets.** None fits: in 396 Mars crossed from the Pleiades to the Hyades in 21 days of February and Venus in 10 days of June. Jupiter and Saturn were
  not there at any time from 390 to 397, and no planet was there in the winter of 396-397.
- **Could be wrong.** A real star may have been seen and then dressed in the old words. The text says only "before this", so its first showing may
  be earlier than 396.
- **Register and code.** 396 Dec-Jan; 150; `research/yellow_star_396.py`.

### 113. No known star or planet explains the one Kepler saw beside the Moon on 21 December 1602
*Open. Added 2026-12-23. Not found in SciX.*
- **Claim.** Kepler asked in his Optics (1604, ch. 6) whether a small star that he saw in a halo round the half Moon was something new, since he could
  find none at that place. His search holds up: there was nothing there that he could have known.
- **Evidence.** Seen from Prague at 17:30 the Moon stood at 0h10m, +5.6 (J2000). He says that one more Moon would fit between the halo and the
  Moon's edge, so the halo was about 0.8 degree from the Moon's center. No star to magnitude 6.5 was within 2.9 degrees; no planet, Uranus and
  Neptune included, within 41 degrees; and of nine large or close-coming asteroids, the best placed (Vesta, magnitude 6.5) was in Taurus.
- **Could be wrong.** Omega Piscium (magnitude 4.0) was 2.9 degrees from the Moon, on the side the Moon had come from. It fits if the halo was
  about four times as wide as he says. He knew the star from Ptolemy's catalog, but may have compared a wrong place for the Moon.
- **The dates in later lists.** Riccioli's list (1651) also has a new star in Antinous seen by Jost Bürgi in 1612. That year belongs to the
  Andromeda Nebula of Simon Marius beside it. In the same chapter Kepler says that Bürgi found the star while he engraved a globe for the
  Landgrave of Hesse, so before Wilhelm IV died in 1592, and only that Ptolemy had left it out. It is not a new star, and has no row.
- **Register and code.** 1602 Dec 21; `research/kepler_star_1602.py`.

### 114. The two stars that Montanari lost from Argo were too low to see on the date he gives
*Open. Added 2026-12-23. Not found in SciX.*
- **Claim.** Geminiano Montanari's two second-magnitude stars, gone from the stern of Argo by 10 April 1668, need no new or vanished star.
- **Evidence.** At Bologna Zeta Puppis (magnitude 2.2) never rose above 6.4 degrees in 1668, nor Pi Puppis (2.7) above 9.0. On 10 April both stood
  below 5 degrees when it was dark, and were setting. So low, the air takes two to three magnitudes from a star. In December 1664, when the
  comet drew people to that part of the sky, both reached their highest point in full darkness.
- **Could be wrong.** He says that he looked again after that date, and that stars of the fourth and fifth magnitude around the two had not
  changed; stars that faint would have been hidden first if they stood as low. He may instead have misread Bayer's map, which draws Argo badly.
- **Register and code.** 1668 Apr 10; `research/montanari_argo.py`.

### 115. The four Indian and Khmer records of the supernovae of 1054, 1572 and 1604 do not hold up
*Strong for three, likely for the inscription of 1054. Added 2026-12-23. Not found in SciX.*
- **Claim.** Shylaja (2019, Current Science 116, 1430) proposed them as the first records from India and Cambodia. Each fails against its own source.
- **1604, astrolabe.** The pointer Dhanuhsira on the Ahmedabad astrolabe of 25 December 1605 is said to be a name coined for the new star, found on no
  other. Sarma's catalog (C001) says that the instrument follows Mahendra Suri's manual of 1370, where Dhanuhsaragra, the tip of the arrow, is
  star 26 of 32, between Lambda Scorpii and Vega. It is on two more astrolabes in the catalog (C006 and C017). The star dial of C001 is, in
  Sarma's words, clearly a late replacement.
- **1604, Venur.** Shylaja dates the inscription to 17 March 1605. On that day the Moon was nearly new, not in the 10th day of the bright half as the text says.
  Saka 1525, Sobhakrit, Phalguna bright 10, Thursday is 11 March 1604 (1 March in the old calendar), as Kielhorn found: seven months before the star.
- **1572.** The verse on the lotus of the sky Ganges is Candraloka 5.24, by Jayadeva, whom Appayya's book expands. Appayya's gloss on the other verse begins
  "here the Moon itself", and his commentator calls it the speech of one sick with separation.
- **1054.** The verse at Phum Da (K. 139) has "sukra-tara-prabhavaya". Bergaigne, Coedes and Chollet all translate it as having the majesty or splendor of the planet
  Venus, not as making a star. The year does agree, so a hidden meaning cannot be ruled out.
- **Register and code.** Rows of 1054, 1572 and 1604; `research/venur_1604.py`.

### 116. The guest star of 881 is the guest star of 891
*Strong. Added 2026-12-23. Not found in SciX.*
- **Claim.** Hsi's list of ancient novae (1957, no. 51), which later lists built on, has a guest star beside Dongxian on 11 May 881. There was none.
- **Evidence.** Hsi's own wording is "29th day, 3rd month, 3rd year of K'uan-p'ing". That is Kanpyo 3, or 891, not 881 (Gangyo 5). The 29th of the 3rd month fell on
  11 May in 891 but on 1 May in 881. The Meigetsuki and Nihon kiryaku have the star in 891, with the same place, a sun east of Dongxian. Lists after
  Hsi's (Yau 1988, Stephenson & Green 2009) have only 891.
- **Register.** The row of 881 is removed and noted under 891. The rest of Hsi's list was checked by year against the register and nothing is missing.

### 105. The Bohemian aurora of 6 October 1138 is the one of 14 October, misdated
*Likely. Added 2026-12-22. Not searched.*
- **Evidence.** The Vyšehrad canon dates red signs in the north to "pridie Idus Octobris", 14 October, at first dusk, with the same again on the
  second night and at dawn after the third. Seydl's numbers 11 and 12, from Strnad (1790), have red shapes in the north on the evening of 6 October,
  the same the next night, and again at dawn. The story is the same. "Pridie Nonas" is 6 October, so a slip of Nones for Ides explains the eight days.
- **What it changes.** The lists count two Bohemian displays that October; there was one, of three nights.
- **Could be wrong.** We have not seen Strnad, who may have had another annal.
- **Register.** 1138 Oct 6; 1138 Oct 7.

## Kinds corrected

### 11. The guest star of January 1399 was probably Saturn
*Likely. Added before 2026-12-21. Not found in SciX.*
- **Evidence.** Saturn, at magnitude 0.6, stood 0.9° from the Moon before dawn on 5 January, the day the Korean record says
  that a guest star trespassed against the Moon. Stephenson & Green (2009) find a nova plausible.
- **Could be wrong.** Court astronomers should have known Saturn. But they missed it in two other cases (no. 233).
- **Register.** 1399 Jan 5.

### 12. The guest star of 5 April 1527 was probably Jupiter
*Likely. Added before 2026-12-21. Not found in SciX.*
- **Evidence.** The Moon passed a third of a degree from Jupiter at about 11 pm, as both set, on the evening when a guest star "entered the
  Moon"; at 8 pm they were 1.6° apart.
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

### 45. The "supernova of 437" may be Jupiter
*Suggestive. Checked 2026-12-21. Not found in SciX or on the web; Chinese studies only searched on the web.*
- **Text.** Weishu 105: 有星晡前晝見東北,在井左右,色黃,大如橘. "A star was seen by day in the north-east, before the bu hour [3 pm], beside the Well; yellow,
  as large as an orange." (Our translation.) The Songshu has the same sentence with "yellow-red" and no day. The day is 26 February 437.
  Chang Yu-che took it for a comet and Shklovsky for a supernova.
- **Claim.** It may be Jupiter, low in the afternoon sky.
- **Evidence.** Jupiter was at longitude 98°, about 10° east of the stars of the Well (Dongjing, in Gemini). It rose in the north-east near 1 pm and by 3 pm was
  some 27° high. It is there on 8% of days. Its color fits. At magnitude -2.4 and 119° from the Sun it was much as on four days when the
  histories say that Jupiter was seen by day (386, 466, 505 and 581: -2.1 to -2.7, 90° to 148°).
- **Could be wrong.** The astronomers knew Jupiter: the Songshu follows it to Praesepe three months before, and our positions agree with that. They
  should have named it. "As large as an orange" is strong for Jupiter, and anything in the Well would have risen at that hour.
- **Register and code.** 437 Feb 26; `research/day_stars.py`.

### 46. Cardano's star by day at Milan in 1535 was probably Venus
*Likely. Checked 2026-12-21. Not found in SciX or on the web.*
- **Claim.** The "somewhat dim" star that Cardano and the whole town saw in full daylight when Francesco II Sforza died was Venus. Pingré ruled
  that out in 1783 because Venus was "too far from the Earth", and Hasegawa lists a comet (no. 901).
- **Evidence.** Pingré was mistaken. On 1 November 1535 Venus was 0.55 astronomical units away, 46° east of the Sun and at magnitude -4.7, near its greatest
  brilliance. It stood in the south at about 3 pm. Pingré's date for the death, 24 October, gives the same answer.
- **Could be wrong.** Venus was only 17° high. We read Cardano only in Pingré's French.
- **Register and code.** 1535 Oct; `research/day_stars.py`.

### 47. Other unnamed stars seen by day that fit Venus
*Checked 2026-12-21. Not found in SciX. Martínez Usó & Marco Castillo (2017) take the three European ones for meteors.*
- **Cologne, 6 June 1198, about 3 pm** (*likely*). The "very bright star" taken as a sign for Otto IV: Venus was due south, 60° high, 45° from the Sun,
  at magnitude -4.3. The Goryeosa has Venus seen by day on 6 July. Caesarius of Heisterbach (Dialogus miraculorum X.25) tells it in almost the words of
  the annals and says that he was there.
- **Japan, 30 August 1587** (*likely*). "Like a guest star, seen all day": Venus was at -3.9, 28° west of the Sun, with Jupiter 2.8° and the crescent Moon about 21° from it.
- **Japan, 27 August 867** (*likely*). Venus was at -4.8, 34° east of the Sun.
- **Cologne, 1 August 1179, midday** (*suggestive*). Venus was at -4.7 and 4° from the crescent Moon, but 41° from the Sun, while the text
  says "beside the Sun". The Goryeosa has Venus by day on 22 August.
- **England, 24 April 1194, morning** (*suggestive*). Venus was at -3.9, 33° from the Sun, high in the south-east.
- **Could be wrong.** Venus is this well placed on 28% of all days (-4.15 or brighter and 30° from the Sun), so each match alone is weak. A fireball needs no planet.
- **Register and code.** The days above; `research/day_stars.py`.

### 48. The Japanese "guest star" of July 1408 may be Venus meeting Jupiter
*Suggestive. Checked 2026-12-21. Not found in SciX or on the web, nor in the four studies we read.*
- **Claim.** Imaeda & Kiang (1980) joined this star to the Chinese one of October as a supernova seen for 102 days, which they linked with Cygnus X-1.
  Stephenson & Yau (1986) rejected that and left the July star unexplained. It may be the conjunction of Venus and Jupiter that very morning.
- **Evidence.** Noritoki's diary for 14 July has only hearsay, "the appearance of a guest star etc.", and eight evil signs reported by the astronomers. Venus and
  Jupiter were 1.4° apart before dawn on the 13th and 0.7° on the 14th, 32° from the Sun. They are so close, and clear of the Sun, on 0.25% of days.
- **Could be wrong.** We screened about 20 such Japanese entries, so the chance of one match is near 5%. The astronomers knew both planets, and the
  diary does not give the place.
- **Register and code.** 1408 Jul 14; `research/day_stars.py`.

### 51. The two fiery stars of Christmas Eve 1167 were Venus and Jupiter
*Strong. Checked 2026-12-21. Not found in SciX or on the web*
- **Text.** Robert of Torigni: on the eve of Christmas two stars the color of fire in the west, one large and one small, almost joined, then far apart.
- **Evidence.** Venus and Jupiter stood 0.56° apart in the evening sky of 24 December 1167, 3.0° on the 27th and 6.8° on the 31st. No other Christmas Eve from 1100 to 1200 fits.
- **Use.** The next sentence in Robert is the birth of King John, whose year (1166 or 1167) is debated. The stars fix the year of the first sentence only.
- **Also.** Pingré gave these stars "under 1167 or a later year", and Hasegawa's comet no. 651 (December 1171) seems to rest on them.
- **John's birth.** Church (2020) puts it at Christmas 1166-67, from the travels of Queen Eleanor, and does not mention the stars. So Robert's two sentences seem to belong to different years.
- **Register and code.** 1167 Dec 24; 1171 Dec; `research/ephemeris.py`.

### 52. Martin of Troppau's star that entered the Moon, tied to the supernova of 1054, is Venus on 17 February 1086
*Strong. Checked 2026-12-21. Known in the main (Martínez Usó & Marco 2019), who link the annals of Cava with a chronicle of Bologna and Hayton of Corycus; Martin of Troppau is ours*
- **Evidence.** The annals of Cava and Monte Cassino have the same words for 17 February 1086. The crescent Moon covered Venus there at about 6:15 pm. Of all evenings of 17 February
  or of the same Roman day in other months from 1040 to 1095, only this one fits. Martin gives no year.
- **Register and code.** 1086 Feb 17; 1057 May 20; `research/ephemeris.py`.

### 53. Unnamed stars seen by day in medieval Europe were mostly Venus
*Likely as a group. Checked 2026-12-21. Not found in SciX. Martínez Usó & Marco Castillo (2017) take most of them for meteors*
- **New cases.** Rohr, 29 June 984: Venus at -4.6, 29° from the Sun, due south at about ten. Quedlinburg, spring 1008: -4.6, 45°. Magdeburg, 7 December 1014: -4.8, 44°. Faenza, 14 January
  1280: -4.6, 46°. Rome, June 1491: -4.4, 46°, about 6° from the old Moon, as the text says. (Constantinople, spring 1187, was here too; it is now more likely an eclipse, no. 75.)
- **The test.** We first had eight dated stars (984, 1008, 1014, 1077, 1179, 1194, 1198, 1535). On seven of them Venus was at least 25° from the Sun and at -4.2 or brighter, which
  holds on 29% of days: about 1 chance in 1,000. Four found afterwards (1180, 1280, 1283, 1491) all pass: 0.7% by chance. Only 1194 fails.
- **Rohr.** A modern register of the emperors' acts explains the star of 984 as a partial solar eclipse. There was none that day.
- **Could be wrong.** Some texts may still be fireballs. Later sources (1566, 1275) name Venus themselves, so people did know it.
- **Register and code.** The days above; `research/ephemeris.py`; `research/day_stars.py`.

### 54. The star that went behind the Moon at Gdansk on 12 March 1529 was Venus
*Strong. Checked 2026-12-21. Not found in SciX, nor in the list of Martínez Usó & Marco 2019*
- **Evidence.** The chronicle of Oliva has a bright star meet the Moon that evening and go behind it. The crescent Moon covered Venus there at about 7:25 pm.
- **Register and code.** 1529 Mar 12; `research/ephemeris.py`.

### 56. The Silla guest star of January 868 that "trespassed on Venus" was probably Saturn
*Likely. Checked 2026-12-21. Neuhäuser et al. (2016) discuss the record and suggest a comet, Mars, or a wrong month; they do not mention Saturn*
- **Evidence.** Venus passed Saturn at 1.0° before dawn on 5 and 6 January 868, inside the lunar month of the record. A month picked at random has such a meeting with some planet 9.5% of the time.
- **Pattern.** It is the third Korean "guest star" that stood where Saturn was, after 1163 and 1399 (no. 11).
- **Could be wrong.** Court astronomers should have known Saturn, and the Silla annals copy some records from China.
- **Register and code.** 868 Jan; `research/ephemeris.py`.

### 58. The daylight "comet" of November 1198 was probably Venus
*Likely. Checked 2026-12-21. Not found in SciX.*
- **Text.** Ralph of Coggeshall: a comet "appeared by day for 15 days in the month of November", foretelling the death of Richard I. Hasegawa lists it as comet no. 661.
- **Evidence.** Venus was 47° west of the Sun, its widest, at magnitude -4.4 to -4.6 all month, some 37° high in the south at nine in the morning. The Goryeosa has Venus cross the sky by day
  for two days from 9 November 1198. No other chronicle we read and no East Asian court has a comet then, though one seen by day would be the brightest of the century.
- **Could be wrong.** Ralph calls it a comet and was a contemporary.
- **Register.** 1198 Nov; 1198 Jul 6.

### 63. Pons-Gambart's comet may be the sword of summer 1454, and is not the comet of 1110
*Suggestive for 1454, likely for 1110. Checked 2026-12-21. Not found in SciX. The papers on its 2012 return are unread*
- **Claim.** Integrated back from 1827, comet 273P/Pons-Gambart (188 years) passed the Sun about 1645, 1454, 1256, 1064 and 864. So it cannot be the comet of 1110, with which Hasegawa & Nakano (1995) linked it
  when its period was thought to be about 60 years.
- **1454.** It came between July and October, within 0.2 to 0.35 AU of the Earth, and could have stood in the western evening sky for two weeks at magnitude 2 to 4. The longer chronicle of Pseudo-Sphrantzes has a
  sword-shaped comet every evening after sunset that summer.
- **Could be wrong.** The chronicle is a 16th-century expansion, and we tried 37 returns (no. 65), so one match means little. The comet's brightness is guessed.
- **Register and code.** 1454 summer; `research/periodic_comets.py`.

### 93. The great white star of 370 cannot have stood where the text puts it
*Strong that the text is wrong, open what the star was. Checked 2026-12-21. Not found in SciX, Ho or Hasegawa*
- **Text.** A note in the Kaiyuan zhanjing 77 quotes a lost Qin history (Shen Ying's Qinshu): 苻堅建元六年四月天苑有大星色甚白. "In the 4th month of the 6th year of Jianyuan
  there was a great star at Tianyuan, very white in color." Diviners called it a sign of peace. (Our translation.)
- **Claim.** It looks like a lost nova in Eridanus, but it is not one as written. From 12 May to 9 June 370 the middle and west of Tianyuan stayed at least 10° below
  the horizon of Chang'an in the dark; only its eastern end (eta Eridani) reached 4°, at the end of the month.
- **What it may be.** Venus was at its brightest (-4.5 to -4.7) in the evening, in the Well, the stars of Qin itself. Or it may be the guest star of 369 at the western wall (西垣)
  of Ziwei, seen from the 3rd month to the 7th: 苑 and 垣 sound alike, and the year is one off. If so, that nova was very white. We cannot choose.
- **Register and code.** 370 May-Jun; `research/auspicious_stars.py`.

### 94. The auspicious star of 398 was probably Venus meeting Saturn
*Likely. Checked 2026-12-21. Not found in SciX, Ho or Hasegawa*
- **Text.** Murong De led his people to Huatai in the 1st month (4 February to 4 March 398); 景星見於尾箕, "an auspicious star was seen at the Tail and the Basket".
- **Claim.** Its place, near where a guest star had shone in 393, suggests a nova. But Venus passed 0.8° from Saturn in the Basket about 15 January, some 22° high before dawn.
  An old definition makes an auspicious star out of several stars that join.
- **Could be wrong.** The meeting was three weeks or more before he arrived, and by then Venus had left the Basket; only Saturn was there. The sign may also be
  invented: the Tail and the Basket are the stars of Yan, the kingdom he claimed.
- **Register and code.** 398 Jan; `research/auspicious_stars.py`.

### 95. A second lost history backs the year of the comet of 373
*Likely. Checked 2026-12-21 against Hirayama (1911), Ho and Hasegawa; newer comet catalogs not checked*
- **Claim.** The comet that rose in the Tail and the Basket and swept the Well belongs to 373 and is not Halley's comet of 374. Hirayama had the year only from the Zizhi tongjian and from the
  Shiliuguo chunqiu, which is suspected of being a forgery. The Kaiyuan zhanjing 89 (8th century) quotes Che Pin's Qinshu for "the 9th year of Fu Jian, 4th month": 373.
- **Why it matters.** Ho and Hasegawa have no comet in 373.
- **Could be wrong.** The quotation leaves out the reign name. But it names the Murong as captives in Qin, which they were only after 370. All the accounts may go back to one Qin record.
- **Register.** 373 May-Jun.

### 96. The auspicious star of 971 was probably Canopus
*Likely. Checked 2026-12-21. Not found in SciX*
- **Claim.** The Songshi annals and the Yuhai date it 20 September 971. The Yuhai lists the days when the Song court saw the Old Man Star, Canopus. Fourteen autumn days
  we converted, from 965 to 994, all fall between 10 and 22 September, when it first stood 1-3° above Kaifeng's southern horizon before dawn. 971 has no entry of its own.
- **Could be wrong.** The Songshi treatise has another day, 2 October, and the court knew Canopus by name.
- **Register and code.** 971 Sep 20; `research/auspicious_stars.py`.

### 97. The guest stars of 1138 and 1139 were known at the Jin court too
*Strong that Jin stories name both, suggestive for the rest. Checked 2026-12-21. Not found in SciX*
- **Why it matters.** Both were counted as good nova candidates, but the catalogs rest them on one line each in the Songshi. The register now marks both as uncertain (finding 195).
- **Text.** The Da Jin guozhi 27 and two Song histories tell that the Jin minister Wanyan Xiyin asked about a guest star guarding Lu, the land under Lou. The Jin astronomer said that it was no
  concern of theirs. Then came a star guarding Chen, the land under Kang, and Xiyin was put to death.
- **Claim.** These are the stars that the Songshi puts at Lou in the 5th month of 1138 and at Kang on 23 March 1139. The Wenxian tongkao already joins the story to them.
- **The dates do not hold.** The story runs from the first star in the 5th month to the killing of the princes in the 7th. The Jin annals put that in 1139 (30 July), not 1138, so the star of Lou may belong to 1139.
  Xiyin died on 3 November 1140. The story puts the second star in the 9th month, or in the 7th; in the 9th month Kang was lost in the Sun's glare for most of 1139 and 1140. So it is no proof that the star lasted from March.
- **A caution.** Mars crossed the lodge Lou in June and July 1138, about 11° south of its stars. Astronomers knew Mars, but a report passed on by laymen might not.
- **Added 2026-12-23.** An older witness, Hong Hao, dates both stars a year later than the Songshi; see no. 158.
- **Register and code.** 1138 Jun-Jul and 1139 Mar 23; `research/auspicious_stars.py`.

### 98. The "northern lights" of Cuzco in 1683, 1720 and 1744 were probably not auroras
*Likely. Checked 2026-12-21. Not found in SciX*
- **Text.** The Anales del Cuzco tell of sparks and pillars of fire on 31 March 1683, plumes on 26 July 1720 and flames on 20 and 24 April 1744, and call them all *auroras boreales*.
- **The dates hold.** Every weekday that the text names fits, once 1720 is read as the 26th (another passage has the 16th). On 20 April 1744 the Moon, said to be near the zenith, stood 54° up.
- **Claim.** Cuzco lies near the magnetic equator, where even the greatest storms rarely reach, and 1683 falls in the Maunder Minimum. The text itself has lightning in 1744. Distant storms over the Andes and the Amazon fit better.
- **Could be wrong.** A letter from Potosí, 600 km away, reported the same lights on 20 April 1744. One storm is not easily seen from both.
- **Register and code.** 1683 Mar 31; 1720 Jul 26; 1744 Apr 20; `research/oceania_americas.py`.

### 99. The white comet of August 1700 at Cuzco may be the zodiacal light
*Suggestive. Checked 2026-12-21. Not found in SciX*
- **Text.** A white comet in the northwest, from the horizon to the zenith, for fifteen nights after 2 August 1700, from six in the evening until after midnight.
- **Claim.** We know of no comet that month. At seven the zodiac stood steeply in the west at Cuzco, 43° high at 60° from the Sun, and the Moon was gone from the evening sky for about two weeks around new Moon on 14 August.
- **Could be wrong.** The zodiacal light sets well before midnight, comes back every year, and stood nearer west than northwest. A comet missed elsewhere is possible.
- **Register and code.** 1700 Aug; `research/oceania_americas.py`.

### 100. Cuzco may have watched the great comet of 1744 longer than Europe did
*Suggestive. Checked 2026-12-21. We have not checked the last dates in Kronk*
- **Text.** A reddish comet in the south before dawn, from three or four until near five, for over fifteen days, "from the beginning of April or the end of May".
- **Claim.** By our rough orbit C/1743 X1 rose in the southeast 1.0 hour before the Sun on 1 April, 1.7 hours on 1 May and 3.0 hours on 30 May.
- **Could be wrong.** The hours fit May, but by then it should have been near magnitude 4 or 5, faint for a sight that alarmed a city.
- **Register and code.** 1744 Feb; `research/oceania_americas.py`.

### 101. Smaller dates from the Americas
*Likely. Checked 2026-12-21. Not searched*
- The comet at Cuzco "on Sunday 2 March 1668" was seen on Sunday 4 March; the 2nd was a Friday.
- The white comet of "Sunday 16 February 1702" was seen on Sunday the 19th, and is the great comet of that month.
- The two comets that the Anales put under 1617, from Diego de Mendoza's chronicle of Charcas, are probably those of November and December 1618.

### 102. The "Wabar fireball" of 1704 was probably not a fireball
*Strong that the poems do not describe one and that the published day is wrong; likely that they tell of something else. Checked 2026-12-22. Not found in SciX or on the web; Gnos et al. (2013), who
discuss the claim, are read only in abstract*
- **The claim tested.** Basurah (2003) dates the Wabar craters by two poems from Tarim to 1 September 1704. Later papers repeat it, and one website gives the fireball a path from south to north.
- **Text.** Both poems are in al-Saqqaf, *Tarikh al-shu'ara' al-hadramiyyin*, vol. 2 (1359 AH, 1940), pp. 54 and 68. Our translation:
  - *'Alawi b. 'Abd Allah Jamal al-Layl:* "On the night of Saturday a wind appeared with fire, a thing that filled us with dread. 'Why?' it was asked. I said: it came to part the wicked from the good. Tarim is
    like Medina in this sense, like the bellows in the Prophet's saying. It is a sign to frighten us from our Lord, and God has a secret in it, you fool."
  - *'Umar b. Abi Bakr Ba Yusuf al-Shibami:* "A fire appeared, a warning to the beholder; whoever saw it turned back with a flying heart. On the night of Saturday it was seen in pitch darkness, and
    twenty-nine of Rabi' II. At Tarim they saw it, on plain evidence. Its year, my friend: date it *bi-Rabi' al-akhir*."
- **What they do not say.** No sky, star or meteor, no path or direction, no thunder. Al-Saqqaf calls it "a fire like a wind in an outskirt of Tarim" and "the fire that blew in one of its quarters". A fire driven by the wind fits.
- **What Tarim could have seen.** Wabar is 625 km away, in the north-northeast. A light there must be 31 km up to clear even a flat horizon. Coming from the northwest, as the glass around the craters is
  usually read, the fireball would have stood under 5° high; from the south, about 11° at most. Tarim lies in a valley between cliffs.
- **The date.** 1 September 1704 was a Monday. The night of Saturday is Friday evening, so 29 August, if the new crescent was caught on 1 August, when it was barely visible.
- **Another year.** The letters of *bi-Rabi' al-akhir* add up to 1116, as al-Saqqaf has it. Without the *bi-*, which can be the plain word "by", they give 1114, whose 29 Rabi' II is Saturday 23 September 1702 in the
  tabular calendar. The crescent speaks against it: it was easy to see a day too early for that.
- **Could be wrong.** A light far off could have lit the whole valley, and the poets may have left out what everyone knew. The age of the craters (290 ± 38 years) still allows a fall in 1704.
- **Register and code.** 1704 Aug 29; the Wabar marker; `research/tarim_fire.py`.

### 106. Two of Vavák's "auroras", in 1784 and 1805, were fireballs
*Likely. Added 2026-12-22. Not searched.*
- **Evidence.** Seydl (1955) lists both as auroras. On 11 November 1784 the sky opened at daybreak with a light harder to look at than the Sun, and left
  a cross that faded arm by arm, the last like a coiled spring. On 21 October 1805 a light at eleven at night showed a needle on the ground, and a
  blood-red line stayed for five or six minutes. A light that lights the land, then a train that twists and fades in minutes, is a bolide.
- **Could be wrong.** Vavák gives the light of 1805 about two minutes, long for a fireball; he may have counted part of the train.
- **Register.** 1784 Nov 11; 1805 Oct 21.

### 107. The Japanese comet of January 1266 changed sides of the Sun, so both directions given for it can be right
*Likely. Added 2026-12-22. Not searched.*
- **The problem.** The Japanese record has a broom star in the east from 18 January into the next month. Hasegawa's catalog (1980) gives the south-west.
- **Evidence.** We computed places from the orbit that Hasegawa published in 2002. On 18 January the comet stood 48° west of the Sun, in the
  south-east before dawn. It passed the Sun between 30 January and 5 February, and by 5 February it was 33° east of it, in the evening west.
- **Could be wrong.** The orbit rests on the same few records, and we have seen only its table, not how he derived it.
- **Register and code.** 1266 Jan 18; `research/hasegawa2002_orbits.py`.

### 296. The "comet" of 23 February 1708 was Venus coming out from behind the Moon
*Strong. Added 2027-01-02. Not found in SciX (2027-01-02).*
- **Claim.** Hasegawa's comet no. 1013, from Struyck (1753) by way of Pingré (1784, pp. 40-41), rests on one Dutch ship at 30 degrees 24 minutes north. Its crew saw a comet below the Moon, and both set together an hour and a quarter later. It was never seen again in a very clear sky.
- **Calculation.** The Moon, 5 percent lit, covered Venus that evening. For a ship at 15 to 18 degrees west, Venus came out just below the Moon between 18:52 and 19:04, and set about ten minutes before it. The evening before and the evening after they were 12 degrees apart.
- **The hour and a quarter.** Venus set 40 to 52 minutes after it came out at those longitudes. It is 77 minutes at 24 degrees west. The printed longitude (1 degree 47 minutes) depends on the prime meridian used, which we do not know.
- **Could be wrong.** We have not seen the ship's journal or Struyck's own text.
- **Register and code.** 1708 Feb 23, now a planet; `research/comet_1708_venus.py`.

### 297. The comet that Kerguelen's ships saw on 11 August 1773 was Venus
*Likely. Added 2027-01-02. Not found in SciX (2027-01-02).*
- **Claim.** Pagès (*Voyages autour du monde* 2, 1782, pp. 46-47) reports a comet 4 degrees high in the west-northwest at half past six in the evening, at 34 degrees 21 minutes south, with its tail upward.
- **Calculation.** Venus stood at 4.1 degrees, azimuth 285. The comet of that year, C/1773 T1, was 22 degrees below the horizon.
- **Could be wrong.** The tail would have to be a beam of light in the haze. The book was checked in one printing.
- **Register and code.** 1773 Aug 11 (new, as a planet); `research/comets_ship_logs.py`.

### 298. Sarmiento's red shield in the Strait of Magellan was the rising half Moon
*Likely. Added 2027-01-02. Not found in SciX (2027-01-02).*
- **Claim.** On 7 February 1580 Pedro Sarmiento de Gamboa's crew saw a red, shield-like thing rise in the southeast by south an hour after nightfall, grow long like a lance over a mountain, and become like a half moon. It was the Moon.
- **Calculation.** The Moon, 54 percent lit, rose at about a quarter past nine at azimuth 131 to 134 degrees, an hour and three quarters after sunset.
- **Evidence.** Markham's translation (1895) hides this: it has "at one o'clock" and "in shape of a dagger" where the Spanish has an hour after nightfall and a shield.
- **Could be wrong.** Southeast by south is 146 degrees, some 13 more than the Moon's place. The mountains may have hidden it until later, when it stood farther to the east.
- **Register and code.** 1580 Feb 7; `research/ship_log_checks.py`.

## Texts: copies, readings and translations

### 42. The early Joseon annals repeat whole sets of meteors
*Strong that they are repeats, open which copy is right. Checked against the online Sillok on 2026-12-21. Not found in SciX.*
- **1397 and 1398.** Two meteors have the same words in the 2nd month of both years, the first on day 5 of each, the second on day 25 in 1397 and day 23 in 1398.
- **1413.** Meteors from mid-sky to the north-west and from Bi to Shi stand on days 29 and 30 of both the 4th and the 6th month.
- **1414 and 1415.** Three meteors in the same order stand in the 9th month of both years, on days 8, 18, 24 and 8, 19, 25.
- **Which copy.** For the third, 1415 has the right name of the asterism, 北河, and 1414 has it turned round, 河北. That may point to 1415 as the better text.
- **Glows too.** No. 281 finds the same with the glows of January 1405.
- **Why it matters.** Counts of meteors from the Sillok, used to study showers, count these twice.
- **Register.** 1397 Mar 4 and 24; 1398 Feb 21 and Mar 11; 1413 May 28 to Jul 27; 1414 Sep 21 to Oct 7; 1415 Oct 10 to 27.

### 285. The Mingshi runs together two appearances of the comet of 1591
*Strong. Added 2026-12-31. Not searched in SciX.*
- **Claim.** The Mingshi (27) has the comet in the northwest on 13 April, "passing Wei, Shi and Bi", and in Lou on 23 April. No comet can do that: in April Shi and Bi are in the dawn sky, and Lou lies between them and Wei.
- **Text.** The Veritable Records (Shenzong shilu 234, [day guiyou, 30 April](https://archive.org/details/nlc-892-cbm0195-367387/page/n35)) quote the grand secretary Shen Shixing: it was in Wei in the northwest on the evening of the
  20th of the 3rd month, and "lately again in the northeast, in Shi and Bi", with a longer tail. The chapter opens with "the comet entered Lou" on 23 April. So it went Wei, Lou, then Bi and Shi: from the evening to the morning sky, past the Sun.
- **Calculation.** Wei stood 21 degrees from the Sun on 13 April, 12 degrees up in the west-northwest at dusk. Lou was about 10 degrees from the Sun on 23 April. Bi and Shi were 38 and 54 degrees from it on 30 April, up before dawn.
- **Also.** Ho (1962, no. 576) reads the first lodge as the 12th (Wei, the Rooftop, in Aquarius). The character is that of the 17th (Wei, the Stomach, in Aries).
- **Register and code.** 1591 Apr 13; `research/moon_and_sun.py`.

### 281. The Taejong annals enter the sky notes of January 1405 again a year later
*Likely. The direction of the copying rests mainly on Venus. Added 2026-12-31, both months read in the online Sillok. Not searched in SciX.*
- **Claim.** Red glows of the 12th month of Taejong 4 (January 1405) stand again in the 12th month of Taejong 5 (December 1405 and January 1406). Three are merged, a fourth is doubtful. No. 42 found the same with meteors in 1397-98 and 1414-15.
- **Same days.** All four glows of the later month fall on days that also have a glow in the earlier one: 6 (south-west in both), 21 (east-north-east and east in both), 26 (north-east in both) and 24 (east, then south-east).
  The halo with mock suns on day 2, the mock suns on days 10 and 12 and Venus by day on day 11 return as well. The day signs differ, so the notes were fitted to each year's calendar.
- **Which year.** On 11 January 1405 Venus was 45 degrees from the Sun at magnitude -4.8, as good as it gets for seeing it by day. On 1 January 1406 it was 29 degrees away at -3.9; 7 of the 123 dated East Asian records of Venus
  by day in the register, or 6%, are as poor. So the notes probably belong to 1405.
- **The later month is not all copy.** It has Venus and Saturn meeting on day 24, and they stood 0.3 degrees apart on the evening of 14 January 1406 (58 degrees apart a year earlier).
- **No such run elsewhere.** We compared the headlines of the sky notes of all 18 years of Taejong, and of the 37 months of later reigns whose glows return on the same day a year later. No other pair of months repeats its glows this way.
- **A remainder.** Outside Taejong, 24 glows return on the same day of the month a year later, against 15 by chance (0.7% of runs do as well). The excess is spread over several days on either side, the directions agree no
  better than on neighboring days, and the other sky notes of those months do not repeat. So we see no copying there, but we do not know what makes the excess.
- **Could be wrong.** The two months were picked out because they matched. Glows gather in the dark of the Moon, which makes matching days easier: over the whole reign, 2% of runs give four matches.
- **Register and code.** 1405 Jan 6, 21 and 26 (the rows of 1405 Dec 27, 1406 Jan 11 and 16 are merged into them); 1405 Jan 24; 1406 Jan 1 and 14. `research/sillok_repeats.py`.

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

### 49. The smoking stars of the Codex Telleriano-Remensis are not Venus at the time of the comet, nor clearly a volcano
*Strong for Venus, suggestive for the volcano. Checked 2026-12-21. Not found in SciX; the specialist studies of the codex not read.*
- **The figures.** Under 1533, 1534, 1535, 1537 and 1539 the painter used one sign: a large white star among small ones on a blue disc (a half disc in 1533), with
  curls of smoke. No mountain is drawn (ff. 44v-45v, seen in the BnF scan).
- **Venus.** The gloss for 1533 says that the star was Venus. But Venus was within 10° of the Sun from about 25 June to 5 September, while the comet of 1533 was watched from
  1 July to 16 September. If the sign is that comet, the gloss is wrong.
- **The volcano.** Volcano lists give Pico de Orizaba, whose Nahuatl name Citlaltepetl means Star Mountain, an uncertain eruption in 1533-1539: the first and last years of this sign.
  Humboldt had wondered whether the "star that smoked" was this volcano, and noted that the gloss says Venus (in Hamy 1899). The eruption may rest on that idea alone.
- **Could be wrong.** We could not open the volcano lists' own sources, only a search summary. Comets do not prove the sign either: they were seen in most years of
  that decade, and none is known for 1535.
- **Register and code.** 1533, 1534, 1535 and 1539 Apr-May; `research/day_stars.py`.

### 72. Most of Korea's "vapors like fire" were not aurorae; the glow of spring fires fits better
*That most do not follow the Sun: strong. That fires explain many of them: likely. Checked 2026-12-21. We found no paper that proposes fires; Stephenson & Willis (2008) name them and reject them in a sentence or two (SciX full text; Wang 2021, He 2021, Yan 2023 and Stephenson & Willis 2008 read).*
- **Why it matters.** Stephenson & Willis (2008) read these records of the Joseon court as aurorae. They studied 97 records of 1625-1628. Wang et al. (2021) list 2,013. He et al. (2021, PNAS) take those in the south for "equatorial aurorae" over a weak
  spot in the Earth's magnetic field, and follow that spot with them; Yan et al. (2023) find in them an 8-year solar cycle during the Maunder Minimum.
- **They ignore the sunspots.** From 1700 to 1810, when sunspot numbers are known for every year, the yearly count of vapors does not follow them (373 nights, rank correlation -0.03; -0.04 for the south side alone;
  nothing at lags up to 5 years). Had half of the nights been aurorae in step with the spots, a match this poor would come up in fewer than 1 of 100 simulations. Yan et al. rest the link on two peaks, 1625 and 1639.
- **They keep the season of fires.** Of Wang's records from 1500 on, 1,137 fall in February-May and 180 in August-November. Aurorae favor both equinoxes: the European ones in our register are 94 and 119. Autumn nights were
  watched: the court's meteors are 47 and 70. Recorded Joseon forest fires (Kim et al. 2019) are 50 and 0. The rank correlation of the months with those fires is +0.68 for Wang's list and +0.91 for our 368 nights.
- **North and south behave alike.** Spring leads autumn 107 to 24 on the north side and 403 to 95 on the south side, though the first should be ordinary aurorae and the second something else.
- **The 8-year cycle is weak.** We get the same peak, 8.2 years, for 1645-1715, but random drift gives one as high in 18% of runs. The period sits in the spring records; those of other months lack it.
- **A witness.** On the last night of the 12th month (12 January 1507) a red vapor like fire light stood in the north-west. The king's secretaries said that mountain fires had burned for several li that day and that
  they suspected this was their light. The court historian called that flattery, for explaining away a warning from Heaven (Jungjong sillok, 2nd year, 1st month, day 12). Officials had reason not to give the plain
  explanation. Wang et al. themselves left out days on which a fire disaster is mentioned, so the overlap was noticed.
- **They follow dry days, a little.** The Secretariat diary gives the weather of each day. In 24 random spring months, clear nights with a vapor had rain or snow on 3.8% of the three days before, where other clear nights
  of the same months lead one to expect 7.0% (p = 0.015). We fixed the design and repeated it on 40 other months: 5.6% against 8.0% (p = 0.04). The three days after show nothing. But nights with meteors, our control, lean
  the same way (all 64 months: 5.9% against 7.6%, p = 0.03; vapors 4.9% against 7.6%, p = 0.004), so part of it is just that fine spells last. Set directly against meteor nights, vapor nights are still drier (p = 0.05 over
  three days, 0.005 over five), but we chose that comparison after seeing the rest.
- **They fade through the night.** On moonless nights of February-May (254 in Wang's list), 63% have a vapor in the first of the five night watches, 50, 38, 34 and 34% in the next. Meteors in the same diary do the
  opposite (29% in the first watch, 48% in the last). Fires lit by day die down like this; aurorae should be commonest near midnight.
- **The published case for aurorae.** Stephenson & Willis (2008) argue from the skill of the observers, the spring maximum, the scarcity near full moon and the sunspot maximum of about 1626. The
  first shows only that the glows were seen. They put the missing autumn maximum down to cloud, but the same court reported more meteors in autumn than in spring. Their own table agrees with ours: 55
  mentions at dusk or in the first watch against 6 in the fifth, and 77 on the south side against 40 on the north.
- **A king who took them for fires.** In the 2nd month of 1668 the king said that fire light had been seen from the palace on five or six of the last six or seven days, so many houses must be burning.
- **Could be wrong.** In 1625-1628, 28 of 90 nights fall in December and January, before the season of the recorded forest fires. The vapors peak in March-April, the forest fires in April-May, and Kim's months may be lunar; burning of fields in early spring could fill the gap, but we have not tested it. In the crown prince's
  diary of 1649-1659 (Bahk et al. 2022) the vapors are 139 and 20, but their months match halos of the Moon (+0.75) better than fires (+0.49, p = 0.11), so clear or hazy spring nights may play a part. The sunspot test
  assumes that such aurorae rise and fall with the spots. The scarcity near full moon, known since 2008, fits any faint glow. Some of the nights, above all in the north, may still be aurorae, and the red vapors of Goryeo before
  1392 (95 and 47) look different.
- **No single fire matched.** The royal tomb at Gimpo burned at midnight on the 28th of the 3rd month of 1639, but it lies west-north-west of the palace and that night's vapor stood in the north-east.
- **Register and code.** 1507 Jan 12; `research/fire_vapors.py`, `research/fire_vapors_dry.py`.

### 118. The Korean guest star of 19 December 1759 is a misfiled line about a comet

*Likely. Added 2026-12-23. Park, Jeon & An (2022) list it as a real guest star that nobody had discussed,
and propose WX Arietis or another faint binary as its source. They do not mention the comet. Not found elsewhere in SciX.*

- **Claim.** The annals of King Yeongjo have a guest star "faintly seen above Tianjun" on the first day of the 11th month,
  19 December 1759. There was no such star. The line belongs one month later, to the great comet C/1760 A1.
- **Evidence.** The diary of the Royal Secretariat (Seungjeongwon ilgi) has nothing in the sky that day or the three days
  after. It first has the guest star on 8 January, when observers were appointed as custom required, and two days later a
  minister calls it unexpected. On 19 and 20 January, in the 12th month, it says "faintly seen above Tianjun" word for word.
  Both months begin on a day with the same stem (dingwei and dingchou). By our own calculation from its published orbit the comet was
  in Virgo on 19 December, but the Korean places from 8 January on fit it.
- **Could be wrong.** The diary was rebuilt after fires, so a line may have been lost from it. Mira stood beside Tianjun
  about a month past its peak that December, so a real sighting of it cannot be ruled out.
- **Register and code.** No row of its own; told with Comet 1759 III of January 1760. `research/tianjun_1759.py`.

### 120. The "large star with small stars round it" of 1595 was Venus in the Beehive cluster

*Likely. Added 2026-12-23. Not searched.*

- **Claim.** The Guangdong gazetteer has "a large star in the east, small stars gathered round it" in 1595, with no month.
  It was Venus inside the Beehive cluster, before dawn on 24 and 25 August.
- **Evidence.** We looked for any planet within 4.5 degrees of the Beehive or the Pleiades that year. Venus passed 0.6
  degrees from the middle of the Beehive, 28 degrees from the Sun, in the eastern dawn sky. Mercury came only within
  3.2 degrees of the Pleiades, close to the Sun, and Mars within 3.3 degrees of them in January 1596, in the evening.
  The same gazetteer's "star entered the Moon" of the eighth month of 1586 is also Venus, which the Moon covered as seen
  from Guangzhou at dusk on 15 September.
- **Could be wrong.** The Beehive's stars are hard to see at dawn beside Venus, and the line could describe a halo or a
  fireball instead.
- **Register and code.** 1595 and 1586, type planet. `research/gazetteer_stars.py`.

### 122. The Korean sighting of Tycho's supernova on 6 November 1572 has no real date

*Strong. Added 2026-12-23. Not found in a SciX full-text search.*

- **Claim.** Green and Stephenson (2003) say that the supernova of 1572 was discovered in Korea on 6 November, two days
  before China. The Korean text gives only the tenth lunar month, 6 November to 4 December. It cannot count as the first
  sighting.
- **Evidence.** The revised annals of King Seonjo have the line under the first day of the month, 6 November. The same ten
  characters stand in the court diary of Yi I (Yulgok), an official of the time, under the tenth month without a day.
  The entries before and after it are the same in both, in nearly the same order. The annals put the whole month under its
  first day. One of those entries is the death of the scholar Gi Daeseung, and his biography dates that to the first day
  of the eleventh month, 5 December.
- **Could be wrong.** The compilers may have had a dated observatory report as well. We have not read the second Korean
  report, in the Jeungbo munheon bigo. Stephenson and Green (2002) may discuss the date.
- **Register.** 1572 Supernova of 1572. The dates in China (8 November) and Europe stand.

### 123. The guest stars in Mibu Takasuke's diary, 1607-1630, are Venus, Jupiter and Mars

*Likely. Added 2026-12-23. Not searched.*

- **Claim.** The court secretary Mibu Takasuke logged "guest stars" in Kyoto for years: two as bright as the Moon in
  September 1607, one in July 1608, and two that he followed almost nightly from July 1618 into the summer of 1619. They
  were planets. None is a nova. The guest star of 10 February 1614, for which the shogunate ordered prayers, was very
  likely Venus.
- **Evidence.** We read the entries in the Dai Nihon shiryo and computed the sky over Kyoto for each date. In 1607 Jupiter
  (-2.9) rose in the east while Venus (-4.4) stood in the west. In 1608 Mars (-2.1 to -2.3) rose in the southeast and
  crossed to the west by late night, as he says. In August 1618 Jupiter was at opposition in the east and Venus low in
  the west, and he notes that the western one was up only in the evening. He calls the comets of 1607 and 1618 by another
  name on the same nights. Venus or Jupiter also fits the later history's guest stars of 1617, 1620, 1622 and 1630.
- **Could be wrong.** With five bright planets one of them is often up, so a single undescribed entry (1617, 1620, 1622,
  1630) proves little. The strength is in 1607, 1608 and 1618, where direction, hour and motion are given.
- **Register and code.** 1607, 1608, 1614, 1617, 1618, 1620, 1622 and 1630, type planet. `research/takasuke.py`.

### 124. A Japanese guest star of autumn 1602 may be the star that Kepler could not explain

*Open. Added 2026-12-23. Not searched.*

- **Claim.** A guest star seen in Japan in the 8th and 9th months of 1602, which "before long entered the Moon", could be
  the small star that Kepler saw beside the Moon on 21 December 1602 (no. 113).
- **Evidence.** Kepler's place, in Pisces, was in the west before dawn in September and in the east at dusk in late
  October, as the Japanese line has it. No bright planet was in the eastern evening sky in the 9th month. The Moon passed
  0.2 degrees from the place on 28 October, within that month.
- **Could be wrong.** That passage came in daylight, with the Moon below Kyoto's horizon. Venus fits the star in the west,
  and a comet was seen from Korea in August. The Japanese line is known to us only from a history of the 1850s; we looked
  for it in two chronicles of the time, and neither has it. The Moon passes some star every hour.
- **Register and code.** 1602, type uncertain. `research/takasuke.py`, `research/kepler_star_1602.py`.

### 126. Japan first saw the supernova of 1006 on 28 April, and a scholar's memorial of that year proves the day

*Strong. Added 2026-12-23. Not found in SciX full-text searches or one web search; Kanda (1935) and Stephenson & Green (2002) not checked.*

- **Claim.** The first sighting in Japan was on the 28th day of the third month, 28 April 1006. The day cannot be a
  copying slip, and the alternative of 16 April (Neuhäuser et al. 2017) falls.
- **Evidence.** The date was known only from the Ichidai yoki, which adds an impossible day name (wuzi), so its day number
  has been doubted. The Dai Nihon shiryo (series 2, vol. 5, p. 392) prints a second text, from the "Rekizu" in the records
  of the Yanagihara family: the opinion on the guest star by the court scholar Yoshizumi. He says that from the 23rd to the
  28th of the third month the hexagram Guai ruled, one line a day; that "it first entered on the 28th"; and that this is
  Guai's top line, "in the end there is misfortune". The count of six days fixes the 28th by itself. In the calendar that
  Japan used, Guai rules for 6.087 days, starting as long after the mean solar term Guyu. We computed that start: 23 April
  1006, which was the 23rd of the month. The court heard these opinions on 21 July (sixth month, day jiawu), so he wrote within
  three months of the event.
- **Could be wrong.** "It first entered on the 28th" has no subject in the printed extract; we take it to be the star,
  as in the Ichidai yoki. Yoshizumi may have used the same astronomer's report, so this secures the date reported, not
  a second sighting. If the calendar's solstice ran a day late, the hexagram would start on 24 April.
- **Register and code.** 1006 Supernova of 1006. `research/hexagram_1006.py`.

### 128. Three Japanese stars that "entered the Moon" are planets

*Strong. Added 2026-12-23. Not searched.*

- **Claim.** The strange or guest stars that Kyoto sources put at the Moon on 3 October 1426, 18 May 1561 and 24 May 1563
  are Venus, Venus and Jupiter.
- **Evidence.** On each named day, and no other bright planet being near, the planet stood at the Moon while both were up:
  Venus was covered from 16:33 to 17:50 in 1426; Venus passed 0.30 degrees from the centre of the Moon, whose radius was
  0.25, at 19:44 in 1561; Jupiter was covered at 20:32 in 1563.
- **Could be wrong.** The diary of 1426 has the star below the Moon first and inside it later, the reverse of what
  happened. We read 1426 and 1563 in scanned text, and 1561 on the page.
- **Register and code.** 1426 Oct 3, 1561 May 18, 1563 May 24, all type planet. `research/star_enters_moon.py`.

### 129. A second "guest star" at Kappa Lupi, about 1073

*Open. Added 2026-12-23. Not found in one SciX full-text search.*

- **Claim.** A diviner of Emperor Go-Sanjo reported a guest star in the Cavalry General (Kappa Lupi), the star beside which
  the supernova of 1006 had shone. We know no list of guest stars that has it.
- **Evidence.** Kujo Kanezane's diary for the 10th day of the 4th month of 1169 has the story from the diviner's grandson. A
  rival said that it was no guest star but the General itself. The story ties it to Go-Sanjo's last illness; he died on 15 June
  1073, when Kappa Lupi stood 10 degrees high in the south at dusk.
- **The date is loose** (added 2026-12-24). The print of 1906 has a great event "within three days", but the encyclopedia Koji ruien quotes "within three months", and the story only says that the star came in Go-Sanjo's reign,
  1068 to January 1073. One other strange star is known from those years: "a body like a cloud, and it had light", on 8 March 1071 (Fuso ryakki 29). It has no place, and may be the trail of a fireball of the same night.
- **The star of 1016 is not a second case.** The print's "reign of Sanjo" is a misprint for Go-Sanjo; the Japanese witness for 1016 falls away.
- **Could be wrong.** It is a family tale told 96 years later to prove an ancestor right. The star may have been the General itself,
  seen low through thin air, or the tale may borrow the place from the famous star of 1006.
- **Register.** 1073 May-Jun, type uncertain, graded story.

### 131. The "new stars" of the Dutch newspapers are bright planets

*Strong for 1654, 1670, 1868 and 1891; Likely for 1652, 1660 and 1673. Added 2026-12-23. Not searched.*

- **Claim.** We searched the Dutch newspapers in Delpher from 1618 to 1899 for the words for new star, strange star and
  unknown star. They hold no unknown nova. Seven new or midday stars they report are Venus (1652, 1654, 1670, 1673),
  Jupiter (1660), Mercury (1868) and Saturn (1891).
- **Evidence.** In four of the seven, Venus stood 45 to 47 degrees from the Sun at magnitude -4.5 to -4.7, close to its
  greatest brightness, and at the hour and in the quarter of the sky given. In 1660 Jupiter was opposite the Sun within
  days of the letters. In 1868 the finder himself, and in 1891 the newspaper, named the planet.
- **Correction, 2026-12-26.** We had dated the first report to December 1650. The head of the newspaper reads 1652, no. 48, and
  the star belongs to about 14 November 1652. Venus was then a morning star that set before the Sun, so the words "until
  evening" do not fit it.
- **Could be wrong.** The scanned text of the 17th century is poor, so a search by word misses some reports. The letters of
  1660 and 1673 give no hour. Two reports stay open: Rome in April 1678 and Tinos in February 1684.
- **Register and code.** 1652 Nov 14, 1654 Mar 4, 1660 Feb-Mar, 1670 Feb 11, 1673 Aug 29, 1678 Apr, 1684 Feb, 1868 Nov 20,
  1891 Jan. `research/newspaper_stars.py`.

### 132. The guest star of 1690 was fixed, faded in a week, and was measured correctly

*Strong. Added 2026-12-23. Not found in SciX: no paper on the guest star that we found cites Gerbillon or Schiaparelli's note.*

- **Claim.** The "unusual star" of autumn 1690 is most likely a fast nova in Sagittarius at RA 278.4, dec -34.2 (J2000). It was
  seen from Sep 28 to at least Oct 4, not for two nights, and the Peking bureau's measured place is sound.
- **Evidence.** Gerbillon's journal, printed by Du Halde in 1735, says the observatory found a new star in the neck of
  Sagittarius on Sep 28. He saw it as a fixed star of the fourth magnitude on Sep 30 and noted that it had faded clearly by
  Oct 4. Schiaparelli drew attention to the passage in 1874, but did not know the Chinese record. The bureau measured 3 deg 18'
  from chou gong and 34 deg 20' south. Hoffmann & Vogt (2020) read this as counted from the mansion Wei and rejected it. Chou
  gong is the sign that starts at right ascension 270, as in Yau's 1988 translation. The star is then 2.0 degrees east of
  Epsilon Sagittarii, the third star of Ji, as the same report says in words. It stood about 11 degrees up at the hour given,
  which fits the haze that hid it on Oct 1. The Moon was down and no planet was within 40 degrees. Hasegawa's date of Oct 23
  comes from the day name jiyou in the Qing history; the 8th month has only yiyou, Sep 29.
- **Could be wrong.** We have the bureau's report only in Yau's translation. No motion was measured after Sep 30, so a slow,
  tailless comet is not strictly excluded. Of the known outbursting stars, ASASSN-17nd (dwarf nova, about 850 parsecs away) and
  Gaia20bht lie 0.4 degrees off, but 0.7 such stars are expected that close by chance.
- **Register and code.** 1690 Sep 28-Oct 4. `research/jesuit_star_1690.py`.

### 133. The "half moon" that Korea saw beside Xuanyuan on 2 July 1604 was Venus near Regulus, but its shape was not visible

*Strong for the place, suggestive for the cause of the shape. Added 2026-12-23. Not searched.*

- **Claim.** The revised annals of King Seonjo say that Venus took the shape of a half moon and joined the stars of Xuanyuan.
  The place and the phase are right, yet the eye could not have seen the phase.
- **Evidence.** Venus stood 1.6 degrees from Regulus, 44 degrees from the Sun in the evening sky, 59 percent lit. Its disk
  was 20 seconds of arc across, about a third of what the eye can make out. The report says that the shape came and went,
  which points to the air or to glare.
- **Could be wrong.** A few people have claimed to see the crescent of Venus by eye, but only when it is about three times larger.
- **Register and code.** 1604 Jul 2. `research/venus_1604.py`.

### 134. Two Korean guest stars, of April 1702 and February 1760, are known comets

*Strong. Added 2026-12-23; 1702 tested against a diary from Rome 2026-12-24. Not searched.*

- **Claim.** The guest star of 22-23 April 1702 is the comet C/1702 H1, and the one of 9-19 February 1760 is C/1760 B1.
- **Evidence.** We computed both comets from their published orbits. In 1702 the comet was 0.06 of the Earth's distance away
  and moved about 10 degrees in a day, from Aquila to Ophiuchus, as the Korean star did. In February 1760 C/1760 B1 climbed
  from beside Eta Leonis to the north, along Xuanyuan, on the dates of the Korean reports.
- **Test for 1702.** JPL's orbit uses data from 23 April on. Bianchini in Rome measured the comet on 20 and 21 April (*Observationes*, 1737, p. 21); the
  orbit misses those places by 2.0° and 0.1°. The Korean measurement of 23 April (10 du from Dou, 49 du from the pole) lies more than 20° off the path. Read
  as 79 du, and west of Dou, it lies 0.9° from the path. That reading is our conjecture: 四 for 七, and a free choice of side.
- **Could be wrong.** The comet left the lodge Nü on 20 April, two days before the Korean date. The Korean place for 22 April 1702 is only a lodge, a strip of the whole sky.
- **Register and code.** 1702 Apr; 1760 Jan (Comet 1759 II). `research/tianjun_1759.py`, `research/comet_1702.py`. See also no. 118.

### 137. A Korean encyclopedia files Kepler's supernova twice, the second time 60 years late

*Strong. Added 2026-12-23. No earlier study found in SciX. Park, Jeon & An (2022) print both entries, take that of 1684 for a real guest star and suggest a comet for the other.*

- **Claim.** The guest star above Tianjiang that the Jeungbo munheon bigo puts under 1664 is the supernova of 1604. In the same way
  its guest star at Jiao under 1684 is the tailed star of 17 November 1744.
- **Evidence.** 1604 and 1664 share the year name jiachen, 1684 and 1744 share jiazi, so a slip of one cycle moves an entry by exactly
  60 years. The entry of 1664 has the supernova's place, color, twinkling and course: seen from the 9th month, lost, seen again in the
  east, gone the next year. The annals of King Hyeonjong and the diary of the Royal Secretariat for that autumn have no such star. The
  entry of 1684 gives the 14th day of the 10th month. In 1744 that was a dingsi day, the day the book gives for the star of 1744.
- **Could be wrong.** The diary has gaps. A note in Xu, Pankenier & Jiang (2000), which prints the book's entries, was not checked.
- **Why it matters.** If the copy is sound it adds two details: as large as Jupiter, and last seen in Korea in the 5th month of 1605
  (mid June to mid July).
- **Register and code.** 1604 Oct 10; 1744 Nov. Day names in `research/reread_records.py`.

### 138. The guest star of December 1661, a nova candidate, moved 8 degrees in four days

*Strong. Added 2026-12-23. Neuhäuser & Neuhäuser (2021) not checked. Park, Jeon & An (2022) also call it a comet, from its motion.*

- **Claim.** It was a comet. Hasegawa (1980) already listed it as one, but Hoffmann & Vogt (2020) keep it among 24 nova candidates and
  searched for its remains.
- **Evidence.** The diary of the Royal Secretariat gives measured places. From 16 to 20 December they go from about RA 312.3, dec -10.5
  to RA 318.4, dec -5.6 (equator of 1661), steadily northeast, while the star faded.
- **Could be wrong.** Little. The diary has lost characters, but four places agree.
- **Register and code.** 1661 Dec 14. `research/reread_records.py`.

### 139. The "sungrazing comet" of 31 October 1663 may be the great comet of 1664, dated a year early

*Open. Added 2026-12-23. No earlier study found in SciX.*

- **Claim.** Hasegawa & Nakano (2001) list it as a possible Kreutz comet. It may be C/1664 W1, whose known orbit does not graze the Sun.
- **Evidence for.** Both start on the first day of the tenth Chinese month, one year apart, and they last 89 and 94 days. The gazetteer of
  Fujian has a comet in the tenth month of 1663 in one section and in the tenth month of 1664 in another.
- **Evidence against.** Annals written at Kovilj in Serbia have a tailed star that lasted many days from 1 December (11 December new
  style), in the winter after the fall of Uyvar, that is 1663-64 (Stojanović 1927, no. 996). It would be the only witness outside China.
  But the comet of 1664 was at its best in December a year later, and the annals' next heading is a year off.
- **Could be wrong.** We have not read the Chinese record behind the 2001 list.
- **Register.** 1663 Oct 31.

### 140. The Korean annals themselves say that the "large star" of 1645 was Mars

*Strong. Added 2026-12-23. Not in Neuhäuser et al. (2025).*

- **Claim.** The "large star" that entered Yugui in the 2nd month of 1645, once tied to the nova shell of AT Cancri, is Mars, entered two
  months early. Neuhäuser et al. (2025) had concluded this from the wording and the sky.
- **Evidence.** The annals of King Injo have, on 17 May 1645, "Mars entered Yugui". Mars was then at longitude 121, in the Ghost; in
  the 2nd month it was some 25 to 37 degrees away. For the like entry of 4 October 1031 we agree with them too, but find Mars at
  magnitude +0.7 in 1031 and +1.4 in 1645, not near -1.5 as they give. So its brightness does not explain "large", and a slip of one
  character (大 for 火) does.
- **Register and code.** 1031 Oct 4; no row for 1645. `research/reread_records.py`.

### 142. Morocco very probably recorded Tycho's supernova of 1572

*Likely. Added 2026-12-23. No earlier study found in SciX.*

- **Claim.** The "great star" of the reign of the Saadian sultan Abdallah al-Ghalib is the supernova of 1572.
- **Evidence.** Al-Ifrani (Marrakesh, died in the 1740s or before) lists three signs by reign: a great star not seen in ordinary times, under
  al-Ghalib, who died in January 1574; a red light in the east under his son (1574-76); a great comet in Scorpius under Abu Marwan
  (1576-78), which is that of 1577. He calls the third a comet and not the first. Al-Nasiri repeats it: "a star that was not known".
  The supernova is the only great new star of that reign, and stood from November 1572 to early 1574.
- **Could be wrong.** No year, month or place is given. Comets were seen in 1558 and 1569, and he wrote about 150 years later.
- **Follows from it.** The red light, which two aurora catalogs put in 1570-71, belongs to 1574-76. Their year comes from the sentence
  before it, about locusts.
- **Register.** 1572 Nov 8; 1575 (1574-76).

### 143. Istanbul saw the comet of 1596 three weeks before Europe and Korea

*Likely. Added 2026-12-23. No earlier study found in SciX.*

- **Claim.** The first known sighting of C/1596 N1 was on the night of Wednesday 26 June 1596 by an Ottoman astronomer, Sulayman.
- **Evidence.** Katib Chelebi quotes his treatise: a star with a lock at 19 degrees of Taurus on Wednesday, 1 Dhu al-Qa'da 1004. Run back,
  the comet's orbit puts it at 14 degrees of Taurus that night, 50 degrees from the Sun and rising before dawn. The first sightings
  known until now are of 18 July in East Frisia and 19 July in Korea.
- **Could be wrong.** One edition has 11 degrees, not 19. The year is printed with a digit lost, though the words give 1004. He has a
  second star in the south on 10 July, which nothing explains. The treatise itself has not been read.
- **Register.** 1596 Aug 5.

### 144. Baghdad watched the supernova of 1006 for about 102 days

*Strong for the text; the dates are in Goldstein (1965). Added 2026-12-23. The reading of the Alfi is ours, not searched.*

- **Claim.** The "fifteen nights" and "as large as the moon" that the Tarikh-i Alfi (1580s) takes from Ibn al-Jawzi are garbled.
- **Evidence.** Ibn al-Jawzi's own text has a star like Venus with rays on the ground like moonlight, from the eve of Friday 1 Sha'ban
  (2-3 May) until the middle of Dhu al-Qa'da (about 13 August). The weekday is right. "Until the fifteenth" became "fifteen nights".
- **Register.** 1006 May 1.

### 145. Four comets in Arabic lists of comets are misdated or not comets

*Likely, each on its own. Added 2026-12-23. No earlier study found in SciX.*

- **1104** (a white star like a second Moon, Ibn al-Dawadari) is the comet of February 1106. An older chronicle, the Bustan al-jami', has the same
  star in the west, half a sign from the Sun, in Pisces, where the comet of 1106 stood.
- **1233** (a great elongated light in the east) is the comet of October-December 1232. The text gives only AH 630, which began on 18 October 1232.
- **1265** is the comet of 1264. Al-Yunini tells it on the same page as a crowning on Thursday 12 Shawwal, which was a Thursday in 1264 and
  not in 1265. Against this, another weekday on the page fits 1265.
- **August 1474** lasted ten degrees of the sky's turning, 40 minutes, so it was probably a fireball's train. Ibn Iyas shortened his teacher
  al-Malati's words, and so made a comet of it.
- **Could be wrong.** The first two match a year and a place, not a date.
- **Register.** 1104; 1233 Jun-Jul; 1265 Jul 25; 1474 Aug 14.

### 146. Chacornac's lost star of August 1852 was printed with the wrong sign, and may have been a nova

*Strong for the place, open for the nova. Added 2026-12-23. No later discussion found in SciX.*

- **Claim.** The star of magnitude 7 that Chacornac charted on 7 August 1852 and found gone on the 20th stood at declination -14, not +14 as
  printed twice. Its place is RA 21h 44.6m, dec -13 53' (J2000).
- **Evidence.** His charts followed the ecliptic, which runs near -14 at that right ascension. There the Tycho-2 catalog has two stars of
  magnitude 9.5 to 9.7 on either side of the place and one of 8.7 to measure from, as he describes. At +14 it has none of this. No
  bright asteroid, nor Uranus or Neptune, was within 4 degrees.
- **Could be wrong.** A tailless comet or a slip in plotting. He saw it on one night, and it lies 45 degrees from the Milky Way.
- **Register.** 1852 Aug 8.

### 147. The star that entered the Moon as the Ming fell was Saturn, on 11 February 1644

*Strong. Added 2026-12-23. Not found in SciX, which holds little on local histories.*

- **Claim.** The omen told of the last weeks of the Ming, "a star entered the Moon", was Saturn passing behind the Moon.
- **Evidence.** The gazetteer extracts for Zhending (Gaoyi) give the 4th of the first month, in the hour from 17:00 to 19:00. The Moon hid Saturn at
  Peking from 18:22 to 18:50 local time that evening and grazed it at Gaoyi. The 24th, given for Hejian, and the day *guichou* (also the 24th),
  given for Peking and by Dong Han, had no planet near the Moon.
- **Could be wrong.** No text names the planet. We tested planets on the 24th, not faint stars.
- **Register and code.** 1644 Feb 11; `research/daytime_planets.py`.

### 148. The "stars" of 1057 and 1059 are shortened meteor notes, not flashes or a recurrent nova

*Strong. Added 2026-12-23. Strom et al. (2012) list both as possible gamma-ray burst flashes and tie 1057 to the guest star of 1430; no reply found in SciX.*

- **Claim.** Both entries belong to the Songshi's running list of meteors and have only lost their paths.
- **Evidence.** Nearly every entry in Songshi 57-60 opens with 星出, "a star came out of", and then gives the path. By our count 34 of 1,330 such
  entries stop after the place, and a looser count gives 47. The ones of 1057 and 1059 stand among ordinary meteors of the same weeks.
- **Could be wrong.** A bare note cannot prove that the star moved.
- **Follows.** The guest star of 1430 beside Nanhe loses its only sign of an earlier outburst.
- **Register.** 1057 Oct 14 (the Songshi gives day dinghai; a modern compilation prints Oct 3) and 1059 Dec 3, now typed meteor; 1430 Sep 9.

### 149. The nova candidate of 304 stood where Jupiter was

*Open. Added 2026-12-23. Not searched for in SciX.*

- **Claim.** The "guest star" that guarded Bi in the fifth month of 304 may be a slip of the pen for Jupiter (客星 for 歲星).
- **Evidence.** Jupiter was in the lodge Bi all that month, close to the first star of the Hyades. The same treatise has Jupiter guarding Dongjing the next year.
- **Could be wrong.** Jupiter is in the lodge at that season in about 30% of years, so this may be chance.
- **Register and code.** 304 Jun-Jul; `research/daytime_planets.py`.

### 152. The Persian court saw Kepler's supernova on 10 October 1604 and measured its place

*Strong. Added 2026-12-23. No Persian record of the star found in SciX or on the web; the passage has been in print since 1987, so a Persian study may exist.*

- **Claim.** The journal of Jalal, court astrologer of Shah Abbas, records the supernova of 1604 on the day of the first Chinese record and a
  day after the first sightings in Italy.
- **Evidence.** Printed edition, p. 269, read on the page: on the 16th of the month (Jumada I 1013) a star appeared "from the succession of the
  stars", and "its place was at 18 degrees in Sagittarius". The date is 10 October 1604, and the weekdays given elsewhere in the journal that
  year fit the calendar used. The supernova stood at 17.7 degrees of Sagittarius. The shah was then camped near Kars.
- **Not a planet.** Jupiter stood at 19.4 degrees, Mars at 20.1 and Saturn at 11.0. The writer was an astrologer who followed them.
- **Could be wrong.** The journal was put in order later, so the day may come from notes. It gives no brightness or duration, and one phrase
  ("it had a shape and a face") is unclear.
- **Register and code.** 1604 Oct 10; `research/persia_1604.py`.

### 153. The Yemeni report of the supernova of 1006 goes back to a chronicle written at San'a in the same century

*Strong. Added 2026-12-23. Rada & Neuhäuser (2015) and Neuhäuser et al. (2017) know the report only from histories of the 14th and 16th centuries, and suppose a lost source. SciX has nothing on this chronicle.*

- **Claim.** The Tarikh San'a of Ishaq al-Tabari (died about 1058) is that source, or the nearest witness to it.
- **Evidence.** It has the whole report, with details that the later copies lost or garbled: the star rose between the mansions al-Ghafr and
  al-Iklil, which is right for the supernova; it was "as big as Venus", where a later copy seems to have made "four times" out of an unclear
  word nearby; and "its light grew every night" while it stayed in its place.
- **Follows.** San'a saw the star from about 17 April 1006, before its peak and eleven days before Japan (no. 126). By our calculation it rose there
  28 to 33 minutes after sunset on 16-17 April, as the text says ("half an hour"), and by 25 April at sunset.
- **Could be wrong.** The date can slip by a day or two, and a full Moon stood near the star on the first night. The manuscript was not seen.
- **Register and code.** 1006 May 1; `research/sanaa_1006.py`.

### 154. A Greek chronicle's "cross made of stars" in 1572 is very likely Tycho's supernova

*Suggestive. Added 2026-12-23. Schreiner, who edited the text, leaves it unexplained; nothing in SciX makes the link.*

- **Claim.** The short chronicle of a Cretan, "in 1572 there appeared in the sky a cross made of stars", describes the new star with Cassiopeia.
- **Evidence.** The supernova and Alpha, Beta and Gamma Cassiopeiae made a cross whose arms, 7.8 and 6.2 degrees long, met at 91 degrees almost
  exactly in the middle of both. Bayer in 1603 called the same four stars an almost perfect rhombus.
- **Could be wrong.** No month is given, and the entry stands before one of 8 October 1572, a month before the star was seen elsewhere. Many
  sets of four stars make a cross, and halos of the Moon are often called crosses, though not "of stars".
- **Register and code.** 1572 Nov 8; `research/cross_1572.py`.

### 155. Constantinople saw the comet of 1033 before China did

*Strong for the year. Added 2026-12-23. The French editors of Skylitzes (2003) already give 1033; lists of meteors and comets do not.*

- **Claim.** The "meteor with great noise" of 28 February 1031 in lists of meteors is the comet that China first saw on 5 March 1033.
- **Evidence.** Skylitzes says that the star was seen from 20 February until 15 March, with a bow above it, and has an earthquake on Tuesday
  6 March. That was a Tuesday in 1033, a Saturday in 1031. Cedrenus, who copies him, has 28 February.
- **Follows.** Two fireballs from the same author also move: Friday 28 July is 1032, not 1031, and the Sunday after Easter under Michael IV is
  21 April 1034, not 29 April 1033. His supposed comet of 1029 is probably that year's falling star.
- **Could be wrong.** We read translations, not the Greek. The noise does not suit a comet.
- **Register.** 1033 Mar 5, 1032 Jul 28, 1034 Apr 21, 1029.

### 156. Two Mexican chronicles of 1572 very probably report Tycho's supernova

*Likely. Added 2026-12-23. Not found in SciX or on the web: a 2025 paper on Mexican records of the star of 1604 and one of 2026 on comets in
Nahua annals mention neither.*

- **Claim.** The supernova of 1572 was seen in Mexico. We know of no other record of it made in the Americas.
- **Evidence, Chimalpahin.** His Sixth Relation says under 2 Flint, 1572, that "one star was seen toward Acolhuacan, as if it were burning". Texcoco, the
  chief town of Acolhuacan, lies at azimuth 345 degrees from his home town, Amecameca. The supernova crossed due north there, 47 degrees high, at about eight in the evening on
  8 November, and then sank through azimuth 342 to 330. No planet can stand in the north. For comets he writes that a star "smoked"; here he uses "burned".
- **Evidence, Tello.** His chronicle of Jalisco (about 1650), book 2, p. 614, closes the year 1572 with "a comet that lasted six months". It gives no
  tail. No comet that we know of between 1570 and 1576 lasted nearly so long.
- **Could be wrong.** Neither gives a month, and each lacks what the other has: Chimalpahin the duration, Tello the direction. Both wrote decades later, and
  Chimalpahin knew Martínez's book of 1606, which mentions the star. A fireball in the north is possible for the first.
- **Register and code.** 1572 Nov 8; `research/sn1572_persia_mexico.py`.

### 157. The comet of May 1733 was seen at Potosí as well as from the Cape

*Strong. Added 2026-12-23. A search of SciX found no paper that joins the two; we read only the abstract of Koninckx et al. (1995), who
know of no observations from the northern hemisphere.*

- **Claim.** The comet that ships saw off the Cape of Good Hope on 17 May 1733 is the one that Arzáns logged at Potosí for ten nights from 17 May.
- **Evidence.** The same day and the same part of the sky, the west after sunset. Arzáns wrote this part of his chronicle as things happened.
- **Could be wrong.** He gives no star or constellation. His hour, six in the evening, is early for a faint comet.
- **A misprint to avoid.** J. A. C. Oudemans worked out a place from the log of the Ypenroode, which saw the comet in the northwest by west at about 8 p.m. on 17 May. Comptes rendus 93 (1881), p. 174, prints
  the declination as -18°33'. A body there would set in the west-southwest, so it must be north. The abstract of Koninckx et al. puts the place in Gemini, which agrees.
- **Register.** 1733 May 17.

### 158. The second guest star of the Jin court may have been Jupiter in 1140

*Suggestive. Added 2026-12-23. Continues no. 97. Not found in SciX.*

- **Claim.** Hong Hao, a Song envoy held by the Jin, dates the stars over Lu and Chen to 1139 and 1140, a year later than the Songshi
  dates its stars at Lou and Kang. In 1140 a bright planet stood in Kang: Jupiter.
- **Evidence.** His years fit the executions in the Jin annals, and the Songshi's do not. By our calculation Jupiter was in Kang from mid-March to late
  August 1140, at magnitude -1.8 to -2.4, and stood still there in June. He calls the first a guest star and the second only a star.
- **Could be wrong.** The Songshi calls both guest stars, and its astronomers knew Jupiter, which was two lodges away in March 1139. There may
  have been two different objects. The star of 1139 is therefore marked as uncertain in the register (finding 195).
- **Register and code.** 1138 Jun-Jul; 1139 Mar 23; `research/second_witnesses.py`.

### 159. Two Korean comets of 1063 are notes on meteors

*Strong for 25 October, likely for 22 August. Added 2026-12-23. Not searched.*

- **Claim.** "A star came out of Tianshi and reached Wei and Ji, as large as a bowl" is a meteor, though Hasegawa lists it as a comet. So, probably, is the
  star with a tail that came out of the north and ended at Di on 22 August.
- **Evidence.** The Goryeosa writes its meteors with these verbs and sizes. On the night of 22 August the Songshi reports hundreds of stars flying west.
- **Follows.** The stars of 4 August 1082 (Korea) and 11 July 1584 (China) are written in the same way, and are now marked as uncertain.
- **Could be wrong.** The entry of 22 August uses *bo*, a word for comets.
- **Register.** 1063 Aug 22, 1063 Oct 25, 1082 Aug 4, 1584 Jul 11.
- **Correction (2026-12-23).** For 11 July 1584 the case is weaker: the same annals use "strange star" of the comet of 1580 and the supernova of 1604. It stays undecided.

### 160. A stone fell at a house door near San'a on 21 January 1675

*Strong. Added 2026-12-23. Not found in SciX. We have not been able to read Hofmann & Gnos (2025) on the meteorites of Arabia, which may list it.*

- **Claim.** A chronicle of San'a records the fall of a meteorite at Ghadran, on a date that can be fixed to the day.
- **Evidence.** Yahya b. al-Husayn, who lived then, writes that a stone fell in the afternoon in sunshine, with a roar heard as far as San'a, at the door of
  a house, on 24 Shawwal 1085. The sunshine rules out lightning. Two other Yemeni texts report a fireball that broke in three with thunder in December
  1629 or January 1630, and a star that fell by day on 6 November 1251, a date whose weekday fits.
- **Could be wrong.** He reports what he was told. No piece is known to survive.
- **Register and code.** 1675 Jan 21, 1629 Dec, 1251 Nov 6; `research/second_witnesses.py`.

### 161. Lundmark's supernova of 1855 cannot have been one

*Strong. Added 2026-12-23. Himpel (1942) rejected its companion of 1856 but accepted this one "with some probability".*

- **Claim.** The Bonn star of February and April 1855 between NGC 2941 and NGC 2943 was not a supernova in either galaxy.
- **Evidence.** The galaxies recede at 7,300 and 8,400 km/s, so they are about 105 and 120 megaparsecs away. A type Ia supernova there would peak near
  magnitude 16. The Bonn telescope stopped near 11.5, so the star would have needed absolute magnitude -24 or brighter, on two nights two months apart.
- **Could be wrong.** Nothing that saves the supernova. Whether the star was real stays open.
- **Register.** 1855 Feb 9.

### 162. The possible nova of 1873 in Perseus dates from December, not July

*Strong for the month. Added 2026-12-23. Not found in SciX.*

- **Claim.** The General Catalogue of Variable Stars dates NSV 837 to 16 and 18 July 1873. Zinner's December is right.
- **Evidence.** The star was measured with a meridian circle, which catches it only as it crosses the meridian: about 8:45 in the evening in mid-December,
  about seven in the morning, in full daylight, in mid-July.
- **Could be wrong.** We have not seen the Harvard observing books.
- **Register.** 1873 Dec 16.

### 167. Two Persian historians of the time report Tycho's supernova, one with month, place and brightness

*Strong. Added 2026-12-23. SciX has no paper on either text. A Persian news article of 2016 already ties a later copy of the second to Tycho's star, so
the first Persian identification is not ours. Iranian journals were not searched.*

- **Claim.** Qazi Ahmad Qumi's Khulasat al-tawarikh gives the supernova of 1572 in Rajab 980 with the Sun in Sagittarius, which is 12 November to 6 December. Tycho
  first saw it on 11 November.
- **Evidence.** We read the passage in a manuscript scan: a fire "near Banat al-Na'sh and beside the north pole", equal to Venus "or rather larger", for nine
  months. Venus was then a bright morning star, so the two could be compared in one night. Hasan Rumlu, whose chronicle ends in 1577, has the fire at the pole
  and the nine months. The star stood 28 degrees from the pole and never set in Persia. Nine months from Rajab reach August 1573; Tycho lost it in March 1574.
- **Why it was missed.** The texts say "fire", not "star", and the English translation of Rumlu (1934) has only "a light".
- **Could be wrong.** The two share their wording, so they are not independent. The Bear is a loose place for a star in Cassiopeia.
- **Register and code.** 1572 Nov 8; `research/sn1572_persia_mexico.py`.

### 168. The guest star "at Mao" in the life of Liu Xisou is the supernova of 1054, with the place of an eclipse

*Likely. Added 2026-12-23. Not found in SciX; work in Chinese was not checked.*

- **Claim.** Liu Xisou, an astronomer of the Song, read a guest star at Mao as the death of the Khitan emperor. A later historian dates that star to 1053. It is the supernova.
- **Evidence.** The earliest life (Longping ji 15) has the Sun eclipsed in the 4th month of the first year of Zhihe "and a guest star at Mao". By our calculation 0.71 of the
  Sun's diameter was covered at Kaifeng on 10 May 1054, with the Sun in Mao. No guest star of 1053 is in the chronicles that we searched.
- **Added.** In February 1055 the official Zhao Bian wrote that the brilliance of the "ominous star" had not yet withdrawn. The Songshi has no dated sighting between
  summer 1054 and spring 1056.
- **Could be wrong.** The supernova appeared two months after the eclipse, and Mao is the next lodge to its own. That the two were run together is our guess.
- **Register and code.** 1054 Jul 4; `research/sn1572_persia_mexico.py`.

### 171. An Ottoman historian probably reports Tycho's supernova, and Hammer took it for a comet

*Likely. Added 2026-12-23.*

- Ibrahim Peçevi (born 1574) reports under AH 980 (14 May 1572 to 2 May 1573) a very large and shining star in the north,
  which the astrologers took for a sign of rain and floods. The passage describes no tail, and we know of no comet in that year.
- Against it: the heading calls it a tailed star, and Peçevi copied an older source that we have not found. There is no month.
- Hammer-Purgstall (1835) took it for a comet. Nobody whom we found connects it with the supernova (SciX and two web searches).
- With no. 142, 154, 156 and 167 this is another literary tradition for the star outside Europe and East Asia.

### 172. Winterthur saw the supernova of 1572 four days before Tycho, and other lay witnesses

*Likely. Added 2026-12-23.*

- The annals of Bernhard Lindauer, pastor at Winterthur, date the star to 7 November (old calendar). Wolf printed the sentence in
  1865, so the record is not new, but the register lacked it. It reaches us through a copy.
- New for the register: Haecht at Antwerp, Wedel in Pomerania (color by month), Kronstadt, Holinshed, Kim U-ong in Korea.
- The court chronicle of Manipur has a "python" that flew in the sky in 1572-73. It may be the star, or the comet of 1577 five years early.

### 173. Transylvania's three great stars of 1604 may be Jupiter, Mars and the supernova

*Possible. Added 2026-12-23.*

- Farkas Bethlen reports three unusual stars as bright as the evening star. The smallest leapt between the other two and then
  went ahead of them for some days. By our calculation Mars passed between the supernova and Jupiter about 7 to 9 October
  1604 and then drew away. The third star could also be Saturn. Script: `research/annal_planets.py`.
- Not found in the literature (one SciX and one web search).

### 174. Two officials wrote of a guest star in Scorpius in 1225, which no list has

*Likely. Added 2026-12-23.*

- Wei Liaoweng puts it in the lodge Wei in the fifth month (8 June to 6 July 1225), and Zhang Zhongshu mentions a guest star too.
- The Songshi has a guest star in the same lodge on the day *jichou* of the sixth month of 1224. The day *jichou* also
  falls on 6 July 1225, the last day of the fifth month. So the Songshi may have put one star a year early; by chance a day name fits a
  given month about half the time.
- SciX has no paper that names Wei Liaoweng beside a guest star. Work in Chinese was not searched.

### 175. The congratulation of May 1006 survives, and gives the day of the supernova as 1 May

*Strong. Added 2026-12-23.*

- Yang Yi drafted it for the chief minister in the same month. It gives the second of the month, 1 May; the Songshi's day name is 6 May.
  It also says that the star had grown brighter since, which agrees with the San'a chronicle (no. 153).
- It repeats the report of the astronomical bureau, so it is not an independent sighting. SciX has no paper on the star that names Yang Yi.

### 176. A private Korean diary supports the guest star of 1592 at Tiancang

*Likely. Added 2026-12-23.*

- It ties the star to the comet of August 1593, so it was not a misplaced note on the supernova of 1572 or 1604, as Hoffmann and Vogt
  suspect for the Korean guest stars of 1592. It says nothing about the other three. Its writer may have heard of the star at court.
- **Correction (2026-12-23).** The observatory withdrew this star in 1594 as an ordinary one (finding 189). The diary shows that people knew of the report, not that a new star shone.

### 177. Baghdad may have seen the aurora of 6 December 1193 that China recorded

*Possible. Added 2026-12-23.*

- Sibt ibn al-Jawzi reports a fire on the eastern horizon all night and a pillar from sky to ground on the eve of 10 Dhu al-Hijja 589. By the
  tabular calendar that is the evening of 6 December. The Songshi has an aurora on that night and a sunspot from 3 to 12 December.
- A burning building is possible, and the date can be off by a day.

### 178. The diary of the astrologers of Siam keeps good dates, and so does the chronicle of Manipur

*Strong. Added 2026-12-23.*

- Siam: Saturn behind the Moon on 29 November 1774 and Venus on 20 February 1811, Saturn beside the eclipsed Moon on 14 December 1796: each fits our
  calculation for the day given. Manipur: the star that went behind the Moon on 13 January 1740 was Saturn, not Jupiter as the editor suggests.
- Stars by day at Paris (about June 1569) and Moscow (20 June 1604), and the new star over Paris after Easter 1606, fit Venus. Script: `research/annal_planets.py`.

### 179. The Korean guest star of 3 May 1356 was probably a comet that Egypt saw

*Likely. Added 2026-12-23.*

- The Goryeosa reports a guest star close to the Moon on 3 May 1356. No planet fits (no. 135), so it stood as a nova candidate.
- Egyptian chroniclers report a large star with locks of hair in Jumada I AH 757, 2 to 31 May 1356. A second one, Malati, places it between a
  storm two months earlier and the events after it, which supports the month.
- Against it: the Egyptian texts give no day and no place in the sky, and the Korean one mentions no tail or motion.
- The row is now "uncertain". SciX has no paper that links the two; three papers on Korean guest stars were not opened for this.

### 180. The comet of 1680 was seen from Siam at noon, the day after it passed the Sun

*Firm for the record, which rests on a summary of a letter. Added 2026-12-23.*

- The daily register of Batavia Castle for 1681 sums up letters from ten Dutch posts in Asia. From Siam: seen dimly on 29 November, and on 19 December at
  bright noon close to the Sun, much more clearly than before.
- By our calculation (`research/comet_1680.py`) it passed the Sun on 18 December and was about 3 degrees from it at that noon. The distance and the time of
  its closest approach are those of the JPL list; the angles of the orbit still need checking against a published table.
- On 16 January Batavia says that it covered the star at the head of Andromeda; the orbit puts it about 1 degree from that star.
- We found no paper that uses the register for this comet (SciX). Kronk's *Cometography* was not checked.

### 181. The "lucky star" of 24 July 1340 was probably Venus beside Jupiter

*Likely. Added 2026-12-23.*

- Yang Yu of the Yuan astronomical bureau tells how colleagues urged a report of a lucky star seen the night before 25 July 1340, and how Yang refused.
- Venus and Jupiter were 0.4 degrees apart that evening and 2.3 degrees two days before (`research/planets_1340_1625.py`). The text gives no direction.

### 182. Two Chinese writers saw Venus go behind the Moon, in 1561 and 1625

*Firm. Added 2026-12-23.*

- 18 May 1561, Hangzhou: Tian Yiheng times a star that invades the Moon at 6:45 in the evening. Venus was behind the Moon there from 6:07 to 7:12.
  It is the "strange star" that pierced the Moon in the Japanese record of the same night, which we had already read as Venus.
- 29 August 1625, Jiangxi: Zheng Zhongkui has a star covered by the crescent Moon before dawn. Venus was hidden from about 4:00 to 5:03.

### 183. Five comets of 981-1009 in the lists are probably echoes of others, and two of them of the supernova of 1006

*Likely for 981, 995 and 997; possible for 1003 and 1009. Added 2026-12-23.*

- Pingré, and Hasegawa after him, used an edition of the annals of St. Gallen whose years run six years late. The Monumenta edition has the comets of 981,
  995 and 1003 in 975, 989 and 998, and in each of those years China has a comet at the right season. Stephenson, Clark & Crawford (1977) made this check of the
  annals; which rows of the lists it empties is our reading.
- The "fearful comet in the south" of 997 has the words of Alpert of Metz on a comet of 1005 or 1006. That of May 1009 has the month, the south and the long
  stay of the supernova, each from a different late compiler, so this one is weak.

### 184. Icelandic sailors described the motion of Halley's comet in 1301

*Likely. Added 2026-12-23.*

- The Icelandic annals say that merchants at sea about 29 September saw the comet go "backward" each evening from the northeast to the north. China followed
  it from Gemini past the Northern Dipper, which from 64 degrees north is that path, against the turning of the stars.
- Pingré's comet seen "in Iceland from early to midwinter" in 1301 rests on the same entry, which puts it near the middle of October. So part of
  the evidence for a second comet that winter falls away.
- The same annals see the comet of 1315 from Christmas to 2 February, inside the Chinese dates. We did not find the better edition (Storm 1888).

### 185. Johannes Krabbe measured the supernova of 1604 on eight evenings, and de Thou's early date comes from Krabbe

*Firm for the measurements; likely for de Thou. Added 2026-12-23.*

- Krabbe's pamphlet (Wolfenbüttel, 1605) gives the place of the star on 14, 16, 22 and 23 October and 5, 7, 11 and 20 November 1604. The dates are in the old
  calendar: the places given for Mars, Jupiter and Saturn fit 14 October and not 4 October.
- The first places are up to 0.7 degrees from the remnant, the last ones 0.2 to 0.3. The drift made Krabbe take the star for a comet, and Kepler attacked this.
- De Thou's "3 October" is Krabbe's date in the old calendar, 13 October. It is not a sighting before 9 October.
- Three SciX searches found no use of the measurements. Brethauer (1974) on Krabbe is unread.

### 186. The dates of five novae can be followed night by night in the first reports

*Firm: read in the original journals. Added 2026-12-23.*

- V841 Ophiuchi (1848), T Coronae Borealis (1866), Q Cygni (1876) and T Aurigae (1891-92) have dated estimates in the journals of the time, and WY Sagittae (1783)
  has three nights. The tables are in `papers/reports/res-europe-5.md`.
- The star 52 Serpentis on old globes, close to V841 Ophiuchi, was a slip in the reduction of an observation of 1690, as Hind found. It is not an earlier eruption.

### 187. The "thunder over the whole world" of 9 October 1650 was the volcano Kolumbo

*Likely. Added 2026-12-23. Not in the register: it is no event of the sky.*

- Ferenc Nagy Szabó heard it in Transylvania, about 1,100 km from Santorini, and later learned from a freed captive that a hill of foam-stone had burst out of the
  sea. Réthly took it for a meteor. The literature puts the climax of the eruption on 29 September 1650; that is the same day if it is in the old calendar, which we did not check.
- One SciX search found no paper that names Transylvania.

### 188. Three bright "stars" in Transylvania and at Cádiz were planets

*Likely. Added 2026-12-23 (`research/planets_1569_1822.py`).*

- 11 May 1569, noon, Bistritz: Venus, 45 degrees from the Sun. 6 September 1635: Venus and Jupiter, 0.6 degrees apart at dawn. Mid-February 1822, Cádiz: Venus
  at magnitude -4.8, 31 degrees from the Sun.
- 24 February 1643, "three unusual stars": Jupiter and Saturn, 1 degree apart. The third is less sure; Mercury passed them about 4 March.

### 189. The guest star of 1592 at Tiancang was withdrawn by the Korean observatory; Chi Ceti fits it

*Strong for the withdrawal (published by Park, Yoon & Koo 2016), likely for the star. Added 2026-12-23 (`research/chi_ceti_1592.py`).*

- On 15 September 1594 the observatory told the king that the "guest star" had never moved or changed and was an ordinary star, reported by mistake (Seonjo sillok 27/8/2, read).
- **Ours.** Chi Ceti, magnitude 4.7, stands 0.56 degrees from Zeta Ceti; the annals put the star about 0.45 degrees from it, a little fainter than the stars of Tiancang.
- **Follows.** The other three guest stars of 1592 come from the same officers and lose most of their weight. Finding 176 shows only that people knew of the report.
- **Could be wrong.** A star this bright falls so close by chance about 8 times in 100; the withdrawal carries the case.

### 190. Scheiner's "nova" of 1612 was an ordinary star that Jupiter passed

*Strong, but not new: Winnecke (1878) named the same star. Added 2026-12-23 (`research/scheiner_1612.py`), corrected 2026-12-25.*

- **Known before.** Winnecke (Vierteljahrsschrift der Astronomischen Gesellschaft 13, 283-288) found the star Lalande 18886, of magnitude 7.8. Its place, brought to our epoch, is HD 83225 within about 45". Winnecke still thought that it might have been a variable or new star in 1612. Ours is the fit to the drawings and the case that it was an ordinary star.
- Eight drawings fit HD 83225 (magnitude 8.0) to 2.5' with one scale; the three other stars near do worse. The Moon stood 4 degrees from Jupiter on 10 April.
- **Could be wrong.** Scheiner called it as bright as the moons of Jupiter, 2.5 magnitudes brighter than this star is.

### 191. Richer's "nova" of 1673 is the height of one star with the time of another

*Strong. Added 2026-12-23 (`research/richer_1673.py`). Zinner (1926) is unread.*

- The height is that of Nu Puppis (to 0.2') and the clock time that of Chi Carinae (to 9 seconds). Both were measured on 24 January. Chance: about 1 in 1,200.

### 192. Hevelius's "nova" of 1678 (V529 Orionis) was 57 Orionis

*Strong for the second star; the first does not fit. Added 2026-12-23 (`research/hevelius_1678.py`). One SciX search found no such calculation.*

- The Moon did not cover Chi-1 Orionis at Danzig that night, so the catalog place built on it means nothing. It covered 57 Orionis within 2 minutes of the time given, once 6 to 8 minutes are added for a slow clock.
- **Follows.** Packer's 76-year return to Shackleton's star of 1894 falls away, and so does the use of finding 170.

### 193. The guest star of 31 January 66 was probably the first sight of Halley's comet

*Likely. Added 2026-12-23 (`research/guest_stars_before_600.py`). One SciX search; Kronk's Cometography 1 is unread.*

- By the orbit of Yeomans & Kiang (1981) the comet stood 8 degrees high in the east in the dawn at Luoyang, 20 degrees from the Sun, five days after perihelion.
- **Could be wrong.** The record gives no place but "the east".

### 194. The Moon dates the guest star of the Weishu to 537, not 538 or 541

*Strong. Added 2026-12-23 (`research/guest_stars_before_600.py`). Not searched.*

- The next sentence has the Moon cover Beta Tauri twice in one year. That fits 3 March and 10 September 537, to 0.1 degree, and no such days in 538 or 541.
- **Follows.** The guest star of 541 in the Xi Wei shu is probably the same record under a wrong year. That book is unread.

### 195. Words that do not show whether a guest star was a nova

*Likely. Added 2026-12-23. Counted in the treatises themselves (`papers/reports/cn-*.md`).*

- **"Guarded".** Songshi 56 says that Halley's comet "guarded" Zhang in June and July 1145, so the word does not prove that the stars of 1138 and 1139 stood still.
- **"Came out at X, N days".** The Hou Hanshu uses it of a comet of 71 that crossed 90 degrees, so the 48 days of the guest star of 70 do not show that it stood still.
- **A star "as large as a lamp" or "a quince".** In the Goryeosa these are sizes of meteors: 8 of 9 times and 96 of 97 times.
- **Silence about motion.** In the Ming shilu it counts for a star that lasted: 14 of 16 guest stars that can be judged moved, and the text says so. This helps the star of 1430.
- **Register.** Rows that rest on the bare words "guest star" are now "comet or nova, unclear". Only 369, 722, 837 May 3, 1203, 1408, 1430 and 1437 stay as nova candidates.

### 196. Planets behind three more guest stars

*837 and 1073 open, 1388 not a planet but a meteor. Added 2026-12-23 (`research/mercury_837.py`, `jupiter_1073.py`). Park, Jeon & An (2022) discuss R Aquarii for 1073 and do not name Jupiter.*

- **837 Apr 29.** Mercury came within 1 degree of Dongjing and was lost in twilight when the star vanished. Chance: about 5 percent.
- **1073 Sep 10 and 1074 Aug 19.** Jupiter stood due south of Dongbi in 1073; the day name of 1074 also exists in 1073. Chance: about 7 percent for any bright planet.
- **1388 Mar 29.** The Ming shilu keeps the path that the Mingshi dropped: a meteor.

### 197. The lucky star of January 1431 had a tail and did not come back in April

*Likely. Added 2026-12-23. The shilu was read in a corpus with reading errors; check the character for "broom" in a printed copy.*

- On 29 April, when the Mingshi has it "seen again", the shilu reports only the Korean envoy who brought congratulations on it.

### 198. The star of 1572 turned red in December, by four dated statements outside Tycho

*Likely. Added 2026-12-23. Baade (1945) had one exact date.*

- Red or dark red about 22 December (Ursinus and Busch, Erfurt), 24 December (Peucer, Wittenberg; from Baade), about 28 December (Chytraeus, Rostock: "begins to become somewhat
  redder") and near the end of the month in the old calendar (Misocacus, Danzig). All in our calendar but the last.
- **Could be wrong.** Peucer, Busch and Ursinus were neighbors and may have read each other.

### 199. "First seen on 5 November 1572 at 7:44 in the evening" is the time of a new Moon

*Strong. Added 2026-12-23. Two SciX searches found nothing on it.*

- Winand's almanac for 1606 prints it as the first sight. Tycho's chart of 1573 is drawn for the new Moon before the star, "day 5, hour 7, minute 55", because the moment of its first appearance could not be known.

### 200. How bright the seven nova candidates of 369-1437 were

*Rough estimates. Added 2026-12-23 (`research/nova_magnitudes.py`). Not searched for earlier estimates, except for 1408.*

- **From the days in sight**, with the fading times of 244 novae (Schaefer 2022): 369 about -1.4 (-3.6 to 0.7), 722 about 1.9 (0.8 to 2.3), 837 about 0.2 (-1.7 to 1.7), 1437 about
  1.3 (-0.3 to 2.2). The ranges hold the middle 68 percent of the draws. The page shows them as rounded values with even error bars.
- **From the words**: 1203 was "as large as Saturn", which then stood at 0.3. 1430 was "like a pellet", a word used for magnitudes from 0.5 (1604) to about -4 (1572); its 26 days give
  0.8, and we take 0 +- 2. For 1408 we use the range of Yang, Vogt & Hoffmann (2025), -4 to 0.
- **Could be wrong.** The method needs a nova that was found at its peak and followed until it faded. The law fits T Coronae Borealis (1866) and Nova Cygni 1876 for only about a week. In 1437 moonlight may have ended the record early.

### 201. Sunspots seen by eye and auroras fade together when the Sun is quiet, but pairs days apart prove little

*The slow link is firm, and known in outline; the link within days is not decided. Added 2026-12-24 (`papers/reports/spots-auroras.md`, kept out of the repository).*

- **Decades.** From 960 to 1900 the spots recorded in East Asia and the auroras recorded in Europe and the Near East rise and fall together in 20-year steps. The rank correlation is 0.44 once the
  number of comets, meteors and planets recorded is taken out; none of 44 shifts does as well. It stays positive (0.25 to 0.72) for steps of 10 to 40 years, for other starting years and for a simpler choice of auroras.
- **Quiet periods.** In the Oort, Wolf, Spörer, Maunder and Dalton minima the Chinese spots fall to 12% of their usual share of the records and the Western auroras to 23%. Without these periods
  the correlation is only 0.19, which 7 of 44 shifts reach.
- **Years.** Spots and Western auroras each fall in years when carbon-14 (Usoskin et al. 2021) shows a more active Sun. The years with both are no more than good record-keeping explains.
- **Days.** Nine spots have a secure aurora within 15 days, against 6.1 by chance (p 0.17); on a looser list it is 16 against 11.5 (p 0.11). Pairs that entered our data because of the link are left out:
  1128, 1151, 1193, 1590 and 1604. The sample would often miss a link that only doubles the rate.
- **Known before.** Bekli and Chadou (2019) found a correlation of 0.72 between smoothed counts for 800-1500, with both series mostly from East Asia. Willis et al. (2005) listed many of the pairs.
  We add the comparison of separate archives, the correction for lost records and the estimate of chance. A limited SciX search found neither of the last two, so do not call them the first.
- **Could be wrong.** One reader sorted the auroras; a check of 60 rows disagreed on 11. The long test has only 47 steps and five quiet periods.
- **A date that is not a sighting.** Our row of 1370 gave 7 December as the day of a spot. Yau and Stephenson (1988, no. 120) have an edict of that day "because of the frequent black spots". The pair
  with the auroras of November 1370 is therefore dropped here; the report still counts it (10 against 6.2).

### 202. An Ottoman historian describes the supernova of 1572

*Likely. Added 2026-12-24. Searches of SciX, OpenAlex and the web found no mention of it. Turkish theses on the author were not searched in full.*

- **Claim.** Al-Jannabi's *al-Aylam al-zakhir* reports for Jumada II of AH 980 (9 October to about 7 November 1572) a large star near the north point that never vanished from sight and was like Venus in size and light.
- **Evidence.** We read it in photographs of a Köprülü manuscript, with the year named on the same pages. At Istanbul the star of 1572 never set. The author died about 1590.
- **Could be wrong.** The month is a little early: most of it falls before the first sightings in Europe, on 6 November. The text gives no constellation. Peçevi's star of AH 980 may come from the same report.

### 203. Eta Carinae was noticed at Buenos Aires in March 1843

*Strong for the text. Added 2026-12-24. A SciX search for "Senillosa" and an OpenAlex search found nothing on it.*

- **Claim.** Vicente López noticed that "the bright star of Charles's Oak" shone at the first magnitude while he and Felipe Senillosa measured the great comet, from 5 March to 4 April 1843.
- **Evidence.** The Brazilian summary of October 1843 quotes the remark (Revista trimensal 5, p. 408; page image read).
- **Could be wrong.** The star is named by its constellation only. The original newspaper of Buenos Aires has not been found.

### 204. The Korean comet of August 1862 is Swift-Tuttle

*Strong. Added 2026-12-24 (`research/swift_tuttle_1862.py`). The orbit papers of the 1990s were not checked, so do not call it new.*

- **Claim.** The register counted the Korean record under Comet 1862 II. It belongs to Comet 1862 III, Swift-Tuttle.
- **Evidence.** The Ilseongnok gives distances from the pole for 12 nights from 19 August to 17 September. They differ from the orbit by 2.0 degrees on the first night and by less than one degree on the other 11.

### 205. The white star of 27 March 1764 was a meteor

*Strong. Added 2026-12-24. Not searched beyond the lists of Korean guest stars.*

- **Claim.** The star below Xin, which modern lists give as a possible nova, moved.
- **Evidence.** The palace diary for the same night (SJW-F40020250-00200) says that it came out below Xin and went into the eastern horizon, the size of a fist, with a tail of 2 or 3 chi.

### 206. Venus and Jupiter behind five strange stars

*Likely, by calculation. Added 2026-12-24. Not searched for earlier identifications, except as noted.*

- The guest star that put out the Pleiades in Kim Ji-nam's poem was Venus on 3 April 1598; the poem's year is ours. The "gold-and-silver star" of 1780 in Japan was Venus.
- The Zhou Bo star of Yunnan (31 December 1729) was Jupiter, as local officials said at the time. Jupiter rising beside the Hyades may explain the guest star at Edo on 3 September 1668.
- The two morning stars of Zhangzhou were Venus and Jupiter on 1 June 1632, one month later than the gazetteer says.
- **Could be wrong.** The Edo diary names no planet, and its author could not tell what the star was.

### 207. Thirteen Harvard points of SN 1895B are limits, not detections

*Strong, read on the printed page. Added 2026-12-24. We did not check whether later papers noticed it.*

- **Claim.** The modern light curve of Cadonau and Leibundgut takes 13 plates of December 1895 to July 1896 as measurements of the star. The star was not visible on them.
- **Evidence.** Walker (1923, Harvard Annals 84, pp. 194-197) prints these values in italics, and says that italics mean that the nova was not visible and must have been fainter than the value given.
- **Consequence.** The star was fainter than these 13 values. Our light curve now draws them as limits.

### 208. Gemma and Apian did not compare the star of 1572 with Venus

*Strong for the texts read. Added 2026-12-24. Gemma's essay of 1573 and Apian's German letter were not found in the original.*

- **Claim.** Schaefer (1996, Table 6) lists Cornelius Gemma and Philipp Apian as observers who made the star equal to Venus. The accounts that we read do not say so.
- **Evidence.** Gemma first observed it on 26 November and says that it was as large as Arcturus when passers-by pointed it out. Apian noticed it about 10 November without a comparison, and judged it equal to Jupiter or almost brighter in a letter of late December.
- **Could be wrong.** Schaefer does not name the passage, and another text by either of them may exist.

### 209. Names that slipped in the rise of the supernova of 1604

*Strong. Added 2026-12-24. These were mistakes in our own register, checked against Baade (1943, Tables 2 and 4) and the first printings.*

- The value for 11 October belongs to the physician at Cosenza, not to Johannes van Heeck. Baade rejected van Heeck's own estimate, and van Heeck saw the star in Austria, not in Rome.
- The value for 12 October belongs to Helisaeus Röslin at Hagenau, not to Giovanni Magini.
- The half-yellow, half-green orange is Altobelli's comparison, not the physician's.
- Clark and Stephenson (1977) give a Korean magnitude for day 33, which is 10 November. The Seonjo sillok says of that night only that thick cloud hid the star. The value may belong to another night.

### 210. The strange star near the Moon in Vietnam was not the comet of 1683

*Likely, by calculation. Added 2026-12-24. Not searched for earlier discussion.*

- The Vietnamese record of 2 September 1683 was filed under the comet of that year. By the published orbit the comet stood more than 90 degrees from the Moon on that night, so the star is now a separate entry, of uncertain nature.

### 211. The weekday in Yahya of Antioch's report of the supernova of 1006

*Strong, read on the printed page. Added 2026-12-24. Compared only with the papers named here.*

- **Claim.** Yahya's Arabic text dates the first sight to the night of Tuesday, 2 Sha'ban. Neuhäuser et al. (2017a) quote it as "Saturday, 2nd day in Sha'ban" and infer bad weather on 1 May from that. Yahya's text does not support this step.
- **Evidence.** Both printed editions read "Tuesday". "Saturday" stands only in a footnote of the edition in Patrologia Orientalis 23 (p. 475), as the editors' conversion of the date.
- **What stays open.** 2 Sha'ban 396 was about 4 May 1006, a Saturday, so the weekday and the date contradict each other. Ibn al-Jawzi's "Friday, 1 Sha'ban" is not affected.

### 212. The comet of 905 stood near the Pole Star at Kairouan, not in Capricorn

*Strong. Added 2026-12-24. Not searched for others who may have corrected it.*

- **Claim.** Cook (1999, no. 24b) translates Ibn Idhari's place as Capricorn. The same letters spell al-Judayy, the Pole Star.
- **Evidence.** Ibn Idhari adds "on the north side, near Banat Na'sh" (the Bear). That excludes Capricorn, and it agrees with the Chinese path through Wenchang, in the Bear.

### 213. The guest star of December 1421 in Japan was probably Venus

*Likely. Added 2026-12-24. The printed notes to the two diaries were not seen.*

- **Evidence.** In the same lunar month the abbot Mansai began a rite because Venus had trespassed against the star Ku. By calculation Venus passed 1.1 degrees from Mu Capricorni on 31 December 1421.
- **Could be wrong.** Prince Sadafusa wrote of the guest star four days before that approach, and the day number in Mansai's entry is worn. The two may mean different things.

### 214. A star measured on 23 December 1851 is Variable B in the Triangulum Galaxy

*Known: Harrington (2026) makes both matches from the same table, with the same date. Added 2026-12-24, marked known 2026-12-25 after we read the full paper.*

- **What our check adds.** Harrington compares Stoney's angles and distances star by star with modern ones, in table 1. We fitted the whole plan at once: with one place, scale and rotation, 19 of 21 stars lie within 15 arcseconds of a star in Gaia DR3 brighter than magnitude 17.5. If the plan is turned to other angles, 9 to 11 do.
- **Result.** The star φ lies 6 arcseconds from Variable B and the star α′ 18 arcseconds from Variable 83.
- **Could be wrong.** The error of 18 arcseconds is larger than for all of the brighter stars on the plan. Code: `research/m33_1851.py`.

### 215. The Harvard star of 1873 (NSV 837) may never have existed

*Open. Added 2026-12-24. Zinner suspected an error in 1936, and thought of a nova in 1939.*

- **Against the star.** The printed journal of the zones lists it under BD +51 582, an ordinary star of the same brightness about 100 arcseconds away, and records no second star.
- **For the star.** The measures of 16 and 18 December agree within about one arcsecond, and Harvard measured BD +51 582 at its right place on 10 December 1883.

### 216. The pillar of light in Virgo was probably the comet of September 1034

*Likely. Added 2026-12-24. The catalogs of Kronk and Dall'Olmo have not been checked for the same proposal.*

- **Claim.** Bar Hebraeus puts the pillar in February, but it fits the comet that China, Korea, Japan and Byzantium record from September.
- **Evidence.** The falling star that he reports some days later is dated to October 1034 by Ibn al-Jawzi, who tells it with the same saying. The Moon was new on 15 September and full on 30 September, and the Songshi puts the comet beside Virgo from 20 September for 12 days. Skylitzes tells an earthquake and a pillar of fire in September in the same order. Code: `research/calendar_checks.py`.
- **Could be wrong.** "From the evening until the morning" fits Virgo in February, not in September.

### 217. The long object in the west of AH 237 was probably the comet of March 852, and the meteor of Ascalon a fire

*Likely. Added 2026-12-24. Arabic texts read in digital editions, not on the page.*

- **The long object.** Ibn al-Jawzi reports it after the evening prayer, in the year from 5 July 851 to 22 June 852. Japan and Iran record the comet in the west at dusk in that year. He says that it did not have the light of a white star; Cook's translation says the opposite.
- **The meteor.** Five older histories report only a fire that burned houses and threshing floors around Ascalon. The list of 1735 probably misread it.

### 218. The "star like a fire" of 7 February 1521 was a fireball

*Strong. Added 2026-12-24. Not searched for others who may have said so.*

- **Evidence.** The Veritable Records add the hour, the place (Taiping on the Yangtze) and the end: it turned white, bent and dispersed after a good while. That is a meteor's trail in the wind, not a comet, a nova or an aurora.

### 219. The red star of 22 May 1621 was seen for many days, as Mars would be

*Strong; a second text for no. 141. Added 2026-12-24.*

- **Evidence.** The Veritable Records say that the red star had been in the east at dusk for many days and that a censor complained about it. The date is that of the complaint. Mars had been opposite the Sun about 5 May.

### 220. The guest star of 662 in Korea belongs to a legend

*Strong. Added 2026-12-24.*

- **Evidence.** The histories tell it in the founding story of Tamna (Jeju), as a look back under the year in which Tamna submitted to Silla. No text dates the star. It should not stand among the nova candidates.

### 221. Newspaper readers at Shanghai measured the comets of 1881 and 1882 to about half a degree

*Strong. Added 2026-12-24. Chen and Lü (2022, doi:10.1177/00218286211070275) discuss three of the letters of 1881 for what they say about astrology, but neither print nor test the measurements.*

- **Evidence.** The Shenbao printed 26 distances from bright stars and the Moon, by Wei Jianren and Dong Zishan. Against the orbits of JPL Horizons the largest error is 1.3 degrees in 1881 and 1.8 degrees in 1882, and 24 of 26 are within one degree. Code: `research/shenbao_comets.py`.

### 222. Two dates in the records of tailed stars: 29 June 925 and Nawasard 1618

*Strong. Added 2026-12-24.*

- **925.** Eutychius gives sunset on Wednesday, 5 Rabi' II of AH 313, which is 29 June. Cook's 1 July was a Friday.
- **1618.** Arakel's month Nawasard of 1068 ran from 28 October to 26 November 1618 in the old Armenian year of 365 days. That fits the comets of November; the translator's note puts it in August and September. Code: `research/calendar_checks.py`.

### 223. The bright star over Vietnam in spring 1651 was written down as a broom star

*Strong for the word. Added 2026-12-24.*

- The woodblock print of the Toan thu (book 18, leaf 41, read on the page image) has 彗星, "broom star". The modern text on Wikisource has 著, "conspicuous", which led us to propose Venus (question 141). Ho Peng Yoke (1964) already read a comet.
- Venus did stand in the east before dawn, so a mistake by the observers cannot be excluded.

### 224. Day names in the Vietnamese annals fix the dates of nine comet records

*Strong for the days, fair for what follows from them. Added 2026-12-24.*

- **1884.** The Dai Nam thuc luc puts a dim comet below the lunar mansion Bi in the southwest on 25 January. Comet Pons-Brooks stood there that evening. Okazaki's list of 2023 does not have this record.
- **1701.** The day jiayin, given without a month, is 31 October: the comet of 1701 then stood between Yi and Zhen, as the annals say.
- **1723.** The comet crossed the mansion Nü between 16 and 25 October, the two days of the record.
- **1882-83.** The comet stood 8 degrees from Sirius on 3 February 1883. The end of the record is therefore 29 January to 7 February, not 9 to 18 January as in Okazaki.
- **1885.** The comet of 25 December was not Barnard's, as Okazaki has it, nor Fabry's or Brooks's: none stood in the southeast before dawn. Venus was 46 degrees from the Sun, as the same entry says, so the day is right.
- **1681.** The broom star at Zhen on 18 April was not the great comet of 1680, which was then near the border of Perseus and Auriga.
- **1680-81.** The entry for the great comet has lost its month: the comet was in the west on 4 January 1681, not on 5 November 1680.
- The texts were read in transcription, not on the page. No search in the literature was made for each day. Code: `research/vietnam_comets.py`.

### 225. The star that pierced the Moon in July 1580 was Saturn

*Strong. Added 2026-12-24.*

- A chronicle of the Tsugaru domain reports a star piercing the Moon on 26 July 1580, "not seen in this land". The Moon's center passed 0.08 degrees from Saturn at Kyoto at about 8:40 p.m., and 0.11 degrees at Hirosaki. The Moon's radius was 0.28 degrees.
- For three guest stars at the Moon the nearest planet was off: Mars in 154 (a week earlier), Jupiter in 299 (3 degrees, on 15 October) and Jupiter in 642 (4 degrees, two evenings earlier). None is solved. Code: `research/moon_meetings.py`.

### 226. A pillar of fire in a Hebrew list may be the comet of 418

*A possibility. Added 2026-12-24.*

- A list of the heads of the Babylonian academies (Neubauer 1895, p. 246) reports that "the dragon swallowed the Sun" and stars were seen by day under Seleucid 730, and a pillar of fire for thirty days under 735. The eclipse of 19 July 418 covered 96% of the Sun's diameter at Sura. Western writers join the comet of 418 to the same eclipse, and Italian annals also give it 30 days.
- **Against it:** the list puts five years between the two, its years are out of order there, and another version puts the pillar in the 4th century.
- We found nobody who makes the link, but Kronk's entry for 418 has not been read. Do not call it new.

### 227. The long light that Kim An-guk remembered was that of January 1529, not 1528

*Strong. First entered on 2026-12-24 under 1528, and corrected the same day. Not found in SciX; Kronk's Cometography for 1528 and 1529 is not read, so do not call it new.*

- A poem by Kim An-guk of 29 December 1532 (*Mojae jip* 6) recalls a "changgeng star" in the southwest across the lodges from Lou to Shen, in the 12th month of 1527 and into the next month, and rites at the Chinese court.
- Chinese texts put the same light in the same stars a year later. Xu Xian: 26 January 1529, from Kui and Lou to Zi and Shen, ending at the Milky Way. Liao Daonan: at the full Moon, 24 January, from the southwest to the northwest. Mingshi 30 has a white vapor that day.
- The Ming shilu has the rites: on 1 March 1529 the emperor speaks of "a long star of several zhang in the last month of winter". It has no such light in the winter of 1527-28 (a word search).
- Mingshi 27 puts the star on the first day of spring of the *first* month. The first day of spring was 26 January, still in the 12th month. Our old date, 9 February, was New Year's Day.
- **What it was:** probably a comet's tail, some 55 to 60 degrees long. The zodiacal light lies along the same stars, but the full Moon was up on 24 January (`research/long_star_1529.py`). No text describes a head or a motion.
- **Sicily:** the comet of Noto under January 1528 may be this one with a slipped year (no. 280). Not shown.

### 228. Two more Korean records for the Sun: the aurora of 8 March 1582 and spots on 28 May 1604

*Firm as records. Added 2026-12-24.*

- Kwon Mun-hae (*Choganjip* 4) describes a red sky with upright red and white rays from nightfall to dawn on the 14th day of the 2nd month of 1582, which is 8 March, the night of the great storm seen in Europe and Japan. It moved from the northwest through the whole sky to the south.
- Jo Ik's diary (*Gongsan ilgi*) reports several spots like hen's eggs on the last day of the 4th month of 1604 (28 May), five months before the spot of 24 October. Neither is in Yau's or in Yau and Stephenson's list.
- We have not checked whether later papers on the storm of 1582 use Kwon's note.

### 229. The six-month star of "1016" in the Rawd al-qirtas is the supernova of 1006

*Firm for two manuscripts. Added 2026-12-24. A check of a point that Goldstein (1965) and Vaquero et al. (2000) discuss, not a discovery.*

- Some copies put the star in AH 406. In Tornberg's edition (1843, p. 99, note 4) manuscripts c and f say, in the sentence that gives the six months, that it began "at the start of Sha'ban of the said year ninety-six": about 3 May 1006.
- The four locks and the eastern horizon belong to the star of AH 394, the comet of December 1003.
- With the Japanese witness gone too (no. 129), the Chinese report of 15 May 1016 stands alone.
- **Could be wrong.** Tornberg does not give every variant, and the manuscripts themselves were not seen.

### 230. The "great new star" of September 1578 was probably Mars

*Likely. Added 2026-12-24. Not found in SciX. Thoren's life of Tycho is not checked.*

- Frederik II asked Tycho on 21 September 1578 about a great new star that the common people had seen (Danske Magazin 2, p. 204), and guessed at a planet himself.
- Mars was opposite the Sun on 24-25 September, at magnitude -2.7, and rose half an hour after sunset. Venus and Jupiter set within an hour of the Sun (`research/mars_1578.py`).
- **Could be wrong.** The letter gives no place, color or hour.

### 231. The third comet of October 1607 in Transylvania was probably Venus

*Suggestive. Added 2026-12-24. Not searched in SciX.*

- A chronicle has a third comet from about 21 October for three weeks, far brighter than the first two, which are Halley's comet. Venus was the evening star at -4.7 to -4.9, and set nearly two hours after the Sun (`research/venus_1607.py`).
- **Could be wrong.** Venus did not vanish about 11 November. Another chronicle puts a comet in the south on 24 October, which would suit Jupiter as well.

### 232. Argelander's steps give nine magnitudes for Nova Ophiuchi 1848

*Firm for May and June 1848, probable from October on. Added 2026-12-24. 28 papers on the star in SciX; no abstract mentions such a reduction.*

- With modern magnitudes for 20 Ophiuchi, HD 155078 and HD 153021, the steps give V 4.9 (7-11 May), 5.6 (21-23 May) and 6.0 (4 June), each to 0.15-0.2 (`research/nova_oph_1848.py`).
- From October 1848 to April 1849 the star fell from about 7.7 to 8.8. This rests on two comparison stars that we identified from rounded places. If a fainter pair is meant, these six points are 2 magnitudes too bright.

### 233. Three of four Korean guest stars beside the Moon or Venus were Saturn

*Likely. Added 2026-12-24. The match of 1163 is known (Guo et al. 2026); the set as a whole was not searched for.*

- **Claim.** Before 1600 four dated Korean records say that a guest star trespassed against the Moon or Venus: January 868, 10 August 1163, 3 May 1356
  and 5 January 1399. In all but that of 1356 the star was Saturn, which the record did not recognize.
- **Evidence.** Saturn stood 1.0°, 0.6° and 0.9° from the place. We ran the same test on 600 other months at the same age of the Moon, or on 120 other
  Januaries for Venus. Within 3°, 0.37 matches are expected by chance, and three or more come up about once in 500 trials.
- **Could be wrong.** The set is small, and each match was known before we made the test.
- **Consequence.** A Korean guest star "against the Moon" is a poor candidate for a supernova or nova until the planets are checked. This bears on 1163, for
  which an earlier outburst at the place of Kepler's supernova and the remnant G4.8+6.2 have been proposed.
- **Also.** The guest star of 1437 has no planet within 25°, so it stays a nova candidate.
- **Register and code.** 868 Jan; 1163 Aug 10; 1399 Jan 5. `research/korean_guest_stars.py`. See nos. 11 and 179.

### 234. The great star in Cancer of the Bustan al-jami' was Halley's comet of 1066

*Likely. Added 2026-12-24. No study of the notice found in SciX.*

- **Claim.** The Syrian chronicle (about 1196) reports under AH 457 (1064-65) a great star in Cancer with a lock of hair behind it and in front of it. It was
  Halley's comet, under a year one too early.
- **Evidence.** By our calculation the comet was in the sign of Cancer on the evenings of about 25 to 27 April 1066, days after it was nearest to the Earth. The next
  entry, AH 458, reports a conjunction in Virgo; Jupiter and Saturn met there in September 1067, in AH 459. So the chronicle is a year early at this point.
- **Also.** Its star with a lock under AH 328 is probably the comet of autumn 941, because the deaths in that entry belong to AH 330 and 331. It tells the comet of
  1106 twice, under AH 497 and 499, as we had concluded for the row of 1104.
- **More of the same.** Ten conjunctions in the book, set against the true meetings of Jupiter and Saturn, show its years off by one to six, in both directions. Its comets under AH 297,
  55 and 365 are probably those of 912 (Halley), 676 and 975.
- **Could be wrong.** The conjunction does not name its planets, and two elements of our orbit are interpolated.
- **Register and code.** 676 Sep 4; 912 May 15; 941 Aug-Sep; 975 Aug 3; 1066 Apr 2; 1104; 1145 Apr 15. `research/halley_1066.py`.

### 235. The tailed star over Egypt "in 1053" is probably the comet of 1056

*Suggestive. Added 2026-12-24. Not searched.*

- **Claim.** Mukhtar Pasha's table of dates (1893, p. 223) puts a star with a long tail over Egypt from the 12th to the 15th of Jumada II AH 445 (autumn 1053). It is the
  comet of AH 448 under the wrong year.
- **Evidence.** Ibn al-Jawzi's comet of 1056 began in the second ten days of the same month, ended in the middle of the next, and is said to have been seen in Egypt. The table
  has no comet under AH 448, and we know no other report for autumn 1053.
- **Could be wrong.** The table names no source, and a comet seen for four days in 1053 is possible.
- **Consequence.** It is no witness to the supernova of 1054.
- **Register.** 1056 Aug-Sep.

### 236. A Dutch chronicle may confirm the Vietnamese comet of 18 April 1681

*Suggestive. Added 2026-12-24. No other report found in Pingré, SciX or about 290 Dutch and German texts.*

- **Claim.** The Toan thu's broom star at Zhen on 18 April 1681, which nobody else was known to report, may be the comet seen at Hoorn in Holland on 21 April.
- **Evidence.** The chronicle of Hoorn (1706, p. 249) says that a comet was seen again on 9 March and 21 April, "which some thought to be the same and some another". The great comet
  of 1680 was then of about magnitude 11 by a simple brightness law. Zhen stood 16° to 22° high at Hoorn that evening.
- **Could be wrong.** Hoorn gives no place in the sky. Venus was brilliant in the evening, with Jupiter beside it, and may have been taken for a comet.
- **Register.** 1681 Mar-Apr.

### 237. A diary of November 1572 in Seoul may mention Tycho's supernova

*Suggestive. Added 2026-12-24. No study found in SciX; Korean papers not searched.*

- **Claim.** On 25 November 1572 Yu Hui-chun wrote in the diary Miam ilgi that "changes in the stars have been many of late". The guest star, which Yi I puts in the same lunar
  month without a day, is probably meant.
- **Evidence.** The remark stands alone at the end of the day (vol. 3, p. 284, read on the page). In the next days the diary has officials and the king speaking of omens that come one
  upon another.
- **Could be wrong.** The diary names no guest star and no place, and "many" suggests more than one sign.
- **Register.** 1572 Nov 8.

### 238. The court gazette carried the Korean report of Kepler's supernova of 16 November 1604

*Strong. Added 2026-12-24. No study found in SciX; Korean papers not searched.*

- **Claim.** What Jo Ik, in exile at Gongju, copied from the gazette on 25 November 1604 is the observatory's report of the night of 16 November.
- **Evidence.** Jo Ik dates the report to the 25th of the month before. The annals for that day (intercalary 9th month, day renyin) have the same words: above Tianjiang, smaller than Jupiter,
  yellow-red, flickering, with Venus seen by day. Jupiter was at -1.9, which agrees with the estimate of -1.35 for that night in Clark & Stephenson (1977).
- **Consequence.** The observatory's reports on the star left the capital within nine days. It also shows that the name Tiangang in the diary is a slip for Tianjiang.
- **Register.** 1604 Oct 10.

### 239. Kepler's supernova did not fade to the brightness of Mars in November 1604: it stood low in the dusk

*Likely. Added 2026-12-24. The texts are in Park, Jeon & An (2022). We did not check whether Clark & Stephenson (1977) or Schaefer (1996) allow for the air at Seoul.*

- **Claim.** The Korean reports seem to drop from "as large as Jupiter" (13 November) to "smaller than Mars" (24 November), almost three magnitudes in 11 days. Most of that is the air.
- **Evidence.** When the Sun was 7 to 9 degrees down on 20 November, the star was 5 to 7 degrees high at Seoul and Mars 23 to 24. A star that looked equal to Mars (0.9) was then really at -0.2 to -2.1.
  On 14-16 November it stood 4 to 5 degrees lower than Jupiter, which is worth 0.3 to 1 magnitude.
- **Consequence.** The values of -1.7 and -1.35 for 14 and 16 November may be about half a magnitude too faint. We plot no point for the comparisons with Mars.
- **Could be wrong.** The haze of those evenings is unknown, and the observers may have made some allowance themselves.
- **Register and code.** 1604 Oct 10; `research/korea_1604.py`.

### 240. The faint ends of Nova Cygni 1876 and Nova Aurigae 1892 agree once their comparison stars have modern magnitudes

*Likely. Added 2026-12-24. We did not search for a modern reduction of these tables.*

- **Claim.** Observers of both novae printed magnitudes that differ by one to two at the same time. The difference is one of scale, not of the star.
- **Evidence, 1876.** For August and October 1878 Dun Echt printed 10.8 and Athens 12.5. With the modern brightness of their comparison stars the values are 12.4 and 12.6. We found 42 of 45 numbered stars of Dun Echt in Gaia, with a median miss of about 2".
  The nova then fades from 11.5 (June 1878) to 14.55 (March 1882), and stays between 14.4 and 15.6 in 1885-86.
- **Evidence, 1892.** On 31 March Burnham (Lick) and Newall (Cambridge) both come to 13.15. On 18 April Burnham gives 15.4 and three other observers at Lick 15.3; Newall did not see it on the 19th, when he saw a star of 15.05. The last sightings, on 26 April, are at 16.0 and 16.3.
- **Could be wrong.** The nova shone in a few bright lines by then, which adds perhaps 0.3. On 7 April Burnham and the three others differ by 0.5. The Scarborough values of May and July 1886 rest on Lohse's own scale.
- **Register and code.** 1876 Nov 24, 1892 Feb 1; `research/dunecht_1882.py`, `research/nova_aurigae_1892.py`.

### 241. Two "stars" that went through the Moon, in 1437 and 1744, were Jupiter

*Firm for 1744, likely for 1437. Added 2026-12-24. Not searched for in Japanese literature.*

- **Claim.** The star that the Ryukyu annals send into the Moon on 24 April 1744, and the one that Prince Sadafusa saw go through it near Kyoto on 18 May 1437, were both Jupiter.
- **Evidence.** A Japanese list copied by Ota Nanpo names Jupiter for the same night of 1744. By our calculation it was hidden at Naha from 22:10 to 23:10. For 1437 the Ming annals have the Moon close to Jupiter that night, and we find it 0.29 degrees from the Moon's center at 20:00, where the Moon's radius is 0.28.
- **The rest of Ota Nanpo's list (1559-1795).** Five more meetings with the Moon are right by our calculation: Antares on 27 August 1637 (0.26 degrees from the center against a radius of 0.25, a graze), Venus and Aldebaran on 3 and 9 February 1737, Jupiter on 5 July 1770 and 27 August 1795.
  The "Jupiter" of 17 December 1739 was Saturn. Entries of 1559, 1687 and 1736 fit nothing.
- **Could be wrong.** In 1437 Jupiter grazed the edge at most, while the diary has it pass through the Moon.
- **Register and code.** 1744 Apr 24 (was "uncertain"), 1437 May 18, 1637 Aug 27, 1737 Feb 3 and 9, 1739 Dec 17, 1770 Jul 5, 1795 Aug 27 (new); `research/jupiter_moon.py`, `research/moon_hides.py`.

### 242. Mulerius saw P Cygni fading by December 1618, and writers disagreed about when it vanished

*Likely; the fading itself was known. Added 2026-12-24, corrected 2026-12-25. We first wrote that Mulerius dates the first fading. De Groot, Sterken & van Genderen (2001), after Müller & Hartwig (1920), already have the star near magnitude 4 in about 1609 and near 5 to 5.5 in 1613-1617.*

- **Claim.** Nicolaus Mulerius of Groningen wrote in a tract on the comet of 1618 that the new star "by the Swan's breast" had stood for 18 years and had "little by little" grown less. We found no paper that cites this for P Cygni.
- **When it vanished.** Schickard at Tübingen lost it in the winter of 1622-23, and Chiaramonti at Cesena could not find it in 1623, even with a telescope. Froidmont at Louvain wrote in about 1626 that it could still be seen. A star near the limit of the eye would give such a split.
- **Known before.** Riccioli (1651) already set Liceti, Chiaramonti, Gloriosi and Argoli side by side. Froidmont is not in Riccioli's passage nor in the table of 2001.
- **Evidence.** All passages were read on page images; Mulerius is at p. 24 of the tract, which Reitsma quotes in *Album der Natuur* 1858, p. 183. The tract puts the star "in the Milky Way".
- **Could be wrong.** Mulerius gives no magnitude. Froidmont mentions the star in passing, and "26 years" may be a sum. Chiaramonti wanted the star gone. Zsoldos (2010, 2020) and Meskens (2020) name P Cygni but quote none of these four on it. Müller & Hartwig (1920, pp. 444-446, read 2026-12-25) do not name Mulerius or Froidmont. By their account Schickard's pupils still saw the star by eye in the spring of 1623, and Schiller believed that it was there in August 1626, which fits a star at the limit of sight.
- **Register.** 1600 Aug 18, 1655.

### 243. The Japanese comet of 17 February 1029 is not the comet of 1033

*Likely. Added 2026-12-25. Ho (1962) lists the two apart; Hasegawa (1980) merges them.*

- **Claim.** Hasegawa takes the record of 1029 as the comet of March 1033 under a wrong year. They were probably two comets.
- **Evidence.** One court list, the *Shodō kanmon*, gives both, with different lengths and events of 1029 to 1031 between them (read on the page). The day name jihai, in the list itself, fits 6 March 1033.
- **Could be wrong.** All the texts are later lists. The two entries are alike in month, day (2/2 and 2/3) and length. The day name xinyou fits 17 February 1029, but only the *Dainihonshi* gives it, and its editors may have computed it (see test 187).
- **Possible second witness.** A comet reported at Mosul in AH 420 (January 1029 to January 1030).
- **Register.** 1029 Feb 17 (new), 1033 Mar 5.

### 244. Strom's daytime comets beside the Sun in Chinese annals are more likely Venus

*Likely for five of them. Added 2026-12-25. 23 papers in SciX cite Strom (2002). Five of them mention Venus. Strom (2008) does not mean this; the review of Jones et al. (2018) and the other three are not checked.*

- **Claim.** Strom (2002) takes about a dozen stars "in the Sun" or "at the Sun's side", from 15 CE to 1865, for Kreutz comets. Strom sets Venus aside because it was never within 25 degrees of the Sun on those days. That is where it is easiest to see by day.
- **Evidence.** Six records have an exact day. On five of them (1625, 1630, 1665, 1839, 1865) Venus passes the test of finding 53: at least 25 degrees from the Sun and at -4.15 or brighter. That holds on 31% of days, so five or more of six is a 1.3% chance. It also holds through the whole month of 1564.
- **The words.** *Ri zhong* can mean "in the Sun" or "at midday". The gazetteer that we read for 1630 has a star at midday.
- **Could be wrong.** The numbers are small. We have not seen the Chinese text of the other records. "At the Sun's side" is odd for 44 degrees, and 1647 fails the test at -4.0.
- **Register and code.** 1539, 1564, 1625, 1630, 1647, 1665, 1839, 1865; `research/strom_venus.py`.

### 245. The noon star at the birth of Charles II, claimed as the supernova of Cassiopeia A, was Venus

*Strong. The answer is old: the astrologer Lilly gave it, and Christie (1883) agreed. The poems of 1630 as evidence against the supernova are not in the papers we found in SciX. Added 2026-12-25.*

- **Evidence.** *Britanniae natalis*, printed at Oxford in 1630, has several poems on the star, and two give its name: "Emicuit medio Lucifer ille die" (D. Seys) and "En Venus ipsa tibi toto famulatur olympo ... ecce diei emicuit medio" (H. Pelham), read on the page images. Venus was at -4.71, 39 degrees west of the Sun, and 50 degrees high near its highest point at about ten.
- **Why it matters.** Lunn and Rakoczy (2011, 2012) take the star for the supernova of Cassiopeia A. Soria et al. (2013) reject that from the motion of the remnant, but leave a comet open and do not mention Venus.
- **Could be wrong.** Venus is also a goddess of births, and other poems speak of a "new star". Lunn and Rakoczy quote a poem that names Cassiopeia, which we have not found.
- **Register and code.** 1630 Jun 8 (new); `research/strom_venus.py`.

### 246. Most unexplained dim or colored Suns in the register are not volcanic, and neither are the blue Suns of 1095 and 1270

*That few of them follow a large eruption: strong. That 1095 and 1270 were smoke: likely. Added 2026-12-25. Bauch (2023) already notes that the ice dates do not fit the blue Sun of 1465. We found no such test of a whole list in SciX, but Stothers & Rampino (1983) compared dry fogs with Greenland ice. Their fogs of 44 BCE, 536 and 626 are among our known cases; they add 217 BCE, 1258 and a fog after 469.*

- **The test.** We took the 48 rows from 200 BCE to 1883 in which the Sun itself was dim, blue or blood-red, and the eruptions of HolVol 1.1 (Sigl & Toohey 2024). A match is an eruption from two years before to one year after. The rule was fixed before the matches were run.
- **It finds the known ones.** Of 12 Suns that studies already tie to eruptions, 10 match an eruption of 5 Tg of sulfur or more, against 1.0 by chance. (1256 matches Samalas by accident: its smoke came from Medina.) Some of these eruptions were dated with the help of the same texts.
- **It finds nothing in the rest.** Of 36 others, 5 match at 1 Tg (10.9 by chance) and 2 match at 5 Tg (3.4 by chance): 306, near an eruption of 304, and 682. At most 8% of them can follow a large eruption (95% limit). The five that lasted a week or more match none.
- **Blue Suns.** Near 1095 the ice has only 0.2 Tg, in the far south. Near 1270 it has 3.2 Tg about 1269, but in Antarctica alone. Near 1465 it has 0.6 Tg about 1463; the great eruption is dated to about 1458.
- **Could be wrong.** Setting the known cases aside lowers the count for the rest; all 48 together give 15 matches at 1 Tg against 14.1 by chance. The ice dates are good to one to three years. A small eruption nearby can cloud the Sun and leave little in polar ice. The list covers only the texts that we searched.
- **The other way round.** Of 54 eruptions of 5 Tg or more in the tropics or the north, only 11 have a dim Sun in the register.
- **Register and code.** 1095 Apr 11-12, 1270 May 17-20, 1465 Sep 13-15; `research/dim_suns.py`.

### 247. Korea saw red Suns without light in the springs of 1109-1111, where the study of the 1108 eruption found none

*That the records exist and are missing from that study: strong. That the haze was volcanic: open. Added 2026-12-25. Guillet et al. (2020) and (2023) read; the 2025 paper on 1171 by the same group not read.*

- **The records.** Goryeosa 47 has a red Sun without light on 6 May 1109, one the color of blood on 7 April 1110, and a red one on 1 May 1111. Guillet et al. (2020) tie the dark lunar eclipse of 5 May 1110 to eruptions of 1108-1110 and
  write that no dimming of the Sun could be found for these years. The second Korean Sun is four weeks before that eclipse.
- **Kyoto saw nothing (checked 2026-12-25).** The diary of the regent Fujiwara no Tadazane (Denryaku, in Dai Nihon shiryo 3-10 and 3-11) has only "clear" on all three days: 6 May 1109, 7 April 1110 and 1 May 1111. The Chuyuki has nothing on
  the last day either, and is not extant in print for the first two. A veil high in the air should have reached Japan, so this leans toward local haze. It is weak: "clear" is the word on about four days in five there, the diary even uses it on a day
  of rain, and a diarist need not remark on a dull Sun. Dai Nihon shiryo prints extracts, and we read its machine text.
- **No dust report either.** The Goryeosa lists dust falls and yellow fog in its chapter 55, and has none within 10 days before or after the three Suns. That is usual: only 3 of its 23 dated dim Suns have one. The Songshi (annals 20, omens 61-67, and
  the Sun in 52) has no dust and no dim Sun in 1109-1111.
- **A second case.** The same treatise has a Sun "blue, without light" on 18 March 1258 and a blood-red one on 22 April, the spring after Samalas. The Mingshi has a Sun "blue, without light" on 7 March 1641, two months after Mount Parker.
- **The fair test finds no link.** Two Chinese encyclopedias and the Goryeosa list strange Suns in every year, so they cannot favor years of eruptions. 11 of 92 years in China (400-1644) match an eruption of 5 Tg, against 8.6 by chance, and 3 of 19 in Korea
  (1105-1392), against 2.3. After 1171, 1191, 1276, 1286 and 1345 neither list has one. Most of these Suns fall in spring, the season of desert dust.
- **What stands out, seen afterwards.** 1109-1111 is the only run of three years in the Korean list (0.08 expected if years are independent, but the springs of 1124, 1126 and 1128 show that dusty years cluster). Of the four blue Suns in the lists (604, 1258,
  1522, 1641), two follow a great eruption; by chance two or more would have odds of 5%. These are descriptions, not tests.
- **The eruption of 1458 left no trace in Seoul.** The Joseon annals of 1418-1450, 1455-1468 and 1506-1544 call the Sun dim or discolored in fewer than a dozen entries, and in none from 1451 to 1465. For 1600 and 1601, after Huaynaputina, they have one red Sun in the hour of sunrise (12th day of the 4th month of 1601).
- **Long spells with no eruption.** 1468 (spring to summer), 1505 (three weeks) and 1155 (17 days) in China, 1252 in England and 1441 in Bohemia (15 and 10 days) have no great eruption near them in the ice. Smoke or dust is likelier.
- **A copying error.** The Wenxian tongkao has a pale Sun of 18 days in the 10th month of 512. The Weishu, its source, has eight days in the 2nd month.
- **A near coincidence.** The Goryeosa has a red Sun without light on 22 April 1217, five days before the blood-red Sun of Worcester. The ice has no large eruption near 1217.
- **Register and code.** 18 rows added, 512 to 1808 (1808: Caldas at Bogotá, from Guevara-Murua et al. 2014); `research/strange_suns.py`.

### 248. Halley's returns before about 1200 BCE cannot be dated to the year from its later orbit

*That small changes grow to years: likely. The exact widths: rough. Added 2026-12-25. That Halley's orbit is chaotic is known (Muñoz-Gutiérrez et al. 2015; Boekholt et al. 2016). We did not find ranges for the single ancient returns, but searched only by title.*

- **The question.** Yeomans & Kiang (1981) allow about a month for their dates back to 1404 BCE. The jets of a comet push a little differently at each passage. How far off can the dates be?
- **The test.** We integrated 64 copies of each comet back from its earliest identified return, with a random change of 1/a at each passage (3e-7 per AU, a size at which Halley's returns of 837-1910 still fit to within days).
- **Halley.** The spread is days to 615 BCE, half a year by 836 BCE, 1.5 years by 1129 BCE, 4 years by 1198 BCE and 11 years by 1404 BCE (one standard deviation). The unchanged copy stays within three months of the published dates.
- **The others.** Swift-Tuttle: under a year to 1366 BCE, then 2 years. Tempel-Tuttle and Pons-Brooks: days. Ikeya-Zhang: 2.5 years for 459, as Hasegawa & Nakano (2003) allow, but about 45 years for 77.
- **Could be wrong.** The size of the change is our choice. The planets follow approximate positions, and the unchanged copy of Swift-Tuttle drifts from JPL's dates by up to ten years, so its range may be too narrow. A few of Halley's copies were lost at 1404 BCE.
- **Code.** `research/return_spread.py`, `data/return_spread.json`.

### 249. The long-tailed star of al-Andalus, listed under 1203, was the great comet of 1106

*Strong. Not searched. Added 2026-12-26.*

- **Evidence.** The star comes from Ibn 'Idhari's history of the Almoravids, which reports a star with a long lock of hair, seen for about three months. The printed text puts it under AH 499 (13 September 1105 to 1 September 1106).
  Al-Trabulsy (1993) read the year as AH 599 and listed a comet of 1202 or 1203. The comet of February 1106 was seen across Asia and Europe.
- **Register.** The entry of 1203 is merged into 1106 Feb 10.

### 250. China and the Rhineland probably saw the same aurora on 23 September 1088

*Likely. Not searched. Added 2026-12-26.*

- **Evidence.** The Songshi reports a red vapor in the north with white bands on the night of 23 September 1088. The annals of Brauweiler, near Cologne, report a sky blazing with flames on the night of Sunday, 23 September, but under 1087.
  That day was a Thursday in 1087. It was a Saturday in 1088, so its night led into Sunday. The annals put the death of King Hermann in the same week, and he died on 28 September 1088.
- **Could be wrong.** Dall'Olmo (1979) keeps the year, trusts the weekday and dates the display to 26 September 1087.
- **Register.** The entry of 1087 is merged into 1088 Sep 23.

### 251. The red western horizon at Seoul on 3 March 1535 was a meteor

*Strong. Not searched. Added 2026-12-26.*

- **Evidence.** Yau (1988, App. V no. 481) lists a red glow on the western horizon. The annals of King Jungjong say that a meteor came out of the stars of Sidu and entered the western horizon, and that its color was red.
- **Register.** 1535 Mar 3 is now a meteor.

### 252. Two red displays over Korea in 1601 are missing from the aurora catalog of Yau

*That the records exist: strong. That they are auroras: likely. Added 2026-12-26.*

- **Evidence.** The annals of King Seonjo copy two reports from the provinces some weeks after the event. At Geumgu a red vapor spread from the east to all sides on 6 March. At Seongju red vapors with a white band above them stood on the horizon from dusk to midnight on 30 November.
- **Could be wrong.** Light from distant fires can look the same, and we found the two while looking for others, not in a full search of the annals.
- **Register.** 1601 Mar 6 and 1601 Nov 30 (both new).

### 253. Some Korean auroras in Yau's catalog have another date or direction in the annals

*Strong: read in the annals, day by day. Added 2026-12-26.*

- **Dates.** The fire-like vapors listed under 12 April 1520, 10 August 1566, 3 November 1566, 12 July 1624 and 13 July 1624 stand in the annals under 13 April 1520, 11 July 1566, 9 December 1566, 11 July 1624 and 12 July 1624.
- **Directions.** Page pictures confirm other directions than the catalog for 1517 Mar 19, 1523 Nov 9, 1525 Mar 18, 1529 Mar 8, 1526 Apr 8 and 1526 May 6, among others. The glow of 1523 stood in the west, not on all four sides: the characters for "west" and "four" look alike.
- **Not found.** We did not find the entries of 1591 Aug-Sep, 1597 Feb 5, 1599 Mar 23, 1623 Mar 28, 1628 Apr 4, 1629 Sep 4, 1633 Feb 9 and 1635 Dec 15 in the annals.
- **Register.** The rows named here.

### 254. A display of bright pillars near al-Sinn on the Tigris on 15 September 958

*That the record exists: strong. That it is an aurora: likely. Not searched. Added 2026-12-26.*

- **Evidence.** Sibt ibn al-Jawzi copies a writer named Thabit, who saw great bright pillars with a strong redness between them in the east and north, when two nights were left of Jumada II, AH 347. None of the catalogs of Arabic auroras that we read lists it.
- **Register.** 958 Sep 15 (new).

### 255. The "sunspot" of 2 July 1643 in Korea was a black vapor in the Moon

*Strong. Not searched. Added 2026-12-26.*

- **Evidence.** Yau & Stephenson (1988, no. 181) cite the Injo sillok for "Within the Sun there was a black vapour shaped like a flying bird". The page of the Taebaeksan copy, which we read in its picture, has the character for the Moon,
  and so does the transcription of the National Institute of Korean History. The Moon was just past full, and the entry of the same night goes on with a meteor.
- **Why it matters.** Lists of sunspots count this record as one of the few before the Maunder Minimum. Strom (2002) discusses the Chinese star "inside the Sun" of the same month, which now stands alone.
- **Could be wrong.** Another copy of the annals may read differently; we saw one.
- **Register.** 1643 Jul 2 is now an uncertain object.

## Tests over many records

| No. | Question | Result | Code |
|---|---|---|---|
| 15 | Do red glows crowd around sunspots seen by eye, 300-1609? | *A hint at most.* 8 of 118 spots have a glow within three days, against about 2.7 by chance, but some of these pairs are in our data because of the link. Without them, and to 1900, it is 7 against 3.2 on a loose list of auroras and 3 against 1.8 on a strict one. See no. 201. | `research/sunspots_auroras.py` |
| 16 | Do possible auroras of 960-10 BCE follow the solar cycle in tree rings? | *Null.* No closer to the peaks than chance. | `research/solar_cycles_bce.py` |
| 17 | The same for 976-1441 | *Suggestive.* European and Syrian glows fall in stronger cycles (2 of 116 random shifts do as well); East Asian glows show little. | `research/solar_cycles_medieval.py` |
| 18 | Do the records of 1559-1640 follow the cycles that Petrovay et al. (2026) found? | *Weak* for European glows (67% of years in the active part, 60% by chance, 7 of 80 shifts do as well), and the sources overlap. It was 71% and 4 of 80 before the diaries of Tycho and Fabricius were added. *Null* for sunspots and Korean glows. | `research/solar_cycles_1540_1640.py` |
| 19 | Did dimmed or blood-red Suns of 180-800 follow eruptions? | *Weaker than it looked.* 6 of 17 fall near a large eruption in the ice record of Sigl et al. (2022), against 2.6 by chance. Two of the six, 536 and 626, were known. Test 191, with a rule fixed beforehand and later centuries added, finds no excess among the unexplained ones. | see `research/closed_leads.md` |
| 20 | Do great comets, taken back one orbit, match old records? | *Null* as a whole: 18 of 55, about 11 by chance. The best single case is no. 6. | `research/previous_visits.py` |
| 21 | When did the planets really gather in the years the texts name? | The Han founder's gathering came in May 205 BCE, not 207; that of 1186 was too near the Sun to see. The Songshu's undated gathering under Duke Huan fits best on 10 January 661 BCE. The figures are ours; we have not searched for earlier studies of these two dates. | `research/planet_gatherings.py` |
| 25 | Do East Asia and the West record glows on the same nights, 300-1770? | *Null.* 7 of 316 western nights have an East Asian glow within a day, against 4.1 by chance; 12 of 80 shifts do as well. A first run without Tycho's diary looked better (2 of 80), so do not lean on it. | `research/glows_two_continents.py` |
| 28 | Do the 77 aurora nights of Tycho's diary return after 27 days, as the Sun turns? | *Null.* 19 pairs of nights lie 25-29 days apart, against 17.7 by chance. The nights do favor a dark Moon: 28 in the week after new Moon, 11 in the week after full. | `research/hven_aurorae.py` |
| 50 | Do the Goryeosa's two phrases, Venus "crossed the sky" and "was seen by day", mean different things in the sky? | *Null.* 44 and 64 dated records: the middle distance from the Sun is 44° for both, and the brightness is the same. Of all 108, 71 are evening and 37 morning, as if people looked more in the afternoon. | not kept |
| 64 | Are other "guest stars" and unnamed stars two planets close together? | *Null.* 30 dated entries, none with two bright planets within 1.5°, against 0.7 by chance. Nos. 48, 51 and 56 are left out, having been found by hand. | not kept |
| 65 | Does the register hold early returns of the comets Pons-Brooks, Olbers, Brorsen-Metcalf and Pons-Gambart? | *Null.* 37 returns of 110-1660 could be seen by eye; 5 match a dated comet, against 5.1 when the dates are shifted by 4 to 40 years. | `research/periodic_comets.py` |
| 66 | How good are the dates of the Goryeosa? | Of 212 meetings of the Moon with a planet, 162 fall on the right night, about 12 are off by one, 28 have a day sign that the month lacks. For "trespassed" (犯) the middle distance is 0.6°, and 99% are within 3°. | not kept |
| 70 | Do comets known only from the West sit a fixed number of years from comets known in East Asia, as slips in dating would make them? | *Suggestive.* Of 124 dated western comets of 300-1650, 22 have an Asian comet at the same season one year earlier, against 13.4 by chance; only one of 76 other shifts does as well. So perhaps nine are dated a year late. No excess at 5 or 10 years, where a lost V or X would show. Nos. 67-69 came from this list, and nos. 279 and 280 settle most of the rest. | not kept |
| 71 | Was Pingré right where he suspected Venus? | He was for the star of January-February 1403 at Bologna (Venus at -4.3 to -4.6 those very weeks) and for that of 10 June 1566 at Turin at ten in the morning (-4.7, 60° high). He was wrong to exclude it in 1535 (no. 46). | `research/ephemeris.py` |
| 103 | Were Sanches Dorta's aurorae at Rio de Janeiro (1781-88) seen on aurora nights in Europe? | *Null.* 15 of 49 dates are aurora nights in the list of Angot (1897), against 11.7 by chance; 28 of 120 shifts of the dates do as well. Of the four storms that Vaquero & Trigo (2006) single out, only 31 October 1787 has a match, though a wide one, from La Rochelle to Buda. So the list gives no support to the fainter Rio sightings, which they already suspected of being airglow. Not searched for earlier tests. | `research/rio_aurorae.py` |
| 104 | Is the supernova that left Vela Junior in the register? | *Null.* With the distance and age of Suherli et al. (2026), it exploded between about 1300 BCE and 400 CE, peaked near magnitude -3 to -6 with up to three magnitudes of dust, and culminated 15 to 20 degrees high at Luoyang, Babylon and Memphis. Two southern stars of China fall in the window. The guest star of 107, south-west of Hu, was placed by Stephenson & Green near declination -45 and galactic latitude -20 to -25, about 20 degrees from the remnant, which lies south-east of Hu. The torch-like star of 178-184 stood low in the south-east, where the remnant's place rises, but for little more than ten days, when a supernova this bright would last for months. Most of the window has no surviving systematic watch of the sky, so the silence says little. | `research/vela_junior.py` |
| 108 | Do comets that nobody has tied to a known one come back at even intervals, on one orbit? | *Null, and a weak test.* 376 records up to 1700 have a season and a named place. The best set, 15 comets 41.7 years apart from 730 to 1314, is no better than chance: 17% of 200 shuffles of the years do as well, and 26% with another set of random orbits. For periods over 100 years 37% do. The records are too loose for this: the 20 usable returns of Halley's comet, taken alone, would not pass the 95% level either, so a lost comet with three to ten returns could be there unseen. | `research/comet_periods.py` |
| 109 | Were the stars that vanished from the catalogs of 1612-1894 asteroids, or Uranus or Neptune? | *Null.* For 18 vanished stars, from Scheiner's of 1612 to Shackleton's of 1894, none of 148 bright asteroids, nor Uranus or Neptune, was within 3° of the place and bright enough. As a check, the same code puts Neptune 0.02° from the star that Lalande logged in 1795. It could still be wrong where a date is off; comets and fainter asteroids were not tried. Not searched. | `research/vanished_stars.py` |
| 110 | Do the wrong planets that Guo et al. (2026) list as possible guest stars have a guest star beside them in the register? | *Null.* They count 17 entries (18 dates, 466-1334) where the Moon is said to have hidden a planet that was not there and no copying slip explains it. No comet or guest star of the register was in the same place within about four months. Nor do the places of all their wrong records lie near supernova remnants (15 of 135 within 3°, 9 by chance, up to 16 in 17 shifts) or cataloged novae (26, 20 by chance, up to 28). So we have not added them: nothing in the texts says guest star. | not kept |
| 111 | Was the bushy star of 1523 the supernova that left Kes 75? | *Null.* Wang et al. (1986) paired them, and the expansion of the nebula measured since (Reynolds et al. 2018) dates the remnant to 1486-1586, so the date fits. But at 5.8 kpc, behind the gas they measure, an ordinary supernova would have peaked at magnitude 12 to 17, at least six too faint for the eye, and even a superluminous one at 8 or fainter. The remnant also lies 4° outside the Tianshi enclosure. The match in time is chance. | `research/kes75_1523.py` |
| 117 | Do the big chronicle volumes of the Monumenta Germaniae Historica hold a "new star" that nobody has noticed? | *Null.* We searched the scanned text of 22 volumes (SS 7, 11-15, 18-24, 26-32 and two half volumes) for a new, strange, unknown or wonderful star, for a star by day, a star near the Moon, and any star or comet that "appeared". All the hits we could judge were comets, falling stars, eclipses, planets or church metaphors; one planet record was new to the register (Mars and Regulus, October 1285). Misread letters in the scans, and wording we did not think of, could hide more. Not searched for earlier studies. | not kept |
| 119 | Does the diary of Korea's Royal Secretariat (Seungjeongwon ilgi, 1623-1910) hold a nova? | *Null.* We searched the copy on Chinese Wikisource for "guest star" (28 months), for the appointment of special star observers (76 months) and for other names of strange stars. We read every guest-star month and the seven months with observers but no known comet. All were comets or routine; the novae of 1670, 1783 and 1848 do not appear. The copy may lack months, and the hits for "baleful star" were judged from their dates only. **Again on 2026-12-24, with the whole text** (Song et al. 2025): 48 of the 55 comets of 1623-1910 that the register lists for Korea are in the diary, but no star that stayed in place. A star brighter than third magnitude for a month in 1660-1690, such as Cassiopeia A could have been, would probably have been noted. For CK Vulpeculae the rainy season of 1670 proves nothing, and the silence of 1671 is only a fair null. Not searched for earlier studies. | not kept |
| 121 | Do Chinese local gazetteers report the supernovae of 1572 or 1604? | *Null.* We searched the gazetteer division of the Gujin tushu jicheng (1726) on Chinese Wikisource for the two reign years and read the entries for them in the 149 chapters found. None has a star. The encyclopedia's own list of star omens quotes provincial gazetteers for most years around them, and has none for either star. The gazetteers do report the comets of 1577 and 1618. One county history outside the encyclopedia, that of Yifeng, is known to have the star of 1572 (Green & Stephenson 2003). On 2026-12-24 the Fujian and Sichuan gazetteers and 1,279 collected works were searched by keyword for 1592-1605 and 1660-1690: no nova. Not searched for earlier studies. | not kept |
| 125 | Do the printed Japanese sources of 887-1622 hold a guest star that the lists lack? | *No nova.* We searched all 185 digitized volumes of the Dai Nihon shiryo for "guest star" and read the pages found in 22 of them. Outside poems and prayers, every one was in the register already or is a planet (no. 123), except one of 1470 that a single house chronicle has. The scanned text has errors, and the series has gaps in the 12th to 14th and the 16th centuries. | not kept |
| 127 | Did anyone in Japan record Kepler's supernova of 1604? | *Null.* The two volumes of the Dai Nihon shiryo for 1604 and 1605 (900,000 characters of scanned text) have no guest, new, strange or large star. Mibu Takasuke's diary, which logs Venus and Jupiter as guest stars from 1607 on, is among the sources printed there. The scan has errors, so one line could be missed. | not kept |
| 130 | Do the printed Japanese diaries and chronicles hold a guest star that the lists lack, or Tycho's supernova? | *No nova.* We searched 725 digitized volumes for "guest star": 433 of diaries, chronicles and histories, and 292 of the Gunsho ruiju collections, and three histories for "strange" and "large" stars as well. Every datable one was in the register, is a planet (no. 128), or is of 1689, with no place or size. The story of 1073 (no. 129) is the one exception. For 1572 we searched the Tamon-in diary, which has entries for every month to the end of the year, for "star" too: it has none in the last four months. The scanned text has errors, so a line could be missed. | not kept |
| 135 | Was the Korean guest star that trespassed on the Moon on 3 May 1356 a planet? | *Not on that date.* No planet stood within 10° of the Moon that evening, so it stayed a nova candidate until no. 179. But Venus and Mercury were 4° to 5° from the Moon the evening before, and Saturn 4° to 5° the day after, so a slip of one day in the date would make it a planet. The Goryeosa has such slips (no. 66). Not searched. | `research/guest_moon_1356.py` |
| 136 | Do Norwegian newspapers and books of 1650-1900 report a nova that the lists lack? | *Null.* We searched the scanned text of the Norwegian National Library for "new star" in five spellings and "unknown star": 1,181 items, 875 passages, of which we read those that a word filter marked as astronomy. All were known stars, U Orionis of 1885, the false second star of September 1886 in the Andromeda Nebula, or figures of speech. A book of 1895 has a star seen by the French at Peking in "1780"; that is a misprint for 1690 and led to no. 132. Poor scans could hide more. Not searched for earlier studies. | not kept |
| 141 | Are other unnamed stars in the register planets? | *Probably one.* Vietnam's bright star of spring 1651 fits Venus, but the woodblock print calls it a broom star (finding 223). China's red star of 22 May 1621 fits Mars. The star like Venus seen from Krommenie on 30 October 1741, just below Fomalhaut, was no planet: all had set. It stood 2-3° high, so a lamp is possible. Not searched for 1621; nothing in SciX for the others. | `research/reread_records.py` |
| 150 | Are East Asian guest stars filed 60 or 120 years off, or copies of a known supernova under another cycle? | *Null.* 116 rows: 15 share a season with another row 60 years away and 13 at 120, against 13.9 by chance, and none shares a star name or day as well. Two loose matches to the eight supernovae against 4.6 expected; both are moving comets. It cannot see a copy whose original is not in the register, like those of no. 137. | `research/slip60.py`, `research/slip_sn.py` |
| 151 | Are more unnamed bright stars in the records planets? | *Yes, most.* Venus fits the new star over Grenoble (26 February 1614), the star seen by day at Stockholm for two months of 1665, that of the eclipse at Jiaocheng (30 April 1688) and the Ryukyu star of spring 1843; Mars fits the large star over Seoul in August 1467. Venus probably fits the star over Paris in August 1348. Chosen by hand, so no chance rate. | `research/daytime_planets.py` |
| 163 | Has a known old nova or dwarf nova been overlooked at the places of 15 one-night stars of 1612-1892? | *Null.* Catalogs of variable, X-ray and ultraviolet stars and all odd stars in Gaia: none has a known candidate, and the counts match the surroundings. Firm for the stars of 1877 and 1892 that reached magnitude 4.5 to 6.3, weak for those of ninth magnitude, whose remains may be too faint. | not kept |
| 164 | Did any of the 402 doubtful stars of the Bonn survey (1852-1861) stand in a near galaxy, as a supernova would? | *Null.* None lies within 1' of any of 869 galaxies nearer than about 11 megaparsecs, the only ones where a supernova would have reached the survey's limit. | not kept |
| 165 | Do Arabic texts hold a star without a tail that the register lacks? | *Null.* About 2,000 texts of 640-1900 in OpenITI, searched with two sets of words. All such stars belong to 1006, 1054, 1572 or 1604 or to records already in the register. A star named only by its place would be missed. | not kept |
| 166 | Do the southern star catalogs of 1603-1900 hold a bright star that is now lost? | *Null.* Published comparisons of de Houtman, Halley and Lacaille with modern catalogs explain nearly every missing star as an error. The colonial newspapers could not be searched. | not kept |
| 169 | Did Indian writers of the time report Tycho's supernova, or Persian writers of the 11th century that of 1006? | *Null.* Ten histories of Mughal India, the Deccan, Gujarat and Kashmir, and seven of Ghazna and Khurasan, some in poor scans: nothing. | not kept |
| 170 | Is an old nova at the place of Hevelius's star of 1678 (V529 Orionis) or of the plate star of 1893 in Ophiuchus? | *Null.* An object that Gaia's software calls a cataclysmic star lies 0.8' from Hevelius's place, but it is very red and bright in the infrared, which does not suit one. No spectrum is needed now: the place itself was a mistake (finding 192). | not kept |
| 171 | Do Japanese local chronicles report the supernovae of 1572 or 1604, or Vietnamese annals any of the five supernovae of 1006-1604? | *Null.* About 1,100 digitized Japanese volumes, by word search. The Toan thu and Kham dinh Viet su for all five; the books of 1572 and 1604 read on the page. | not kept |
| 172 | Do Armenian and Syriac chronicles report the stars of 1054 or 1181? | *Null.* Ten chronicles, the years read whole in most. Michael the Syrian, who recorded other signs of the sky until 1195, has no star in 1180-83. | not kept |
| 173 | Does the Diário de Pernambuco of Recife report a new star in 1842-1850, the years around Nova Ophiuchi 1848? | *Null.* We searched the machine-read text of the issues to no. 103 of 1850; it is poor in places. | not kept |
| 174 | Do the collected works of Korean writers (Hanguk munjip chonggan) hold a nova or supernova that the lists lack? | *No nova.* We searched the full text of all 652,000 pieces (Song et al. 2025) for about 70 star words, and read some 630 prose passages with a date nearby and the titles of poems. Every "guest star" was in the register, a comet, a planet or a figure of speech. Most poems were read by title only, and prose without a date nearby was not read. A nameless "new star" brighter than the Pleiades in a poem of Kim Sin-gyeom belongs to about November 1729, from its place in the book; Jupiter, at magnitude -2.2, rose late that evening and probably explains it. | not kept |
| 175 | Were the Bonn stars BD+24 1111, +57 2594, +45 639 and +5 4542, or Thome's 33 stars missing from the Cape plates, novae? | *Null.* We compared them with Gaia, Tycho-2, VSX, X-ray and Hα catalogs and with 176 asteroids. BD+24 1111 loses its witness of 1851, which was BD+24 1109. +57 2594 and +45 639 are probably ordinary stars. +5 4542 stays open. Three of Thome's stars are Mira variables, and none lies near a known nova. | not kept |
| 176 | Do the chronicle of Susenyos, the Fezleke of Kâtib Çelebi or Iskandar Beg report the supernova of 1604? | *Null.* Word searches of the first and the last; the Fezleke for AH 1013 read on the page. In 1604 Susenyos was a rebel and no court record was kept. | not kept |
| 177 | Was Christian Mayer's small star beside Venus on 20 April 1777 new? | *Probably not.* HIP 22903, of magnitude 7.5, stood 12' from Venus that evening and 35' to 40' away the evenings before and after. A star this bright lies so near on about 8% of evenings. | not kept |
| 178 | Was Tuttle's star of tenth magnitude in Eridanus (Harvard, morning of 25 September 1851) an asteroid, a comet or a known variable? | *Null.* None fits, and Gaia has nothing brighter than 13.6 within 3'. One observer on one night. | not kept |
| 179 | Did Seoul see the comet that Vietnam reported on 18 April 1681? | *Null.* We read every note on the sky from 4 April to 17 May in the diary of the Royal Secretariat. The observers noted cloud bands on 16 and 22 April, but no comet. 18, 19 and 21 April have no note for the night. | not kept |
| 180 | Is the guest star of the 9th month of 1502 in the Pleiades (Zuiwei lu) a new object? | *Probably not.* The court annals report none that month. The 9th and 11th months both began on a gengwu day, and the known star of 28 November stands beside the second one. The slip does not explain the word for the Pleiades. | not kept |
| 181 | Did anyone outside Korea see the nova of March 1437? | *Null.* The diary of Prince Sadafusa has an entry with the weather for every day and was read on the page; that of Nakahara no Morosato covers at most five of the 14 days (machine text). The Ming annals and the Toan thu have nothing. On 21 March the director at Peking reported that there were no instruments. The star was low before dawn, so the silence does not count against it. | not kept |
| 182 | Is there a second record of the guest star of 19 August 722? | *Null.* The Jiu Tangshu has no entry between the 6th and 8th month, and the Samguk sagi none on the sky that year. So few records of the sky survive for these decades that the silence says little. | not kept |
| 183 | Do printed town and monastery chronicles of Europe hold an unnoticed report of the stars of 1006, 1054, 1181, 1600 or 1670? | *Null so far.* We searched the whole text of 171 works and had answers for 59 phrases from archive.org's text search. 26 phrases never got an answer, several of them on 1181 and on stars by day, so those are not covered. | not kept |
| 184 | Did Kyoto record the star of August 1347 near Algol? | *Null, with a gap.* The letters of the court astrologers printed in Dai Nihon shiryo 6-11 have no comet or guest star, but none survives from between 5 August and 13 September. | not kept |
| 185 | Is there a second record of the guest star of July-August 1744? | *None that is firm.* A gazetteer of Zhaoyuan has a comet in the southwest in the autumn of 1744, perhaps the comet of the winter before. 372 gazetteers and geographies, and the text search of the National Diet Library of Japan, gave nothing else for that summer. | not kept |
| 186 | Was U Leonis ("Nova Leonis 1855") an asteroid? | *Null.* None of 446 of the first 450 asteroids stood within 1.5 degrees on 22 January 1854 or 18 January 1855. The observer doubted the first sighting, so it is probably a slip. | not kept |
| 187 | Do the records that Hasegawa (1980) merges with a neighbor hide a lost comet or guest star? | *Only 1029 (no. 243).* The Japanese comets of 5 September 1057 and 28 August 1223 fit their years by day name, but are probably those of 1056 and 1222 entered a year late. The day names come from the *Dainihonshi*; the older chronicles have none. For 1057, the eclipse three days before was visible at Kyoto in 1056 (0.37 of the Sun's width), not in 1057. Seven merges stay open (349, 501, 864, 1382, 1399, 1576, 1624). Ho's numbers were matched by machine text, so a case could be missed. | `research/eclipse_1056.py` |
| 188 | How did T Coronae Borealis fade after 1866? | *A long tail, known from Schaefer (2023).* Schönfeld's 473 step comparisons at Mannheim, put on Tycho-2 magnitudes, give V 9.35 in 1867, 9.7 to 9.8 in 1869-1871 and 10.2 from November 1871 to June 1875. The zero point may be off by about 0.2. | `research/tcrb_schonfeld.py` |
| 189 | Do the tracts on the comets of 1618 mention P Cygni? | *Null.* 16 works in the machine-read text of archive.org: none names the star in the Swan. That text is poor for old German type, and the tract of Mulerius, which does name it (finding 242), was not among them. | not kept |
| 190 | Was the star that Pogson reports in M80 in 1863 and 1864 an asteroid? | *Not one of the first 300.* None brighter than magnitude 14 stood within 1.2 degrees on those nights. A second outburst of T Scorpii is not confirmed; Wehlau et al. (1990) already discuss the report. | not kept |
| 191 | Do dimmed, blue or blood-red Suns follow eruptions dated in polar ice? | *Not the unexplained ones (no. 246).* 5 of 36 fall near an eruption of 1 Tg of sulfur or more, against 10.9 by chance; for 5 Tg, 2 against 3.4. | `research/dim_suns.py` |
| 192 | Do the full lists of strange Suns in China and Korea follow eruptions dated in polar ice? | *No link found (no. 247).* 11 of 92 years in China and 3 of 19 in Korea fall near an eruption of 5 Tg of sulfur or more, against 8.6 and 2.3 by chance. | `research/strange_suns.py` |
| 193 | Is SN 1895A on the Harvard plates that have been scanned? | *Yes, which confirms Hoffleit (1939).* A star stands at Wolf's place on the plates of 18 April (B 12.5 ± 0.3) and 11 May 1895 in Universal Time (14.1 ± 0.5 and 14.0 ± 0.6, on plates from two telescopes). It is not there in May 1894 or in February and April 1896. Hoffleit's magnitudes for the same nights are 12.5 and 13.3. A faint trace on a plate of 1897, near 15.7, is probably the galaxy. The plate of 5 June 1895, and more than a dozen others of January to June 1895, are not scanned, so the rise might still be found on those of January and February. | `research/sn1895a_dasch.py` |
| 260 | Did anyone see the supernova that left SNR 0509-67.5 in the Large Magellanic Cloud, about 1610-1725? | *Null.* It peaked near magnitude -1 and never rose north of 22° N. No record in the register fits: at Manila (1603), Hue (1670), Callao (1681), Kupang (1682) and Cuzco (1700) the light was in another part of the sky or moved. Machine-read text of the printed journals of the Cape (1662-1676 with gaps, 1699-1732) and its letters (1695-1708), the St Helena records, Kolb, Tachard, Leguat, Challe, Frézier, Cooke, Rogers and Dampier's volume of 1705 has no new star (for the ships off Australia in 1696-97 and 1699, see finding 266; for Beauchesne's voyage of 1698-1701, finding 269; for about 35 other printed voyages, finding 270; for Funnell's voyage of 1703-06, finding 267; for Feuillée, Cooke, Rogers and Frézier, finding 268). The machine-read archive of the Dutch East India Company gives 1,322 pages in volumes of 1676-1700 (about 6,000 in 1605-1732) for 33 spellings and phrases of "star", "comet" and "firmament", among them the journals and letters of the Cape; we sifted the matched lines by their words and read the likely ones: ships, coins, comets and fireballs, and no star that stayed in one place. Two men looked at the place. Halley's list (observed 1677-78) has only Theta Doradus, 0.6° away, at his magnitude 6. How complete the list is there, and on which nights Halley looked, is not known, so it sets no limit on the date. Feuillée writes under 10 March 1709 that no star is found in the Large Cloud, by eye or telescope, but it is a general remark without a night of its own, and he does not mention Theta Doradus (4.8), so it sets no firm limit alone (Cooke saw the Clouds in the same week: finding 268). A third list, Noël's of 1710, has an unexplained faint star 1.2° away, probably added in 1707 or 1708 (findings 262 and 263). Badenes et al. (2008) already argue from the silence for an earlier date; the two checks are ours, not searched for earlier studies. The scans have errors, the printed Cape journals are abridged, and a record that uses none of these words would be missed. | `research/lmc_1700.py` |
| 261 | Do three comets in the archive of the Dutch East India Company match the comets that are known from Europe? | Two do. The streak in the east at Kupang on 25-27 October 1695 fits the tail of C/1695 U1: an hour before day its head was 6 to 13° below the horizon. The comet at Malacca on 16 February 1737 fits C/1737 C1, 20° up and almost due west at seven in the evening. The star with a tail in the southwest near Bantaeng on the morning of 16 August 1701 is not C/1701 U1, which was far below the horizon; no comet that we know of fits it. | `research/comets_dutch_indies.py` |
| 262 | Is the extra star beside Theta Doradus in Noël's southern sky map (1710) the supernova that left SNR 0509-67.5? | *Open: possible, but unlikely.* The star is not the engraver's. Noël's catalog for the end of 1687 lists it (p. 47, "another near the larger Cloud"): 80°41', 67°39' south once the errata of p. 133 are applied, magnitude 6. Theta Doradus is a separate entry, 0.1° from its true place. The extra star is 1.2° from the remnant's place in 1687, almost all of it in right ascension; no star of magnitude 5.6 or brighter is left for it, and Halley does not list it. Against it: Noël's places for the seven other stars nearby are 0.1 to 1.5° from the nearest real star, so a star of magnitude 6.0 (HIP 25482, 1.3° away) fits as well; at least one other entry has only a star of magnitude 6.4 near it; and with eight entries in about 40 square degrees, one would fall this close by chance. Noël does not call it new, and gives no dates for single stars. The star is missing from Noël's first list, so it was probably added in 1707 or 1708 (finding 263). As the supernova it would have been caught months after its peak, so the light would have arrived about 1706 or 1707 (a rough estimate): inside the 1682-1709 that Arunachalam et al. (2022) allow, but about ten years after their best value. A colleague of the author pointed out the star; earlier studies not searched. | `research/noel_1687.py` |
| 263 | Does anything in Noël's southern sky map (1710) date it, and with it the extra star of finding 262? | *No variable star dates it, but an earlier list does.* The catalog behind the map is given for 1687, but it is a second version. The first, sent from China and printed by Gouye in 1692, has 223 stars, seen from Rachol and Macau. There Noël writes that the small stars inside the Antarctic Circle could not be observed, because of the vapors at the horizon. The list of 1710 has 352 stars and adds Bahia as a place of observation. South of 66.5° the first list has 7 stars, the second 84, among them Theta Doradus and the extra star (the nearest star of 1692 is 4.7° from it). Noël's own latitudes put Noël at Goa, near Rachol, in January and February 1707 and at Bahia from 23 June to 20 July 1708. The Large Cloud cannot be seen from the places in inland China in between, so the extra star was probably recorded in 1707 or 1708; a sighting on the voyage of 1702, or one before 1692 that was left out of the first list, is not excluded. At Goa in early 1707 the Cloud crossed the meridian in the evening, 7° high; at Bahia on the known dates it did so by day. The added stars are also rougher: 42 of 152 are more than 1.2° from any real star that could fit, against 6 of the other 200, so one more poor fit means little. The two lists show one real change: a star of magnitude 2 in the first, 0.7° from the place of Eta Carinae, with one of 4 to 5 below it (w Carinae). The second list, with the errata of its p. 133, keeps only one star there, of magnitude 4, and its declination is that of w Carinae. Frew (2004) reads that star as Eta Carinae at magnitude 4; Zinner (1926, cited by Frew) took it for w Carinae, which we find more likely. The register now has the star of the first list as an event of about 1685-1689. Eta Carinae varied too irregularly to date a map. No nova, and no long-period variable that we could tell from an ordinary star, is in either list. Read by eye; a digit may be wrong. | `research/noel_two_lists.py` |
| 264 | Do Dutch and Jesuit reports from the south match the great comets of 1680, 1686, 1689 and 1695? | *Yes, and one of them is dated a month late in its own journal.* A sloop near Damar in the Banda Sea saw a tailed star east by north after midnight on three nights, the 22nd to 24th. The journal of Banda copies this under December 1680, but the weekdays (Saturday 23, Sunday 24) belong to November. On 23 November C/1680 V1 stood 26° up at azimuth 83° at three in the morning; on 23 December it was 44° below the horizon. The place that the journal of the Cape gives for the comet of 12 August 1686 (80°8', 18°4' south) agrees with C/1686 R1 if it is a right ascension and declination: 80°, 23° south, rising at one in the morning as the journal says. At the Cape C/1689 X1 was noted on 24 November 1689, when its head was at the horizon at four in the morning; that is almost two weeks before the reports from East Asia. | `research/comets_southern.py` |
| 265 | Does an oral tradition of the southern hemisphere preserve the supernova that left SNR 0509-67.5? | *None that we found, but the Māori star Mahutonga may owe its name to the Magellanic Clouds.* We looked for a star beside the Clouds that is told as new or vanished, in published summaries for Australia, southern Africa and Polynesia. The search for South America was thin, and we found nothing to read for Madagascar. The stars that do stand beside the Clouds in the stories are ordinary ones: on Groote Eylandt the campfire of an old couple is Achernar, and in the Western Desert the fires of two brothers are Canopus and Achernar (Mountford, as listed by [Johnson](https://open.sydneyuniversitypress.com.au/9781743323878/nkaa-appendices.html)); the Sotho call the Clouds the tracks of the same two stars ([Alcock](https://assa.saao.ac.za/astronomy-in-south-africa/ethnoastronomy/)). Mahutonga, "invisible" and said to have "left its place in pursuit of a female", rests on one book, [Stowell 1911](https://archive.org/details/maorienglishtuto00stowiala), pp. 202-203 and 208-209. Green and Orchiston (2004) looked for it as a supernova near Crux. But mahu is a widespread Polynesian name of the Clouds ([Pollex](https://pollex.eva.mpg.de/entry/maqafu.2/): Tonga, Futuna, Tahiti, Rarotonga, the Tuamotus), and on Pukapuka Maau-tonga and Maau-tokelau, "southern" and "northern" Mahu, are the two Clouds. A [list](https://ase.exopla.net/index.php/Pukapuka_(Asterism_Names)) after the Beagleholes' chart of 1938 makes Mautonga the Large Cloud, in which this supernova stood, with an approximate position. So the name is probably far older than the supernova and needs no new star to explain it, which weakens Mahutonga as a record of any supernova. Against a link with this one: Stowell places Mahutonga at Crux and the Coalsack, lists the two Clouds separately under other names, gives no date, and does not say that the star was new; "ngaro" in Stowell's text may only mean hidden. That the story of the lost star was attached to the old name after about 1700 cannot be excluded, nor shown. Best (1922) already noted that Mahu means the Clouds in Tahiti; we found no study that draws the consequence for the supernova, after a short search. | read, no script |
| 266 | Did the ships on the coast of Australia in 1696-97 and 1699 see the supernova that left SNR 0509-67.5? | *Neither account mentions it, but neither can rule it out.* De Vlamingh's own [log](https://www.nationaalarchief.nl/onderzoeken/archief/1.04.02/invnr/1587) was read from 10 December 1696 to 20 March 1697 in the machine transcription, with four of its pages checked against the scans. It gives winds, courses, depths, landings, fires on the land, thunder and lightning, but no star, comet, Moon or Magellanic Cloud. The journal printed in 1701 ([Major 1859](https://archive.org/details/earlyvoyagestote00majorich), pp. 120-133) mentions moonlight and nothing else of the night sky. At the Swan River the place of the supernova never set: by our calculation it stood 49° to 54° up between nine and midnight on 10 January 1697, when 40 men rowed up the Swan River until two in the morning. Dampier's two printed books ([1](https://archive.org/details/avoyagetonewholl15675gut), [2](https://archive.org/details/acontinuationofa15685gut)) were read in full for the passages south of about 15° south and by search for the rest. The only thing seen in the night sky is the eclipse of the Moon of 9 September 1699 (30 August in the book), apart from moonlight. Dampier writes that no cloud was seen from 24 August to 18 September 1699 (14 August to 8 September in the book), on the coast between 25° and 16° south. The place was low at midnight (17°) and 42° up at five in the morning, so only the last watches had it well in view. A normal Type Ia supernova there would stay brighter than magnitude 3 for about 100 days after its peak. The silence therefore speaks, weakly, against a peak between about late September 1696 and February 1697, and between about mid-May and mid-September 1699. It is weak because the books do not mention the Clouds or any star at all, so their writers may have seen a new star and left it out. The manuscript log of Dampier's ship was not read, and we did not search for earlier studies. | `research/lmc_australia.py` |
| 267 | Does Funnell, who sailed with Dampier in 1703-06, mention the supernova that left SNR 0509-67.5? | *No, and the silence is weak.* William Funnell's printed account ([1707](https://archive.org/details/voyageroundworld00funn)) was read in machine text for the southern passages: Brazil, Cape Horn and Juan Fernández to the coast of Peru (November 1703 to March 1704), and Java, the Cape and the way home (December 1705 to July 1706). The rest was searched for words of the sky and the night, and the words for stars and comets were searched in a second scan too. No star, comet, planet, eclipse or Magellanic Cloud is mentioned. Funnell does report a red sea, thunderstorms, a volcano by night and an earthquake felt on the ships. Dampier's [reply of 1707](https://archive.org/details/captdampiersvind00damp) has nothing either. By our calculation the place of the supernova stood 55° up at eight in the evening at Juan Fernández on 21 February 1704 (10 February in the book), and 51° to 41° up between eight and ten on 11 March, while the crew chased a ship until eleven at night. At the Cape it stood 49° up at eight in the evening on 20 March 1706. Near Cape Horn it was higher, but in January the night sky there never became fully dark. With 100 days brighter than magnitude 3, the silence speaks weakly against a peak between about September 1703 and mid-March 1704, and between about November 1705 and April 1706. It is weak because Funnell writes of coasts, winds, fish and birds, and never of the stars. John Welbe's answer to Dampier's reply was not read. | `research/lmc_australia.py` |
| 268 | Do Feuillée, Rogers, Cooke or Frézier, all in the south between 1708 and 1714, report the supernova that left SNR 0509-67.5? | *No, and a bright peak early in 1709 is unlikely.* Three nights in one week fall together. Edward Cooke, second captain of the *Dutchess*, saw the Magellanic Clouds off northern Chile on 9 March 1709 (26 February in the book): "They are two small Clouds, and seem to be fix'd in the Air" ([1712, p. 122](https://archive.org/details/voyagetosouthsea01cook), read on the page). He saw them again on 14 March, "in all three, two white and one black" (p. 124; the black one is probably the Coalsack). In between, under 10 March, Louis Feuillée measured the height of the Large Cloud in the evening at Valparaíso and wrote that no star is found in it, by eye or with the longest telescopes ([1714](https://archive.org/details/b30414623_0002), p. 378). Neither mentions a bright star there. By our calculation the place of the supernova, inside the Large Cloud, stood 34° to 50° up at eight in the evening on these nights, and the Moon was within four days of new. A supernova with its peak between about late November 1708 and mid-March 1709 would have been brighter than magnitude 3, and brighter than magnitude 2 if the peak came after about 8 January. If Feuillée's remark holds for stars of about the fifth magnitude on that night, the range starts about August 1708, but the remark is general, so we do not rely on it. Feuillée looked at this part of the sky at other times too: the Clouds were first seen on 13 July 1708, the Small Cloud and a star of the fifth magnitude near it were measured on 13-14 February 1709, and Canopus on 22 February 1710, with remarks on both Clouds and the dark patches. No new star is mentioned, so the silence also speaks weakly against a peak between about April and July 1708, and between about November 1709 and February 1710. Woodes Rogers sailed in company with Cooke and mentions neither the Clouds nor any star, comet or eclipse on the voyage, which shows how little the silence of a ship's journal proves. Amédée Frézier (1712-14) reports two lights by Cape Horn, not in the sky: a bluish globe about 3 feet wide that vanished among the stays of the main topmast after half a minute, in fog, in the night after 17 May 1712 or the next, and a light that ran along the rigging on 2 June. These fit ball lightning or St Elmo's fire, in our reading. Frézier mentions no Cloud and no star in the sky. Rogers, Cooke and Frézier were searched for words of the sky and the night in machine text, in two scans each (one for Cooke's second volume), and the passages read; they were not read from end to end. | `research/lmc_australia.py` |
| 269 | Does a diary of Beauchesne's voyage to the South Sea (1698-1701) mention the supernova that left SNR 0509-67.5? | *No, and the silence is weak.* The Newberry Library holds a draft diary by an officer on the ship of Jacques Gouin de Beauchesne ([Ayer MS 1812](https://www.exploration.amdigital.co.uk/Documents/Details/x/NL_VAULT_Ayer_MS_1812), 884 images). The writer is not named; he was made second ensign on 31 August 1700 (image 607). Images 57 to 884 were read from the pictures, by eye, not by machine text: from the equator in February 1699 through Brazil, the Strait of Magellan (24 June 1699 to 21 January 1700), Chile, Peru and the Galápagos, round Cape Horn in January 1701, to Rio de Janeiro and home. The diary mentions no star, comet, planet or Magellanic Cloud on any page; a list of words of the people of the Strait gives "Les Estoille" (the stars) and the Moon. One look at the sky is reported: "pendant La nuit nous eusme Eclipse de Lune" (during the night we had an eclipse of the Moon), at anchor at Copiapó in the night of 4-5 March 1700 (image 467). By our calculation it was total, about three in the morning, and shows that the dates are Gregorian. The place of the supernova then stood low, 25° up at midnight and 11° at three. It stood higher on other fair nights when people were awake: 48° to 70° as the ships rounded Cape Froward before dawn on 21 August 1699, and 55° at the midnight masses on 24 December 1700, under a full Moon. A peak between about November 1698 and May 1701 would have been brighter than magnitude 3 for part of the voyage, so the silence speaks weakly against it. It is weak because the writer notes wind, noon latitude and business, never an ordinary star; much of the winter in the Strait was rain and gales; and near Cape Horn in January the night was never dark. He does not mention the comet that was seen in Korea in March 1701 either; whether it could be seen from Rio de Janeiro was not checked. Heavily crossed-out lines could not be read. Two shorter accounts (BnF, Français 9097) and the journal of the engineer Duplessis were not read. | `research/lmc_australia.py` |
| 270 | Does any other printed voyage to the south between 1680 and 1722 report the supernova that left SNR 0509-67.5? | *None that we found, and three looks at the Magellanic Clouds are new to the search.* The machine text of about 35 more books was searched for stars, comets and the Clouds, among them the voyages to Siam of 1685-88, buccaneers, and English, French, Dutch and German travelers to the Indies, Africa and South America. Basil Ringrose saw the Clouds off Peru on the night before 30 September 1680 (20 September in the book); Bartholomew Sharp, on the same ship, enters them a day later: the eastern one "seemingly ten Foot long", the western "round like a Hat" ([Hacke 1699](https://archive.org/details/bim_early-english-books-1641-1700_a-collection-of-original_hacke-william_1699), Sharp's journal, p. 40). In southern Chile, on the night before 12 November 1681 (2 November), Ringrose measured how far each Cloud stood from the pole ([1684, part IV, p. 184](https://archive.org/details/bim_early-english-books-1641-1700_bucaniers-of-america-_exquemelin-alexandre-ol_1684)): 14°05' for the lesser and 14°25' for the greater. The middle of the Large Cloud was 20° from it. The Moon was new and the supernova's place was 51 to 73° high. In April 1685 the Count of Forbin, on the way to Siam, saw "the White Cloud" near the pole, and the telescopes of the Jesuits on board showed it full of small stars ([Forbin, p. 6](https://archive.org/details/voyageducomtede00choigoog)). None of them mentions a bright star there. A peak in the 100 days before either look by Ringrose (late June to September 1680, August to early November 1681) would have left it brighter than magnitude 3, so it is unlikely. Forbin's silence is weaker: he does not say which Cloud, and his memoirs were written long afterward. The pages named here were read on the scans; the other books only through the search. The machine text of the German books is poor, and a passage in other words would be missed. | `research/lmc_australia.py` |
| 271 | Do the sky reports in those voyages (finding 270) match comets and eclipses that are known? | *Three comets and an eclipse do; two comets of 1679 do not.* (1) Ringrose, off Peru an hour before day on 29 November 1680 (19 November in the [book, 1699, p. 85](https://archive.org/details/bim_early-english-books-1641-1700_the-history-of-the-bucan_exquemelin-alexandre-ol_1699)): a comet one degree north of "the bright in Libra", with a tail of 18 to 20°. C/1680 V1 was then 1.1° from Spica, which stands in the zodiac sign of Libra, and more than 20° from the bright stars of the constellation. (2) Engelbert Kaempfer, near Gamron (now Bandar Abbas) in Persia, at dawn on the 22nd of a month that is August, since the journey began on Friday 16 August, which fits 1686: a comet in the southeast ([1712, p. 427](https://archive.org/details/b30500606_0001)). C/1686 R1 stood 11 to 17° up, a little south of east. (3) Antonio Zucchelli, a Capuchin in Congo, about St Matthias's day (24 February) 1702: a fairly large comet in the south with its tail to the east, gone after some days ([German edition, p. 445](https://archive.org/details/11062316bsb)). This is the comet of February 1702. On the same page an eclipse in the middle of the year before made it like night about three hours before noon. On 4 August 1701 the Moon covered 99 percent of the Sun at the mouth of the Congo at 9:19. John Fryer's comet at Surat, from 20 November 1680 to late January (old calendar), is C/1680 V1 as well (pp. 418-419 of the [book of 1698](https://archive.org/details/ldpd_6420749_000)). (4) No match: a Spanish prisoner told Sharp in 1680 of "two strange Comets" seen at Quito in 1679, and the book draws both, one of them as two stars with a waving tail ([Hacke 1699](https://archive.org/details/bim_early-english-books-1641-1700_a-collection-of-original_hacke-william_1699), Sharp's journal, p. 13). We know of no bright comet of that year, and found no Spanish record of one. Diego Andrés Rocha, a judge in Lima who had served in Quito, names no comet of the 1670s in a [letter on comets](https://archive.org/details/tratadonicoysi02roch) of 23 February 1681. Word searches found no comet of 1679 in Mugaburu's diary of Lima, the annals of Cuzco, Arzáns's history of Potosí (volume 2) or Velasco's history of Quito; the silence is weak, because of these only Mugaburu reports even the great comet of 1680. One letter from the Jesuit province of Quito comes near. Francisco Fernández de Mendoza wrote from San Javier de Gayes, a mission in the Amazon forest, on 20 May 1681 that "three comets appeared in less than two months in these parts" (our translation; [Rodríguez 1684, p. 335](https://archive.org/details/A102134), read on the page). They have no date. The letter answers one of 24 February 1679, so 1679 is not excluded, but the great comet of 1680-81, seen before dawn and then again after sunset, is the likelier source: Rocha writes that some people in Peru took it for two. The other support is again from prisoners of the buccaneers: they told Ringrose in November 1680 that "very strange sights" had been seen at Lima, Guayaquil and elsewhere about the time that the ships came into the South Sea, which was April 1680. A mistaken year, for the comet of April 1677, is possible but not shown. The comets are in the register; that of 1679 is graded uncertain. | `research/comets_voyages.py` |
| 272 | What else was seen in the sky of Quito and its missions between 1680 and 1700? | *Two reports, and neither is a new star.* (1) On 30 December 1696, at a quarter to five in the afternoon, a procession at Quito that was praying for the sick bishop saw a white cloud in the shape of the Virgin and Child, toward Guápulo in the east. Eleven sworn witnesses, among them the president of the Audiencia, described it; it lasted for part of a decade of the rosary, until a dark cloud covered it. The friars at the windows of San Francisco could not see it ([Matovelle's history of the shrines, pp. 401-408](https://www.oblatos.com/wp-content/uploads/2021/11/TOMO-V-Volumen-II-Santuarios.pdf), who used the record in the archbishop's archive; a two-leaf report, *Caso prodigioso*, was printed at Lima in 1697, [Medina no. 683](https://archive.org/details/laimprentaenlima02medi)). By our calculation the Sun was still 18 degrees high in the west and the place of SNR 0509-67.5 was 2 degrees high in the south-southeast, so a bright cloud opposite the Sun explains it and a supernova does not. (2) The Jesuit Samuel Fritz wrote in 1696 that the Aysuares of the middle Amazon blamed him for "the earthquakes and eclipses" of these years and begged him not to eclipse the Sun any more ([1922 translation, p. 97](https://archive.org/details/journaloftravels0051revd)). By our calculation the likely cause is the total eclipse of 23 August 1691: its path crossed the river just above the mouth of the Juruá, at the edge of the Aysuares' country, at about 1 in the afternoon. Fritz was far downstream that day, at Tupinambaranas, and his journal does not mention it. The eclipse of 11 June 1695 covered 0.82 of the Sun's diameter there. Fritz's journal and letters (1689-1723, in part an abridgment) name no comet or new star, though he traveled mostly by night in February and March 1695 and again on a later April voyage. We found no other report: the minutes of the town council of Quito are still unread. | `research/quito_1690s.py` |
| 273 | Did anyone see the supernova that left SNR 0519-69.0 in the Large Magellanic Cloud, about 1280-1605? | *No record found. The one candidate, the light over Debre Berhan in Ethiopia about 1454, reads as a miracle story, not a star.* By our estimate it peaked near magnitude -0.4, stayed above magnitude 1 for about 26 days and above 5 for about 230, and never rose north of 20.5° N. The candidate: the chronicle of Zar'a Ya'qob ([Perruchon 1893, pp. 70-72](https://archive.org/details/leschroniquesdez00perr), read from the scan) reports a light in the sky on 6 March that stayed visible in the whole country for several days. The year, about 1454, is counted back from the king's death. In early March the remnant's place stood 10° high in the south at nightfall, for a little over two hours, and the year fits the ages from the shock (at most 670 ± 70 years in 2020) and the light echo. Against it: the chronicle gives no direction and does not call it a star; it says that the light came again during mass and at night, and that the king saw it come down on the church; so low, the supernova would have looked no brighter than about magnitude 0; and the same place is up at nightfall for much of every winter, so the season proves little. The strongest objection is in the other translation and in the chronicle's second account. [Dillmann 1884](https://archive.org/details/abhandlungenderk1884deut) (pp. 24 and 30, read from the scan) translates that heavenly appearances of light came down everywhere and were visible for many days, and in the second account that many people saw them in their dwellings; Perruchon (p. 92) has there an apparition of Christ and of the light, visible to everyone in the whole country. Dillmann gives no direction and no year for the light. Venus stood 33° high at nightfall that evening in 1454, but was below the horizon in 1455 and 1456. Southern witnesses who saw nothing: Vespucci (1501-02) found no bright star near the pole, though he also claims some twenty stars as bright as Venus and Jupiter. The star that Corsali (1515) put between the two Clouds, about 11° from the pole, is Beta Hydri (10.1° then); the remnant is 20.5° from the pole. Robert Hues, in the south in 1591-92, listed every first-magnitude star there ([Hues 1889, p. 66](https://archive.org/details/tractatusdeglobi00huesrich)): Canopus, Achernar and the two of the Centaur, so no bright supernova then. With Pigafetta and the Dutch star lists, these looks cover about 8 of the 325 years. The comet that Cabral's fleet saw for eight to ten days from 12 May 1500 had a very long tail and is the comet of that year. A word search of the Pararaton (in Indonesian), the Nagarakretagama and a Babad Tanah Djawi found no star or comet; Ibn Majid's poem on Sofala is known to us only from a quotation, which describes the Clouds and no star. A second, wider word search covered about 240 scanned volumes (several are copies of the same work): voyages from Varthema to Quirós, the Portuguese histories, Ibn Battuta, Ma Huan, and Malay, Javanese, Sinhalese and Andean chronicles. It found no fitting star. The scans of the oldest printed books read badly, so a passage may have been missed there. Montesinos ([1882, p. 113](https://archive.org/details/memoriasantigua00tolegoog)) tells of a blood-red comet like a lance that lasted more than a year under the Inca Capac Yupanqui, but puts it in the west, where the remnant's place never stands. The great comet of Gonzalo Pizarro's men on the way back to Quito was crossing the sky during one night's watch ([Cieza, War of Chupas](https://archive.org/details/warofchupas00ciezrich)). A third word search took the countries where the place rose only 3 to 10 degrees high but dated chronicles were kept: Yemen in Arabic (al-Janadi, al-Khazraji, an anonymous Rasulid chronicle, Ibn al-Dayba, Abu Makhrama, Shanbal, al-Aydarus, Yahya ibn al-Husayn), Timbuktu, Pagan, the Deccan, the Philippines, New Granada and Peru. The Yemeni books do report the supernova of 1006 and the comets of 1362, 1500 and 1577, but no lasting star in the south within the window. Some of these scans read badly, and the word search would miss an unusual wording. Two more chronicles report no new star either: the Hadrami chronicles in Serjeant 1963 (word search) and the Luang Prasoet chronicle of Ayutthaya (Frankfurter 1909, read nearly whole). The Ayutthaya chronicle tells of "a strange white appearance in the sky" in 1529, but it stretched from the southwest to the northwest, so it was not a star. | `research/snr0519.py` |
| 274 | Was the "star with a great tail" that Marco Polo drew for Pietro d'Abano a supernova in the Large Magellanic Cloud? | *Probably not: the older witness describes the Cloud itself.* Pietro ([Conciliator, differentia 67, f. 94 of the 1526 edition](https://archive.org/details/bub_gb_qKw--CMEsiQC/page/n200/mode/1up), read from the scan) first quotes Abu Ma'shar, of the 9th century: in the lands of the Zinj a large star like a sack appears, and a man who saw it said that it has a modest light like a piece of cloud and is always in the south. Marco Polo then told Pietro that he saw the same star under the southern pole, that it has a great tail, and he drew it as an open sack with two curling ends. A thing known for four centuries is not a new star, and Yule already took it for the Large Cloud. [Bottin 2008](https://rosa.uniroma1.it/rosa01/medicina_nei_secoli/article/view/404) weighs a comet and the Southern Cross instead. By our calculation the Large Cloud rose at most 15 degrees high at Samudra in Sumatra, where he waited five months about 1292. Neither Polo nor the letter of John of Montecorvino from India, which Pietro quotes on the same page, mentions a bright star in it. This is a weak limit, because Polo's report was written down by someone else some ten years later. | `research/snr0519.py` |
| 275 | What was the "towering light like a ship's mast" that Ibn Iyas reports from Cairo in October or November 1509? | *Probably a comet: it was also seen at Zabid in Yemen, from 11 November.* Ibn al-Dayba, who lived at Zabid ([al-Fadl al-mazid, pp. 317-318](https://archive.org/details/BBib-Alex-06163), read from the scan), writes that on Sunday 28 Rajab, in the last part of the night, something like the end of a white rainbow with great rays appeared from the rising place of Scorpius, with a head that leaned toward the rising place of Canopus. It rose at the same time every night for about thirteen nights and then faded. The passage stands in his chapter for AH 915, and 28 Rajab of that year was 11 November 1509, a Sunday. Scorpius rises in the southeast, where Ibn Iyas puts his light at dawn, and Ibn Iyas names the same month, Rajab (Cook 1999, no. 105). In Vietnam a white broom star was seen from about 12 November for ten days, but in the west, so whether it was the same comet is open. The object cannot be the supernova of finding 273, whose place was setting in the south at that hour. | read by hand |
| 276 | Did anyone record the supernova that left G292.0+1.8? | *We found no record that fits.* The ages do not agree: the optical knots give 982 BCE, give or take 60 years (Winkler et al. 2009), the X-ray expansion about 2100 to 500 BCE (Aslanidou et al. 2026), and the pulsar's motion any age of about 2,000 years or more (Long et al. 2022), so the date could be as late as the Han dynasty. By our estimate the star reached about magnitude -1.6, with a range from -0.1 to -2.6 (6.2 kpc, 1.9 magnitudes of dust). In 982 BCE its place rose 20 degrees high at Thebes, 13 at Babylon and 11 at Luoyang; at Chang'an it rose 8 degrees in 200 BCE and 7 in 1 CE, where the air takes about two magnitudes. Wilson (2003) says that it was below the Chinese horizon, but does not allow for the turn of the Earth's axis. Tested and rejected: the "fire in the sky" at Babylon on 26 Simanu, about 1020 BCE (June or July, when the place was hidden near the Sun from 10 June to 17 October); the light or bushy star in Ziwei at the end of King Zhao's reign (near the north pole); the guest star southwest of Hu in September 107 CE (the place was below the horizon in the dark); and the "guohuang" star like a torch of about 181 CE (10 to 20 degrees up, for only some ten days; the place never rose above 6). The broom star at the Zhou conquest has no place in the sky, so it cannot be tested, but it is described as a comet with a handle. Emperor Yao's lucky star in the lodge Yi shares the lodge of the supernova, but it comes from an omen text of Han times and is no evidence. In the register we found no other record of 1200 BCE to 200 CE that names this part of the sky and stays there. The oldest window has only a few chronicle lines from China and Babylonia, so their silence means little. Han astronomers did report the supernova of 185, which stood lower, so an explosion after about 200 BCE is less likely. | `research/snr_g292.py` |
| 277 | Are the five Korean sunspots that Lee et al. (2004) list and Yau & Stephenson (1988) lack in the annals? | *One is, two are not sunspots or are misdated, and two we did not find.* The draft of the Gwanghaegun ilgi reports a black spot as large as a pear in the Sun on 17 May 1608, a week after the known one; the clean copy leaves it out. On 7 February 1105 Goryeosa 47 says only that the Sun had no light, with a halo. The spot of 1 April 1152 is probably that of 1 April 1151. We did not find those of 22 May 1660 and 8 May 1720 in the text on Wikisource. We used the list as Vaquero & Vázquez (2009, p. 72) print it, not the paper itself. | not kept |
| 278 | Did any planet come close enough to scatter the comets that the page follows over several visits? | *No for the linked comets. Lexell's comet was scattered, and Hale-Bopp may have been.* A close pass is one within about 0.36 AU of Jupiter, the distance (its Hill radius) at which the planet's pull begins to win over the Sun's. (1) By our calculation Halley, Swift-Tuttle and Pons-Brooks came no nearer to a giant planet than 2.5 Hill radii, and their periods stayed within 68-79, 124-137 and 69-73 years. Tempel-Tuttle passed Saturn at 0.34 AU (0.8 Hill radii) in 1630, and its period stayed at 33-34 years. (2) Ikeya-Zhang's orbit passes within about 0.02 AU of Jupiter's, so it depends on where Jupiter is. With the orbit made to arrive in February 1273, no giant planet came within 1.3 AU of it between 877 and 1661. Before 459 its dates are too uncertain to tell. De Chéseaux's comet was not integrated, for JPL gives only a parabola; its orbit passes within about 0.17 AU of Jupiter's. (3) Lexell's comet passed Jupiter at 0.020 AU in 1767 and, on JPL's orbit, at 0.001 AU in 1779. Our three trial orbits then leave the Solar System, but Ye et al. (2018) followed 10,000 and only 1.8% did, so theirs is the result to use. Comet Brorsen passed Jupiter at 0.05 AU in 1842 and Comet Faye at 0.25 AU in 1816, and both stayed on short orbits. (4) Hale-Bopp passed Jupiter at 0.77 AU in 1996, and its period fell from about 4,270 to 2,400 years. At its visit about 2260 BCE, 3% of 352 trial orbits, weighted by how well they fit the date, pass within a Hill radius of Jupiter, and 2% were not bound to the Sun before it. Marsden and Sekanina & Kracht (2017) had already suggested such a pass, in 2215 BCE. (5) For the other ten long-period comets, the visit that was seen changed their binding to the Sun (1/a) by 3% to 24% with no close pass, and none of 33 trial orbits each is unbound at the visit before. *Could be wrong:* the push of the comets' jets is left out, the planets follow approximate positions, and 33 trials can miss a rare close pass. That planets change these orbits is known, and we did not search the literature for each comet. Added 2026-12-31. | `research/comet_encounters.py` |
| 283 | Could each glow, meteor swarm and comet with an exact day be seen on that day, with the Moon and the Sun where they were? | *Yes for nearly all.* **Glows:** 103 of 1,109 fall within three days of full Moon, where an even spread gives 225 (Korea 37 for 120, China 18 for 26, Europe 35 for 58), as expected if the Moon hid the faint ones and most days are right. A slip of a whole month would not show. **Swarms of meteors:** 28 of 153, as an even spread gives (31). No date can be refused for a bright Moon. **Comets:** of 262 with a named star group, 53 were flagged: too near the Sun, never up in the dark, or never on the side of the sky that the text names. Most are harmless: the text goes on to a later place, the comet was a bright one close to the Sun, or it passed the Sun. Four led to corrections: 1590 (no. 284), 1591 (no. 285), 892 (Hasegawa's Sagittarius is where the Sun was) and August 1382, where the wall of Taiwei was lost in twilight on the Korean day, 19 September, so that day may be a month late. Among entries that name the Moon's age, only the beam of 1466 was wrong (no. 10). | `research/moon_and_sun.py` |
