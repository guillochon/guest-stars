"""The parts that the timeline and the page of excerpts share: the colors, and how an excerpt is drawn."""

PALETTE = r""":root {
  --paper: #d9e1d6;
  --panel: #e6ece1;
  --ink: #14202a;
  --muted: #4a5a58;
  --rule: #9daca3;
  --accent: #8a5f12;
  --link: #c07c00;
  --rubric: #243f86;
  --lead: #b0490c;
  --c-china: #b4271b;
  --c-korea: #17694f;
  --c-meso: #2e62b8;
  --c-rome: #772c84;
  --c-japan: #0b6f80;
  --c-americas: #56690f;
  --c-oceania: #87501f;
  --display: "IM Fell DW Pica", "Gentium Book Plus", Georgia, serif;
  --caps: "IM Fell DW Pica SC", "IM Fell DW Pica", Georgia, serif;
  --body: "Gentium Book Plus", "Iowan Old Style", Georgia, serif;
}
@media (prefers-color-scheme: dark) {
  :root:not([data-theme="light"]) {
    color-scheme: dark;
    --paper: #0b1716; --panel: #10211f; --ink: #e2e9da; --muted: #93a69c; --rule: #2c4641;
    --accent: #dcb15c; --link: #ffd23c; --rubric: #9fb8f5; --lead: #f0a15a;
    --c-china: #ff8466; --c-korea: #5fd0a5; --c-meso: #86aaf7; --c-rome: #d79be3; --c-japan: #4fcfe4; --c-americas: #bfd46a; --c-oceania: #e0a878;
  }
}
:root[data-theme="dark"] {
  color-scheme: dark;
  --paper: #0b1716; --panel: #10211f; --ink: #e2e9da; --muted: #93a69c; --rule: #2c4641;
  --accent: #dcb15c; --link: #ffd23c; --rubric: #9fb8f5; --lead: #f0a15a;
  --c-china: #ff8466; --c-korea: #5fd0a5; --c-meso: #86aaf7; --c-rome: #d79be3; --c-japan: #4fcfe4; --c-americas: #bfd46a; --c-oceania: #e0a878;
}
"""

RECS_CSS = r""".recs { border-top: 1px solid var(--rule); padding-top: 12px; }
.recs h4 { margin: 0 0 8px; font-family: var(--display); font-style: italic; font-weight: 400; font-size: 23px; line-height: 1.2; }
.recs h4 small { font-family: var(--body); font-style: normal; font-size: 14px; color: var(--muted); }
.recs .open.tall { display: grid; grid-template-columns: auto minmax(0, 1fr); gap: 18px; align-items: start; }
.recs .shot { position: relative; display: block; padding: 0; border: 1px solid var(--rule); background: #fff; cursor: zoom-in; line-height: 0; font: inherit; width: 100%; }
.recs .tall .shot { width: auto; }
.recs .shot img, .bigshot img { display: block; width: 100%; height: auto; }
.recs .tall .shot img { width: auto; height: 460px; }
.recs .shot:focus-visible { outline: 2px solid var(--rubric); outline-offset: 2px; }
/* An excerpt and its marker on the world map share one highlight: the chosen excerpt always, another while the pointer is on either. */
.recs .other[aria-pressed=true], .recs .other.hot, .recs .other:focus-visible { outline: 3px solid var(--link); outline-offset: 0; border-color: transparent; }
.recs .open.hot .shot, .recs .open.hot .held { outline: 3px solid var(--link); outline-offset: 2px; }
.worldmap .ring { fill: none; stroke: none; }
.worldmap .mark.on .ring, .worldmap .mark.hot .ring { stroke: var(--link); }
.worldmap .hit { fill: transparent; stroke: none; }
.recs .shot i, .bigshot i { position: absolute; background: #ffd23c; opacity: .42; mix-blend-mode: multiply; border-radius: 2px; pointer-events: none; }
.recs .words > * { margin: 0 0 9px; max-width: none; }
.recs .open:not(.tall) .words { margin-top: 10px; }
.recs .orig { font-size: 16px; line-height: 1.6; }
.recs .orig[lang=zh], .recs .orig[lang=ja] { font-family: "Songti SC", "Noto Serif CJK SC", SimSun, "Yu Mincho", serif; font-size: 17px; }
.recs .orig[lang=fa] { font-size: 19px; direction: rtl; text-align: right; }
.recs mark { background: color-mix(in srgb, #ffd23c 45%, transparent); color: inherit; padding: 0 1px; }
.recs .lab { font-family: var(--caps); font-size: 13px; letter-spacing: .06em; color: var(--rubric); margin-right: 6px; }
.recs .cred { font-size: 14px; line-height: 1.4; color: var(--muted); border-top: 1px dotted var(--rule); padding-top: 7px; }
.recs .cred b { color: var(--ink); }
.recs .others { display: grid; grid-template-columns: repeat(auto-fill, minmax(150px, 1fr)); gap: 10px; margin: 0 0 16px; }
.recs .other { display: flex; flex-direction: column; text-align: left; padding: 0; border: 1px solid var(--rule); background: var(--panel); color: var(--ink); font: inherit; font-size: 14px; line-height: 1.3; cursor: pointer; }
.recs .other span { display: block; padding: 6px 8px; }
.recs .other div { width: 100%; height: 74px; background: #fff no-repeat; border-bottom: 1px solid var(--rule); }
.recs .foot { font-size: 14px; color: var(--muted); }
.recs .held { border: 1px dotted var(--rule); padding: 12px 14px; font-size: 15px; line-height: 1.45; }
.recs .other .noimg { display: grid; place-items: center; background: color-mix(in srgb, var(--muted) 14%, var(--paper)); color: var(--muted); }
.recs .again { padding: 0; border: 0; background: none; color: var(--link); font: inherit; text-decoration: underline; cursor: pointer; }
.recs .noimg svg { height: 58px; fill: none; stroke: currentColor; stroke-width: 1.6; stroke-linecap: round; stroke-linejoin: round; }
.recs .noimg .sheet { fill: var(--paper); }
.bigshot { position: relative; margin: 0 auto; line-height: 0; background: #fff; }
"""

DIALOG_CSS = r"""#bigmap { box-sizing: border-box; width: 100vw; max-width: none; max-height: 100dvh; margin: auto 0; padding: 12px 20px 16px; border: 0; background: var(--panel); color: var(--ink); overflow: auto; }
#bigmap::backdrop { background: rgb(0 0 0 / .65); }
#bigmap .bar { display: flex; justify-content: space-between; align-items: center; gap: 16px; margin-bottom: 8px; }
#bigmap h2 { margin: 0; font-family: var(--display); font-size: 24px; font-weight: 400; line-height: 1.15; }
#bigmap .close { flex: none; min-height: 40px; padding: 4px 16px; border: 1px solid var(--rule); background: none; color: inherit; font-family: var(--body); font-size: 16px; cursor: pointer; }
"""

# A page that uses this defines recHome, the address of the timeline page, and recSrc, which gives the
# address of a picture, and it has the dialog #bigmap.
RECS_JS = r"""const recFiles = {};
const recGet = n => fetch(`excerpts/${n}.json`).then(r => { if (!r.ok) throw r.status; return r.json(); });
const recLoad = n => recFiles[n] ||= recGet(n).catch(() => new Promise(r => setTimeout(r, 1200)).then(() => recGet(n))).catch(x => { delete recFiles[n]; throw x; });
const recMark = s => s.split("==").map((t, i) => { const n = document.createElement(i % 2 ? "mark" : "span"); n.textContent = t; return n; });
const recBoxes = r => r.box.map(b => { const i = document.createElement("i"); ["left", "top", "width", "height"].forEach((k, j) => i.style[k] = b[j] * 100 + "%"); return i; });
const recImg = r => { const m = new Image(r.w, r.h); m.src = recSrc(r.image); m.alt = "Lines from " + r.work + ", " + r.who; return m; };
function recLine(cls, label, body) { const p = document.createElement("p"); p.className = cls; if (label) { const l = document.createElement("span"); l.className = "lab"; l.textContent = label; p.append(l); } p.append(...[].concat(body)); return p; }
function recBig(r) {
  const d = document.createElement("div"); d.className = "bigshot"; d.append(recImg(r), ...recBoxes(r));
  d.style.width = r.h > 1.6 * r.w ? r.w + "px" : `min(100%, ${Math.round(r.w * 1.3)}px)`;
  document.getElementById("bigmaptitle").textContent = r.who + ", " + r.work;
  document.getElementById("bigmapbody").replaceChildren(d);
  document.documentElement.style.overflow = "hidden"; bigmap.showModal(); bigmap.scrollTop = 0;
}
// Stands in for the picture of a record that we cannot show: a written sheet, struck through.
const NOSCAN = '<svg viewBox="0 0 64 58" role="img" aria-label="No picture"><path class="sheet" d="M15 4h26l9 9v41H15z"/><path d="M41 4v9h9M22 20h20M22 27h20M22 34h20M22 41h12"/><path d="M8 52L56 7" stroke-width="2.4"/></svg>';
// The open excerpt: its picture, or why there is none, and its words.
function recOpen(r) {
  let b;
  if (r.image) { b = document.createElement("button"); b.type = "button"; b.className = "shot"; b.title = "Enlarge"; b.append(recImg(r), ...recBoxes(r)); b.onclick = () => recBig(r); }
  else { b = document.createElement("div"); b.className = "held"; b.tabIndex = -1; b.textContent = r.held; const m = document.createElement("a"); m.href = recHome + "#requests"; m.textContent = "How to contribute"; b.append(" ", m, "."); }
  const w = document.createElement("div"); w.className = "words";
  const t = recLine("orig", "", recMark(r.text)); t.lang = r.lang; if (!r.map) w.append(t);
  if (r.en) w.append(recLine("en", r.map ? "What it shows." : "Translation.", r.map || r.by ? recMark(r.en) : [...recMark(r.en), "*"]));
  const c = recLine("cred", "", []); const k = document.createElement("b"); k.textContent = r.who; const y = document.createElement("i"); y.textContent = r.work;
  const a = document.createElement("a"); a.href = r.url; a.target = "_blank"; a.rel = "noopener"; a.textContent = r.whole || "See the whole page";
  c.append(k, ", ", y, ". ", r.how, " ", r.print, " ", r.note ? r.note + " " : "", a, "."); w.append(c);
  if (r.en && !r.map) {
    if (r.by) { const f = recLine("foot", "", ["Translation by ", r.by, ". "]), l = document.createElement("a"); l.href = r.by_url; l.target = "_blank"; l.rel = "noopener"; l.textContent = "See the book"; f.append(l, "."); w.append(f); }
    else w.append(recLine("foot", "", "* Machine translation. No specialist has checked it."));
  }
  return [b, w];
}
"""


def fill(page: str) -> str:
    """Put the shared parts into the template of a page."""
    return (page.replace("__PALETTE__\n", PALETTE).replace("__RECS_CSS__\n", RECS_CSS)
            .replace("__DIALOG_CSS__\n", DIALOG_CSS).replace("__RECS_JS__\n", RECS_JS))
