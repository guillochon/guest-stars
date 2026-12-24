"""Which of the register's sources can we show an excerpt of? A census by copyright status, under United States law.

Reads out/timeline/guest-stars.csv, writes research/source_rights.csv and prints the counts. A guide for planning, not legal advice.
Open licenses come from OpenAlex and DataCite, edition dates from archive.org; `--fetch` asks them again (about a minute).
Run: python research/copyright_census.py work/rights [--fetch]

Groups:  free = the page we link was published before 1931, or is an open transcription of such a text
         old text = the words are old and free, but the linked edition or website is modern, undated or not checked
         open = Creative Commons or public-domain license;  open, limits = the same, noncommercial or no changes
         check = published in the United States 1931-1963: free unless the copyright was renewed
         protected = in copyright, so an excerpt would rest on fair use;  ours = our own calculation
"""
import csv
import json
import re
import sys
import time
import urllib.parse as q
import urllib.request as u
from collections import Counter, defaultdict
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
CACHE = Path(sys.argv[1]) / "meta.json"
CUTOFF = 1931  # on 1 January 2026 the works of 1930 became free in the United States
ROWS = list(csv.DictReader(open("out/timeline/guest-stars.csv", encoding="utf-8")))
USES = []
for r in ROWS:
    names, links = [x.strip() for x in r["sources"].split(";")], [x.strip() for x in re.split(r"\s;\s", r["source_urls"])]
    assert len(names) == len(links), r["event"]
    USES.append(list(zip(names, links)))


def get(url):
    time.sleep(.3)
    return json.load(u.urlopen(u.Request(url, headers={"User-Agent": "research-script/1.0"}), timeout=60))


def fetch():
    urls = {q.unquote(b) for ev in USES for _, b in ev}
    pick = lambda pat: sorted({m[1] for x in urls if (m := re.match(pat, x))})
    parts = lambda xs, n: [xs[i:i + n] for i in range(0, len(xs), n)]
    dois = [d.lower() for d in pick(r"https?://doi\.org/(.+)") if "," not in d and "|" not in d]
    out = dict(oa=[], ia=[], ax=[])
    for c in parts(dois, 40):
        out["oa"] += get("https://api.openalex.org/works?per-page=50&select=doi,best_oa_location,primary_location&filter=doi:" + q.quote("|".join(c), safe="|/:()."))["results"]
    for c in parts(pick(r"https?://archive\.org/\w+/([^/?#]+)"), 40):
        out["ia"] += get("https://archive.org/advancedsearch.php?" + q.urlencode([("q", "identifier:(%s)" % " OR ".join('"%s"' % i for i in c)), ("rows", 100), ("output", "json")] + [("fl[]", f) for f in ("identifier", "date", "year")]))["response"]["docs"]
    for c in parts([re.sub(r"v\d+$", "", x) for x in pick(r"https?://arxiv\.org/(?:abs|pdf)/([^?#]+?)(?:\.pdf)?$")], 25):
        out["ax"] += [dict(id=y["id"], rights=y["attributes"].get("rightsList")) for y in get("https://api.datacite.org/dois?page[size]=50&query=" + q.quote(" OR ".join('doi:"10.48550/arxiv.%s"' % i for i in c)))["data"]]
    CACHE.parent.mkdir(parents=True, exist_ok=True)
    CACHE.write_text(json.dumps(out, ensure_ascii=False), encoding="utf-8")


if "--fetch" in sys.argv or not CACHE.exists():
    fetch()
M = json.loads(CACHE.read_text(encoding="utf-8"))
IA = {x["identifier"]: str(x.get("date") or x.get("year") or "")[:4] for x in M["ia"]}
LIC = {}
for x in M["oa"]:
    LIC[x["doi"].lower().replace("https://doi.org/", "")] = next((l["license"] for l in (x.get("best_oa_location"), x.get("primary_location")) if l and l.get("license")), None)
for x in M["ax"]:
    LIC["arxiv:" + x["id"].lower().replace("10.48550/arxiv.", "")] = "".join(re.findall(r"creativecommons\.org/(?:licenses|publicdomain)/([a-z-]+)", str(x["rights"]))[:1]) or None

# modern works and databases that are cited without a year
MODERN = set("""Yau|Siscoe|Stephenson|Hoffmann|Zhao|Yang|Liu|Sicoli|van Gent|Neuhäuser|Aldana|Sarma|Basurah|Bortle|GCVS|HAO n.d.|Inseki-japan n.d.|Wood n.d.|Glenbow Museum n.d.|
Astronomia: Eclipses e Trânsitos|SAA|ADART|CBAT nova list|CBAT supernova list|Nihon temmon shiryo|Dai Nihon yashi|Religious Chronicle (ABC|K.|Meteoritical Bulletin Database (Nogata)|
Meteoritical Bulletin Database (Jalandhar)|Meteoritical Bulletin Database (Veramin)""".replace("\n", "").split("|"))
FEDERAL = {"JPL Horizons", "JPL Small-Body Database", "Howard 1960a"}  # works of the United States government
US_BOOKS = {"Beckwith 1937", "Hyde 1937", "Powers 1963", "Smith 1960", "Miller 1955", "Howard 1960b"}
MODERN_OPEN = {"Fischer et al. 2025": "cc-by"}  # linked by its ADS code; license from OpenAlex
# in the National Diet Library of Japan: printed editions of before 1931; the other titles there were not checked
NDL_OLD = {"Dainihonshi", "Koji ruien", "Nochikagami", "Meigetsuki", "Fuso ryakki", "Gyokuyo", "Kikki"}
FREE_HOSTS = ("wikisource.org", "psrl.csu.ru", "gutenberg.org", "newadvent.org", "tertullian.org", "boe.es", "commons.wikimedia.org")


def work(name):
    """The work that a citation belongs to: the name without book, page or number."""
    a = re.sub(r"(?:,| nos?\b| [Aa]pps?\.| pp?\.).*", "", name)
    return a if re.search(r"\b1[4-9]\d\d|20\d\d", a) else re.sub(r"\s+[\d/\-–.]+.*$", "", a)


def license_group(l):
    if not l or l in ("other-oa", "publisher-specific-oa"):
        return None
    return "open, limits" if re.search(r"n[cd]", l) else "open"


def status(name, url):
    w, url = work(name), q.unquote(url)
    if w in MODERN_OPEN:
        return "open", MODERN_OPEN[w]
    host = q.urlparse(url).netloc
    if name.startswith("our "):
        return "ours", "our own"
    if w in FEDERAL:
        return "free", "United States government work"
    if w == "Wikipedia":
        return "open", "cc-by-sa"
    m = re.search(r"\b(1[4-9]\d\d|20\d\d)[a-z]?\b", w)
    year = int(m[1]) if m else None
    lic = LIC.get(url.split("doi.org/")[-1].lower()) if "doi.org/" in url else LIC.get("arxiv:" + re.sub(r"v\d+$", "", re.sub(r".*/(?:abs|pdf)/|\.pdf$", "", url)).lower()) if "arxiv.org" in url else None
    if not year and (m := re.search(r"\((1[4-9]\d\d|20\d\d)\)$", name)):  # a journal cited by volume, with the year at the end
        year = int(m[1])
    if year and year < CUTOFF:
        return "free", "published %d" % year
    if year or w in MODERN:
        if license_group(lic):
            return license_group(lic), lic
        if year and year < 1964 and (re.search(r"/abs/\d{4}(?:BHarO|AnHar|HarCi|HarAC|PASP|ApJ|AJ\.|PA\.|PNAS)|doi\.org/10\.(?:1086|1029)/", url) or w in US_BOOKS):
            return "check", "United States, %d" % year
        return "protected", "published %s" % (year or "after 1930")
    # from here on: old works cited by title or author
    m = re.search(r"archive\.org/\w+/([^/?#]+)", url)
    if m and IA.get(m[1], "").isdigit():
        y = int(IA[m[1]])
        return ("free", "edition of %d" % y) if y < CUTOFF else ("old text", "linked copy dated %d" % y)
    if m:
        return "old text", "linked copy undated"
    if any(host.endswith(h) for h in FREE_HOSTS):
        return "free", "open copy at " + host
    if "github.com/kanripo" in url or w in NDL_OLD:
        return "free", "Kanseki Repository, CC BY-SA" if "kanripo" in url else "edition of before 1931"
    m = re.search(r"mgh_ss_(rer_germ_)?(\d+)/", url)  # later volumes, and the new series, are of 1931 and after
    if "dmgh.de" in host and "n_s" not in url and (int(m[2]) <= (58 if m[1] else 32) if m else re.search(r"mgh_(?:ss|auct|epp|ll|poetae)", url)):
        return "free", "Monumenta Germaniae Historica, old series"
    if license_group(lic):
        return license_group(lic), lic
    return "old text", "linked at " + host


ORDER = ["free", "open", "open, limits", "old text", "check", "protected", "ours"]
if __name__ == "__main__":
    cites = Counter(x for ev in USES for x in ev)
    by = defaultdict(Counter)
    why = {}
    for (a, b), n in cites.items():
        s = status(a, b)
        by[work(a)][s[0]] += n
        why.setdefault((work(a), s[0]), (s[1], a, b))
    doc = {w: min(c, key=ORDER.index) for w, c in by.items()}  # a work linked in several copies takes its freest one
    with open("research/source_rights.csv", "w", encoding="utf-8", newline="") as f:
        o = csv.writer(f)
        o.writerow(["work", "status", "reason", "citations", "example", "url"])
        for w in sorted(doc, key=lambda w: (-sum(by[w].values()), w)):
            o.writerow([w, doc[w], why[w, doc[w]][0], sum(by[w].values()), *why[w, doc[w]][1:]])
    D, C = Counter(doc.values()), Counter()
    for w, c in by.items():
        C[doc[w]] += sum(c.values())
    nd, nc = len(doc) - D["ours"], sum(C.values()) - C["ours"]
    print("%d works, %d citations (our own calculations left out)" % (nd, nc))
    for s in ORDER[:-1]:
        print("  %-13s %4d works %5.1f%%   %5d citations %5.1f%%" % (s, D[s], 100 * D[s] / nd, C[s], 100 * C[s] / nc))
    sets = [{doc[work(a)] for a, _ in ev} for ev in USES]
    A, B = {"free", "open", "open, limits"}, {"free", "open", "open, limits", "old text"}
    n = len(sets)
    print("events: %d; with a source free as linked %.1f%%; with old text too %.1f%%; only protected or to check %.1f%%" % (
        n, 100 * sum(bool(s & A) for s in sets) / n, 100 * sum(bool(s & B) for s in sets) / n, 100 * sum(not s & B and bool(s - {"ours"}) for s in sets) / n))
    for t in ("supernova", "nova"):
        z = [s for s, r in zip(sets, ROWS) if r.get("type") == t]
        if z:
            print("  %s: %d; free as linked %d; with old text %d" % (t, len(z), sum(bool(s & A) for s in z), sum(bool(s & B) for s in z)))
    top = Counter()
    for s, ev in zip(sets, USES):
        if not s & B:
            top.update({work(a) for a, _ in ev if doc[work(a)] in ("protected", "check")})
    print("events without a free source cite most often:", top.most_common(12))
