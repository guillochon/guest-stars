# Could any supernova found before 1990 be a tidal disruption event?

Working report, 27 December 2026. A tidal disruption event (TDE) is the flare made when a massive black hole tears
a star apart. It must lie at the center of its galaxy.

## Short answer

1. **Has anyone looked?** We found no systematic search for TDEs among the supernovae cataloged before 1990, or on
   photographic plates. This is a statement about the searches listed below, not proof that none exists. Work has
   been done on both sides of the gap: TDE searches in digital archives, and reviews of doubtful old supernovae.
2. **Is there a good candidate?** No event can be called a TDE on the present evidence, so the top tier is empty.
   One is worth following up: **SN 1961J**. It lay within the errors at the nucleus of a small galaxy that shows no
   sign of an active nucleus. It reached about M = -19.7, and its spectrum near maximum was reported as a continuum
   with no features at all. A young, luminous type II supernova would fit the same facts. The original spectra and
   the ten Palomar plates, if they survive, could decide it.
3. **SN 1984Z** in NGC 5548 is the one case for which a stellar disruption was already suggested in print. A flare
   of the known active nucleus fits better.

## 1. Literature

### Searches made

- Valency: semantic searches (historical TDEs on plates; old supernovae reclassified as TDEs; TDEs found decades
  before 1990; century-long plate light curves of nuclei; TDE-to-supernova ratios), ten abstract searches (tidal
  disruption with plates, DASCH, Harvard, historical supernovae, misclassified supernovae and similar), two title
  searches, similar papers to 2511.19016 and 2607.11539, and papers citing 1302.5783, 2005.02052 and 1009.1627 (the
  40 most recent of 429).
- SciX: abstract and full-text queries that combine tidal disruption with DASCH, plates, Sonneberg, historical
  supernovae and nuclear supernovae. The full-text query on plates gave 312 hits. We looked through the listed
  titles and opened only the likely ones, so a passing remark in one of them could be missed.
- The bibctl library, and one web search.

### The nearest work

| Work | What it did | Why it is not the search asked about |
|---|---|---|
| [van Velzen et al. 2011](https://arxiv.org/abs/1009.1627), [van Velzen & Farrar 2014](https://arxiv.org/abs/1407.6425) | SDSS Stripe 82: 186 nuclear flares, two TDE candidates | digital data, after 1990 |
| [Zheng et al. 2026](https://arxiv.org/abs/2607.11539) | two TDEs found in SDSS DR7 spectra, called the earliest optical-UV TDEs | spectra from about 2000 on |
| [Quintin et al. 2025](https://arxiv.org/abs/2511.19016) | overlooked nuclear transients in the ZTF archive | from 2018 on |
| [Khabibullin & Sazonov 2014](https://arxiv.org/abs/1407.6284); [Donley et al. 2002](https://scixplorer.org/abs/2002AJ....124.1308D/abstract) | TDEs in ROSAT X-ray data | X-ray, 1990 on |
| [Merritt et al. 2010, AAS abstract](https://scixplorer.org/abs/2010AAS...21540409M/abstract) | earlier light curves of known TDE candidates | checks candidates, does not find new ones |
| [Grindlay 2007](https://arxiv.org/abs/0704.3294) | says that Harvard plates (DASCH) could detect optical flares from TDEs | a prospect, no search reported |
| [Meusinger et al. 2010](https://arxiv.org/abs/1001.2991) | a "nova" of 1992 in M31 is a flaring quasar behind it; a TDE is one of the explanations | one object; the closest precedent in method |
| [Aramyan et al. 2013](https://arxiv.org/abs/1302.5783) | 39 unconfirmed supernovae: 21 real, 2 stars, 4 probable, 12 still unconfirmed | does not test for TDEs |
| [Villarroel et al. 2020](https://arxiv.org/abs/2005.02052) | supernovae in type 1 AGN; sets SN 1984Z aside as unverified | does not test for TDEs |
| Denisenko and others, TNS reports 2021-2026, for example [2022TNSTR.249....1S](https://scixplorer.org/abs/2022TNSTR.249....1S/abstract) | old transients on sky-survey plates | a general search, not for TDEs |

### How many should there be?

- The TDE rate is about 10^2.32 = 210 per Gpc3 per year ([Desai et al. 2026](https://arxiv.org/abs/2611.21731)) and
  the type Ia rate about 23,500 ([Perley et al. 2020](https://arxiv.org/abs/2009.01242)): roughly one TDE for 110
  type Ia supernovae. If TDEs were found as easily as type Ia supernovae, about 750 old supernovae, perhaps half of
  them type Ia, would come with about three TDEs.
- They were not found as easily. Galaxy centers are burned out on photographic plates, which hid events there
  ([Turatto et al. 1989](https://scixplorer.org/abs/1989A%26A...217...79T/abstract) treat a supernova in a nucleus as
  impossible for a typical search to find). Our estimate is therefore of order one or fewer.
- A nuclear position by itself proves little. In a modern sample of 345 rising nuclear events, 223 were classified:
  95% were supernovae and 5 (2.2%) were TDEs ([Dgany et al. 2023](https://arxiv.org/abs/2307.00594)).

## 2. How the candidates were screened

- **List.** 750 supernovae designated before 1990, from the Asiago catalog, Lennarz et al. (2012) and the CBAT list,
  plus about 21 events of 1976-1989 with AT names. Of these, 137 have a discoverer's offset of about 6 arcsec or
  less, or no stated offset, or a catalog position within 3 arcsec of the galaxy.
- **Copied positions.** Many catalog positions are the galaxy's own position, or that position plus the discoverer's
  offset, so they add no information. We used the discoverer's own offset, and the positions that
  [Porter 1993](https://scixplorer.org/abs/1993PASP..105.1250P/abstract) measured on the Palomar plates.
- **Position errors.** For events 15-60 arcsec from the nucleus, the discoverer's offset and an independent position
  differ by a median of 4.1 arcsec (1950-69), 7.9 (1970-79) and 3.9 (1980-89). Offsets of a few arcsec should be
  better than this, but we take **±3 arcsec** for an unmeasured one. Porter's formal errors are 0.3-0.8 arcsec, with
  differences of 0.6 to 2.8 arcsec from other measurements. Porter warns that a supernova blended with its nucleus is
  measured too close to it. One arcsec is 0.6 kpc at z = 0.03, so none of these positions proves that an event was
  nuclear.
- **Magnitudes.** Absolute magnitudes use H0 = 70 and the discovery magnitude, with no extinction correction. Photographic
  estimates near a bright nucleus can be wrong by half a magnitude or more. No absolute magnitude below rests on
  Cadonau & Leibundgut (1990), whose points in our tables have a known problem.
- **Hosts.** NED, SDSS DR16-18 spectra and line measurements, AllWISE (W1-W2 above 0.5 taken as a sign of an AGN),
  Milliquas, NVSS, FIRST, 2RXS, eRASS1, XMM-Newton and Chandra catalogs. Black hole masses are from the SDSS velocity
  dispersion and are good to a factor of about three at best; below 70 km/s they are only indicative.

## 3. Candidates

### Tier 1: probable TDE

None.

### Tier 2: a TDE is a live possibility

**SN 1961J** in MCG +05-38-027 (Sa; z = 0.0317; found by C. E. Kearns at Palomar, first plate 6 June 1961)

| | |
|---|---|
| Position | Discoverer: 1 arcsec W, 1 S, described as nearly on top of the nucleus. Porter: 1.4 arcsec from the nucleus (0.8 W, 1.1 S; formal error 0.4, image confused by the galaxy). That is 0.9 kpc, and consistent with zero |
| Brightness | m(pg) = 16.0, so M = -19.7 |
| Light curve | About constant for some 10 days near maximum. On ten plates from 6 June to 8 July, and gone on 5 August. No plate before it that season |
| Spectrum | "No features whatever in its continuous spectrum" ([Carnegie Year Book 60, p. 71](https://archive.org/details/yearbookcarne60196061carn)). The report does not name the telescope or the dates. It identifies the supernova only by a position, which is within about 12 arcsec of this one |
| Type in catalogs | "II pec". It comes from Zwicky's type III, given to this event (their No. 94) from a partial light curve and colors, by analogy with SN 1961I in NGC 4303 |
| Host | log M* = 9.8, velocity dispersion 48 ± 15 km/s, so a black hole of the order of 10^6 Msun. Weak star formation, no [O III], W1-W2 = 0.06, not in the X-ray or radio catalogs: no sign of an AGN |

*For a TDE:* the position, the luminosity, a featureless spectrum, and a host of the right mass without an AGN.

*Against:* SN 1961I had the same early spectrum and then developed into a type II, according to the next year's
report. A blue, featureless continuum is normal for a young type II supernova. The host still forms stars. Zwicky
describes a strong blue and violet continuum for type III as a class, but we found no published color of SN 1961J
itself. It faded beyond the plates within about 60 days, and most TDEs last longer; how far it faded is not known,
because the nucleus hides a faint source. M = -19.7 is bright for a type II supernova, but not impossible.

*Which fits best:* a luminous type II supernova is somewhat more likely, because such events are far more common. A
type Ia would be expected to show strong features. An AGN flare is unlikely, and a foreground star is unlikely
because of the match with the nucleus and the lack of features.

*What would settle it:* (1) the original spectra in the Carnegie or Palomar plate archive; broad He II 4686 or a
hot continuum that lasts for weeks would point to a TDE, Balmer P Cygni lines to a supernova; (2) the ten 48-inch
plates, scanned and measured by image subtraction, for the light curve and a position good to about 0.3 arcsec;
(3) Hubble imaging in the ultraviolet, for an old supernova's cluster or a surviving faint disk.

*An error to note:* the Asiago catalog gives the host 16,150 km/s. The SDSS spectrum gives 9,490 km/s.

### Separate case: proposed in print, but better explained by an AGN

**SN 1984Z** in NGC 5548 (z = 0.0163)

- [Peterson & Ferland 1986](https://scixplorer.org/abs/1986Natur.324..345P/abstract) reported that between March and
  June 1984 the optical continuum rose by about two thirds and a very broad He II 4686 line rose more than tenfold.
  They called it an accretion event of about 0.8 Msun and mentioned the disruption of a star as a possible source.
  [Terlevich & Melnick 1988](https://scixplorer.org/abs/1988Natur.333..239T/abstract) proposed a supernova instead;
  that is the origin of the catalog entry, which has no discovery report.
- *For a TDE:* it was truly nuclear, and strong broad He II is now a familiar feature of TDEs. The black hole mass
  in the 1986 paper, about 3 x 10^7 Msun, allows one.
- *Against:* NGC 5548 is one of the best-observed variable Seyfert galaxies, and has varied for decades. The rise was
  modest. A change in the normal accretion explains it without a new kind of event.
- *What would settle it:* probably nothing now, though a re-reduction of the 1984 spectra could compare the He II
  profile with those of modern TDEs and of later flares of the same nucleus.

### Tier 3: near the nucleus, but almost nothing else is known

A TDE is not excluded for these, and nothing speaks for one except the position. An ordinary supernova is the
default for each.

| Event | Host | Offset from nucleus | Brightness | For | Against, or missing | Would settle it |
|---|---|---|---|---|---|---|
| 1963T | KUG 0121+337B; no redshift | 0, 0 (discoverer); 0.3 arcsec (Porter, confused by galaxy) | m 17.5 | the best nuclear position in the list | blue, UV-bright, star-forming host, where a core-collapse supernova in the center is natural; one magnitude, no spectrum | host redshift; Palomar plates of 1963 |
| 1966I | PGC 2065, Sc, z 0.0196 | 1 arcsec W (±3) | m 15.5, M -19.2 | small galaxy, W1-W2 = 0.19, no AGN sign | one magnitude, no spectrum; M is normal for type Ia | host spectrum; plates of September 1966 |
| 1967B | CGCG 039-111 NED01, z 0.0278 | 3 arcsec E (±3), 1.7 kpc | m 14.5, M -20.9 | too bright for a normal type Ia; dispersion 73 km/s suggests about 4 x 10^6 Msun; no AGN sign | one magnitude, and an error of one magnitude would remove the excess; star-forming host. We could not read the discovery circular (IAUC 1992) | the Tonantzintla plate; other plates of January 1967 |
| 1954ab | LCRS B115544.5-053917, z 0.119 | 2.9 arcsec in the catalogs, no discoverer's offset found; 6 kpc | m 17.5, M -21.2 | very luminous if the host is right | found years later on sky-survey plates of one date; the offset is large in kpc; magnitude system unclear | the survey plates; host spectrum |
| 1963R | MCG +06-06-064 NED02, S0/a, z 0.0308 | 2.8 arcsec (Porter ±0.6), 1.7 kpc | m 16.8, M -18.9 | early-type host, no AGN sign | probably off the nucleus; normal for type Ia | plates of October 1963 |
| 1950M | NGC 3266, S0, z 0.0059 | 3.6 arcsec (±3), 0.4 kpc | m 14.5, M -17.5 | early-type host | existence still unconfirmed (Aramyan et al. 2013) | any second plate of 1950 |

Thirteen more have offsets under 4 arcsec and no redshift in NED that we could attach to them. The host is often not
securely identified, so even the luminosity is unknown: 1950G, 1952F, 1953H, 1954P, 1956F, 1968C, 1968S, 1971J,
1972A, 1972D, 1972S, 1977E and 1978I. SN 1968C was on plates from 28 February to 4 April 1968 and gone on 24 April;
SN 1971J was found on 24 May 1971 and barely detectable on 26 June. Both fades are ordinary for supernovae. Aramyan
et al. (2013) consider SN 1953H a probable type II. SN 1985U (about 1 arcsec from the galaxy, one magnitude, no redshift) belongs
in this group too. SN 1983F does not: one catalog puts it exactly on the galaxy, but that is the galaxy's position
copied, and the discovery circular puts it about 17 arcsec away.

### Rejected

| Event | Reason |
|---|---|
| 1985Q, Mrk 516 | Found at mag 15, about 4 arcsec S of the nucleus, and reported as apparently type I ([IAUC 4124](https://www.cbat.eps.harvard.edu/iauc/04100/04124.html)); not seen to V = 19 four weeks later ([IAUC 4143](https://www.cbat.eps.harvard.edu/iauc/04100/04143.html)). A fall of 4 mag in 28 days suits neither a TDE nor a type Ia. Turatto et al. (1989) call it suspicious. The host is a Seyfert 1.8 |
| 1960Q | Fell by more than 3 mag in three weeks (Humason et al. 1961), M about -19.3. Unusual, and worth a look as a fast transient, but Porter's position is 4.8 arcsec (4.9 kpc) from the galaxy's center |
| 1962D, 1962N | Porter's positions are 3.8 arcsec (about 2.7 kpc) from the nuclei. For 1962D some catalogs give mag 16.0; the discovery report gives 17.4 |
| 1980P, 1985C, 1960P, 1962B | Near the nucleus, but the spectrum was reported as type I or probably type I |
| 1989C, 1987I, 1989V, 1988U, 1968L | Classified supernovae near nuclei |
| 1988I, 1988Q | Broad hydrogen lines, but 5 arcsec from the nuclei; like the type IIn supernova 1987F |
| 1983aa | A blue object 2.8 arcsec from the quasar 1059+730, off the nucleus |
| 1953A, 1968P, 1971R, 1972T, 1955B, 1985K | Offsets of 4 arcsec or more, or positions that disagree by up to 11 arcsec. 1972T and 1985K are also unconfirmed. If 1968P is at the redshift that NED gives (0.117) it was very luminous, but the SDSS colors suggest 0.03 |
| AT-named events, 1976-1989 | The nearest match to a nucleus is AT 1988ak, 2.8 arcsec from a faint galaxy (m 18.8; estimated redshift 0.4 for the galaxy, whose infrared color suggests an AGN). All others are 6 arcsec or more from the matched galaxy, or have no match |

## 4. What to do next, in order of value

1. Ask the Carnegie Observatories and Palomar archives for the spectra and direct plates of SN 1961J (1950 position
   16h 09m 47.55s, +29° 42' 00.8"), June-August 1961.
2. Ask for the plates of 1963T, 1966I and 1963R at the same time. Image subtraction would test all four positions.
3. Take a spectrum of the host of 1963T for a redshift.
4. For a real search, start from plates and not from the catalogs: the catalogs are biased against nuclei. A search
   of digitized plates (DASCH, APPLAUSE) for single, months-long flares of inactive nuclei brighter than about
   mag 15 appears not to have been published.

## 5. What was not checked

- No plate was examined and no DASCH or APPLAUSE light curve was requested.
- SIMBAD, HyperLeda and the CDS copy of VizieR did not answer; the Harvard mirror, NED and SDSS were used. A search
  of DESI redshifts failed.
- Modern variability of the hosts (ZTF, NEOWISE) was not checked. An AGN that varies without the usual infrared color
  or lines would be missed. The X-ray and radio catalogs are shallow, so a missing entry is a weak limit.
- Terlevich & Melnick (1988) and IAUC 1992 were not read in full. The source of the label "II pec" is our inference
  from Zwicky's type III and from Ciatti (1978), who lists SN 1961J with that type.
- Events with a firm spectral type were set aside on the strength of the catalogs. A nuclear event wrongly typed as
  type II in a catalog without comment would be missed.
- Events more than about 6 arcsec from the nucleus by the discoverer's measure were not examined, though errors of
  that size occur, especially in the 1970s.

## Main sources

Palomar search reports: [1960](https://scixplorer.org/abs/1961PASP...73..175H/abstract),
[1961](https://scixplorer.org/abs/1962PASP...74..215H/abstract),
[1962](https://scixplorer.org/abs/1963PASP...75..236Z/abstract),
[1963](https://scixplorer.org/abs/1964PASP...76..325Z/abstract),
[1966](https://scixplorer.org/abs/1967PASP...79..456Z/abstract),
[1968](https://scixplorer.org/abs/1969PASP...81..224Z/abstract).
[Kowal & Sargent 1971](https://scixplorer.org/abs/1971AJ.....76..756K/abstract), list of supernovae since 1885.
Zwicky 1965, "Supernovae", in *Stellar Structure* (ed. Aller & McLaughlin), pp. 402-407, on type III.
Ciatti 1978, Mem. S.A.It., p. 346. Carnegie Institution of Washington Year Books
[60](https://archive.org/details/yearbookcarne60196061carn), pp. 70-71, and
[61](https://archive.org/details/yearbookcarne61196162carn), p. 19. Catalogs: Asiago (VizieR B/sn),
[Lennarz et al. 2012](https://scixplorer.org/abs/2012A%26A...538A.120L/abstract).
