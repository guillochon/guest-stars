"""One picture of the catalog's numbers, for a post on X: social/infographic.png, and its alt text beside it.

``egs infographic`` rebuilds the page, counts what it holds and photographs a small HTML sheet with headless
Chrome. The colors, fonts, icons and names come from the page, so the picture follows the site.
Every number and label is computed; nothing here needs an edit when the catalog grows.
"""
from __future__ import annotations

import csv
import datetime
import html
import json
import os
import re
import shutil
import subprocess
import tempfile
import time
from collections import Counter
from pathlib import Path

from . import DATA, ROOT
from .parts import PALETTE
from .timeline import PAGE, REGIONS, SITE, TYPE_LABEL, build, region, unpack, yr

W, H, SCALE = 1080, 1350, 2  # 4:5, the tallest shape that X shows whole in the feed
FIRST = -700  # the chart starts here: earlier entries have no firm date
STACK = ["japan", "china", "korea", "rome", "americas", "meso", "oceania"]  # bottom up, as on the page
BROWSERS = ["chrome", "google-chrome", "chromium", "C:/Program Files/Google/Chrome/Application/chrome.exe",
            "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"]


def century(y: int) -> int:
    """1 for 1-100 CE, -1 for 100-1 BCE; there is no century 0."""
    return (y - 1) // 100 + 1 if y > 0 else y // 100


def ordinal(n: int) -> str:
    return f"{n}{'th' if n % 100 in (11, 12, 13) else {1: 'st', 2: 'nd', 3: 'rd'}.get(n % 10, 'th')}"


def findings() -> dict[int, str]:
    """The number of each entry in FINDINGS.md and its first paragraph, which grades it and says if it was known."""
    text = (ROOT / "FINDINGS.md").read_text(encoding="utf-8")
    found = re.findall(r"^### (\d+)\. .*\n+((?:.+\n)+)", text, re.M)
    return {int(n): " ".join(p.split("\n- ")[0].split()) for n, p in found}


def is_new(status: str) -> bool:
    """A finding that we grade strong, firm or likely, and that nobody published before us as far as we know."""
    return bool(re.match(r"\*+(Strong|Firm|Likely)\b", status)
                and not re.search(r"\bknown in\b|\bis known\b|was known\b|answer is old|\balready\b|not ours|not a discovery", status, re.I))


def highlights() -> list[dict]:
    """The findings that the picture names, from data/highlights.csv: number in FINDINGS.md, year and one line."""
    with (DATA / "highlights.csv").open(encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def stats(page: str) -> dict:
    """Everything the picture shows, counted from the built page."""
    packed = json.loads(re.search(r'<script type="application/json" id="data">(.*?)</script>', page, re.S).group(1))
    events = unpack(packed)
    arcs = json.JSONDecoder().raw_decode(page, page.index("const ARCS = ") + len("const ARCS = "))[0]
    records = [e for e in events if not e.get("computed")]
    seen_in = [{region(c) for c in e["cultures"]} for e in records]
    by_century: dict[int, Counter] = {}
    for e, rs in zip(records, seen_in):
        by_century.setdefault(century(e["year"]), Counter()).update(rs)
    # Halley's comet: the unbroken run of recorded returns that ends with the last one.
    halley = []
    for p in reversed(next(a for a in arcs if a["name"] == "1P/Halley")["pts"]):
        if events[p["i"]].get("computed"):
            break
        halley.insert(0, events[p["i"]]["year"])
    return {
        "records": len(records),
        "cultures": len({c for e in records for c in e["cultures"]}),
        "shared": sum(len(rs) > 1 for rs in seen_in),
        "citations": sum(len(e["cites"]) for e in records),
        "new": sum(map(is_new, findings().values())),
        "types": Counter(e["type"] for e in records),
        "regions": Counter(r for rs in seen_in for r in rs),
        "centuries": by_century,
        "events_in": Counter(century(e["year"]) for e in records),
        "halley": halley,
        # before the telescope (1609), so each of these was seen with the naked eye
        "supernovae": [e["year"] for e in records if e["type"] == "supernova" and e["grade"] == "confirmed" and e["year"] < 1609],
    }


def chart(s: dict) -> str:
    """Records per century as stacked columns, with the returns of Halley's comet and the supernovae on the same axis."""
    w, left, right, top, plot = 968, 52, 4, 10, 226
    base = top + plot
    x = lambda y: left + ((y if y < 0 else y - 1) - FIRST) / (1900 - FIRST) * (w - left - right)
    cols = {c: n for c, n in s["centuries"].items() if century(FIRST) <= c <= 19}
    most = max(sum(n.values()) for n in cols.values())
    step = next(k * 10 ** p for p in range(9) for k in (1, 2, 5) if most / (k * 10 ** p) <= 5)
    high = max(most * 1.04, step)
    out = []
    for v in range(0, int(high) + 1, step):
        y = base - v / high * plot
        out.append(f'<path class="grid" d="M{left},{y:.1f}H{w - right}"/><text x="{left - 9}" y="{y + 6:.1f}" text-anchor="end">{v:,}</text>')
    for c, n in sorted(cols.items()):
        a = x(c * 100 if c < 0 else c * 100 - 99)
        wide, y = (w - left - right) / ((1900 - FIRST) / 100), base
        bw = wide - 7
        parts = [k for k in STACK if n[k]]
        for k in parts:
            h = n[k] / high * plot
            r = min(4, h) if k == parts[-1] else 0
            gap = 1.5 if k != parts[-1] and h > 3 else 0  # a line of the ground between two parts
            out.append(f'<path fill="var(--c-{k})" d="M{a + 3.5:.1f},{y:.1f}v{-(h - r - gap):.1f}q0,{-r:.1f} {r:.1f},{-r:.1f}h{bw - 2 * r:.1f}'
                       f'q{r:.1f},0 {r:.1f},{r:.1f}v{h - r - gap:.1f}z"/>')
            y -= h
    for y in [-500, -250, 1, 250, 500, 750, 1000, 1250, 1500, 1750]:
        out.append(f'<path class="grid" d="M{x(y):.1f},{base}v7"/><text x="{x(y):.1f}" y="{base + 27}" text-anchor="middle">{yr(y) if y <= 1 else y}</text>')
    y, f, l = base + 58, s["halley"][0], s["halley"][-1]
    out.append(f'<path class="grid" d="M{left},{y}H{w - right}"/>')
    out += [f'<circle cx="{x(v):.1f}" cy="{y}" r="14" fill="var(--panel)"/>'
            f'<use href="#i-comet" x="{x(v) - 12:.1f}" y="{y - 12}" width="24" height="24"/>' for v in s["halley"]]
    out.append(f'<text class="row" x="{left}" y="{y + 37}">Halley’s comet: {len(s["halley"])} recorded returns in a row, {yr(f)} to {l}</text>')
    y += 68
    out.append(f'<path class="grid" d="M{left},{y}H{w - right}"/>')
    # A dot at each supernova's year; the labels below are spread until they are legible, and a line ties each to its dot.
    at = [x(v) for v in s["supernovae"]]
    for _ in range(200):
        for i in range(len(at) - 1):
            if (push := (50 - at[i + 1] + at[i]) / 2) > 0:
                at[i], at[i + 1] = at[i] - push, at[i + 1] + push
    for v, a in zip(s["supernovae"], at):
        out.append(f'<path class="tie" d="M{x(v):.1f},{y}L{a:.1f},{y + 20}"/><circle cx="{x(v):.1f}" cy="{y}" r="7" fill="var(--panel)"/>'
                   f'<circle cx="{x(v):.1f}" cy="{y}" r="5" fill="currentColor"/><text x="{a:.1f}" y="{y + 37}" text-anchor="middle">{v}</text>')
    out.append(f'<text class="row" x="{left}" y="{y + 37}">Supernovae before the telescope</text>')
    return f'<svg class="chart" viewBox="0 0 {w} {y + 44}" width="{w}">{"".join(out)}</svg>'


def peak(s: dict) -> tuple[int, int, str, int]:
    """The century with the most records, their number, its leading region and that region's share in percent."""
    c, n = s["events_in"].most_common(1)[0]
    k, v = s["centuries"][c].most_common(1)[0]
    return c, n, REGIONS[k], round(100 * v / n)


def sheet(s: dict, day: datetime.date) -> str:
    symbols = "".join(re.findall(r'<symbol id="[ir]-.*?</symbol>', PAGE, re.S))
    fonts = re.search(r'<link href="https://fonts[^>]*>', PAGE).group(0)
    light = re.search(r":root \{(.*?)\}", PALETTE, re.S).group(1)
    dark = re.search(r':root\[data-theme="dark"\] \{(.*?)\}', PALETTE, re.S).group(1)
    icon = lambda i, c: f'<svg class="icon" viewBox="0 0 24 24" style="color:{c}"><use href="#{i}"/></svg>'
    tile = lambda n, label: f"<div><b>{n:,}</b><span>{label}</span></div>"
    regions = "".join(f'<li>{icon("r-" + k, f"var(--c-{k})")}<span>{html.escape(REGIONS[k])}</span><i>{n:,}</i></li>'
                      for k, n in s["regions"].most_common())
    most = max(s["types"].values())
    types = "".join(f'<li>{icon("i-" + k, "var(--accent)")}<div><p><span>{html.escape(TYPE_LABEL[k])}</span><i>{n:,}</i></p>'
                    f'<em style="width:{100 * n / most:.2f}%"></em></div></li>' for k, n in s["types"].most_common())
    undated = sum(v for k, v in s["events_in"].items() if k < century(FIRST))
    early = f"; {undated} entries before {yr(FIRST)} are left out" if undated else ""
    news = "".join(f"<li><b>{html.escape(h['when'])}</b><span>{html.escape(h['text'])}</span></li>" for h in highlights())
    c, n, who, share = peak(s)
    return f"""<!DOCTYPE html><html><head><meta charset="utf-8">{fonts}<style>
:root {{ {light} {dark} }}
* {{ box-sizing: border-box; margin: 0; padding: 0; }}
html, body {{ width: {W}px; height: {H}px; overflow: hidden; }}
body {{ background: var(--paper); color: var(--ink); font: 20px/1.3 var(--body); padding: 34px 32px 26px; display: flex; flex-direction: column; justify-content: space-between; }}
ul {{ list-style: none; }} i, em {{ font-style: normal; }}
header {{ display: flex; justify-content: space-between; align-items: flex-end; padding: 0 4px; }}
h1 {{ font: 400 76px/1 var(--display); }}
header p {{ font: italic 27px/1.25 var(--display); color: var(--muted); text-align: right; }}
h2 {{ font: italic 400 29px/1.2 var(--display); }}
.tiles {{ display: grid; grid-template-columns: 1.25fr .8fr 1.35fr 1.2fr; gap: 26px; padding: 0 4px; }}
.tiles b {{ display: block; font: 400 58px/1 var(--body); }}
.tiles span {{ display: block; color: var(--muted); line-height: 1.2; margin-top: 4px; }}
.tiles div:first-child b {{ color: var(--accent); }}
.frame {{ background: var(--panel); border: 1px solid var(--ink); box-shadow: 0 0 0 3px var(--paper), 0 0 0 4px var(--ink); margin: 0 4px; padding: 16px 20px 12px; }}
.frame h2 small {{ font: 400 20px var(--body); color: var(--muted); margin-left: 12px; }}
.icon {{ width: 25px; height: 25px; flex: none; }}
.regions {{ display: flex; flex-wrap: wrap; gap: 5px 26px; margin: 10px 0 2px; }}
.regions li {{ display: flex; align-items: center; gap: 8px; }}
.regions i {{ color: var(--muted); }}
.chart {{ display: block; color: var(--accent); overflow: visible; }}
.chart text {{ font: 18px var(--body); fill: var(--muted); }}
.chart text.row {{ font-size: 20px; fill: var(--ink); }}
.grid {{ stroke: var(--rule); fill: none; }} .tie {{ stroke: var(--muted); fill: none; }}
.types {{ display: grid; grid-template-columns: 1fr 1fr; grid-template-rows: repeat({-(-len(s["types"]) // 2)}, auto); grid-auto-flow: column; gap: 4px 44px; padding: 0 4px; }}
.types li {{ display: flex; align-items: center; gap: 14px; }}
.types .icon {{ width: 29px; height: 29px; }}
.new {{ padding: 0 4px; }}
.new h2 small {{ font: 400 20px var(--body); color: var(--muted); margin-left: 12px; }}
.new ul {{ display: grid; grid-template-columns: 1fr 1fr; grid-template-rows: repeat({-(-len(highlights()) // 2)}, auto); grid-auto-flow: column; gap: 8px 30px; margin-top: 8px; }}
.new li {{ display: flex; gap: 14px; line-height: 1.22; }}
.new li b {{ flex: none; width: 54px; font-weight: 400; color: var(--accent); }}
.types div {{ flex: 1; }} .types p {{ display: flex; justify-content: space-between; }}
.types em {{ display: block; height: 7px; min-width: 3px; background: var(--accent); border-radius: 0 4px 4px 0; margin-top: 2px; }}
footer {{ display: flex; justify-content: space-between; align-items: flex-end; text-align: right; padding: 0 4px; color: var(--muted); font-size: 17px; }}
footer b {{ font: 400 24px var(--body); color: var(--ink); }}
</style></head><body><svg width="0" height="0" style="position:absolute">{symbols}</svg>
<header><h1>Guest stars</h1><p>Sights in the sky,<br>recorded up to 1900</p></header>
<section class="tiles">{tile(s["records"], "records of comets, new stars and other sights")}{tile(s["cultures"], "cultures that recorded them")}{tile(s["shared"], "events recorded in two or more regions")}{tile(s["citations"], "citations, each with a link")}</section>
<section class="frame"><h2>Records by century <small>The {ordinal(abs(c))} century{" BCE" if c < 0 else ""} has the most: {n:,}, of which {share}% are from {html.escape(who)}.</small></h2>
<ul class="regions">{regions}</ul>{chart(s)}</section>
<section class="new"><h2>New in this catalog <small>{s["new"]} findings of our own, in none of the sources we read. Not yet peer reviewed.</small></h2>
<ul>{news}</ul></section>
<ul class="types">{types}</ul>
<footer><b>{SITE.split("//")[1].strip("/")}</b><span>{day.day} {day:%B %Y}. Counts follow what survives and what we have read.<br>In the chart, an event counts once for each region{early}.</span></footer>
</body></html>"""


def alt_text(s: dict) -> str:
    """A description for readers who cannot see the picture. X allows 1,000 characters."""
    c, n, who, share = peak(s)
    kinds = ", ".join(f"{TYPE_LABEL[k].lower()} {v:,}" for k, v in s["types"].most_common())
    places = ", ".join(f"{REGIONS[k]} {v:,}" for k, v in s["regions"].most_common())
    return (f"Infographic of the Guest stars catalog: {s['records']:,} records of sights in the sky up to 1900, from "
            f"{s['cultures']} cultures, with {s['citations']:,} linked citations. {s['shared']:,} were recorded in two or more regions. "
            f"By kind: {kinds}. By region: {places}. "
            f"The {ordinal(abs(c))} century{' BCE' if c < 0 else ''} has the most records, {n:,}, of which {share}% are from {who}. "
            f"Halley's comet was recorded at {len(s['halley'])} returns in a row, {yr(s['halley'][0])} to {s['halley'][-1]}. "
            f"Supernovae seen before the telescope: {', '.join(map(str, s['supernovae']))}. "
            f"New: {s['new']} findings of our own, not yet peer reviewed.")


def photograph(browser: str, page: str, dest: Path, limit: float = 180) -> None:
    """Save a picture of the page. On a busy computer the browser can linger long after it, so we do not wait for its exit."""
    with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as tmp:
        src, shot = Path(tmp) / "sheet.html", Path(tmp) / "shot.png"
        src.write_text(page, encoding="utf-8")
        whole = lambda: shot.exists() and shot.read_bytes().endswith(b"IEND\xaeB`\x82")  # the last bytes of every PNG
        # The time budget lets the web fonts arrive before the picture is taken.
        p = subprocess.Popen([browser, "--headless=new", "--disable-gpu", f"--user-data-dir={Path(tmp) / 'profile'}", "--hide-scrollbars",
                              "--no-first-run", f"--window-size={W},{H}", f"--force-device-scale-factor={SCALE}",
                              "--virtual-time-budget=15000", f"--screenshot={shot}", src.as_uri()],
                             stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        end = time.monotonic() + limit
        while p.poll() is None and not whole() and time.monotonic() < end:
            time.sleep(0.2)
        if p.poll() is None:  # close the browser that we started, with its helpers
            if os.name == "nt":
                subprocess.run(["taskkill", "/T", "/F", "/PID", str(p.pid)], capture_output=True)
            else:
                p.kill()
            p.wait()
        if not whole():
            raise SystemExit(f"{browser} took no picture")
        shutil.copyfile(shot, dest)  # only now, so that an old picture is replaced by a whole one


def draw() -> Path:
    browser = next((b for b in map(shutil.which, BROWSERS) if b), None)
    if not browser:
        raise SystemExit("egs infographic needs Chrome or Chromium to draw the picture")
    s = stats(build().read_text(encoding="utf-8"))
    dest = ROOT / "social" / "infographic.png"
    dest.parent.mkdir(exist_ok=True)
    photograph(browser, sheet(s, datetime.date.today()), dest)
    dest.with_suffix(".txt").write_text(alt_text(s) + "\n", encoding="utf-8", newline="\n")
    print(f"{W * SCALE} x {H * SCALE} -> {dest}, with alt text in {dest.with_suffix('.txt').name}")
    return dest
