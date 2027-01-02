"""The page of excerpts, out/timeline/collage.html: every picture of a record in one wall without gaps.

``build`` runs after ``excerpts.build`` and reads the files that it wrote. The page holds only what it needs to lay
out the wall; the words of an excerpt load from those files when it is selected.

GitHub Pages refuses a reader who asks for thousands of files, so the wall does not load its pictures one by one.
``pack`` joins them, in the order of the wall, into files of about a megabyte in out/timeline/packs/. They are not in
git: every build writes them, also the one that publishes the site.
"""
from __future__ import annotations

import hashlib
import json
from pathlib import Path

from .parts import fill

PACK = 1_200_000  # bytes of a pack, about
QUOTE = 180  # characters of a record without a picture that its tile shows

PAGE = r"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Excerpts · Guest stars</title>
<link rel="icon" type="image/png" sizes="48x48" href="favicon.png">
<link rel="icon" type="image/svg+xml" sizes="any" href="favicon.svg">
<link rel="apple-touch-icon" href="apple-touch-icon.png">
<meta name="description" content="A wall of __COUNT__ excerpts from the records of comets, guest stars, fireballs and other sky events up to 1900: annals, letters, diaries and ships' logs, each with its words, a translation and its source.">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=IM+Fell+DW+Pica:ital@0;1&family=IM+Fell+DW+Pica+SC&family=Gentium+Book+Plus:ital,wght@0,400;0,700;1,400&display=swap" rel="stylesheet">
<style>
/* The wall of pictures on the left, edge to edge; the selected excerpt on the right, which stays in view. */
__PALETTE__
* { box-sizing: border-box; }
html, body { margin: 0; }
:root { --top: 54px; }
html { scrollbar-gutter: stable; } /* or the wall would change its width when a picture is enlarged */
body { background: var(--paper); color: var(--ink); font-family: var(--body); font-size: 17px; line-height: 1.5; }
p { margin: 0; }
a { color: var(--rubric); text-underline-offset: 2px; }
.head { position: sticky; top: 0; z-index: 3; display: flex; justify-content: space-between; align-items: center; gap: 4px 24px; height: var(--top); padding: 0 20px; background: var(--paper); border-bottom: 3px double var(--ink); }
.head h1 { margin: 0; font-family: var(--display); font-weight: 400; font-size: 31px; line-height: 1; }
.head .tools { display: flex; align-items: center; gap: 4px 22px; font-size: 16px; white-space: nowrap; }
.intro { padding: 10px 20px 12px; max-width: 92ch; font-size: 16px; color: var(--muted); }
.head select { font: inherit; color: var(--ink); background: var(--panel); border: 1px solid var(--rule); padding: 3px 6px; }
.split { display: grid; grid-template-columns: minmax(0, 1fr) clamp(340px, 31vw, 500px); align-items: start; }
.wall { position: relative; overflow: hidden; min-height: 100vh; }
.tile { position: absolute; display: block; padding: 0; margin: 0; border: 0; background: var(--panel); color: var(--ink); cursor: pointer; overflow: hidden; }
.tile img { display: block; width: 100%; height: 100%; object-fit: cover; }
.tile::after { content: ""; position: absolute; inset: 0; pointer-events: none; }
.tile:hover::after { box-shadow: inset 0 0 0 2px var(--link); }
.tile:focus-visible { outline: none; }
.tile:focus-visible::after { box-shadow: inset 0 0 0 3px var(--rubric); }
.tile[aria-pressed=true]::after { box-shadow: inset 0 0 0 4px var(--link); }
/* A record without a picture is a slip of paper with its words, by day and by night. */
.tile.text { display: grid; background: #ece3cb; color: #2a2118; place-items: center; padding: 8px 10px; font-family: var(--body); line-height: 1.3; text-align: center; overflow-wrap: anywhere; }
.tile.text:lang(zh), .tile.text:lang(ja) { font-family: "Songti SC", "Noto Serif CJK SC", SimSun, "Yu Mincho", serif; }
@media (prefers-color-scheme: dark) { :root:not([data-theme="light"]) .tile img, :root:not([data-theme="light"]) .tile.text { filter: brightness(.84); } }
:root[data-theme="dark"] :is(.tile img, .tile.text) { filter: brightness(.84); }
.side { position: sticky; top: var(--top); height: calc(100vh - var(--top)); height: calc(100dvh - var(--top)); overflow-y: auto; overscroll-behavior: contain; padding: 14px 20px 28px; scrollbar-width: thin; background: var(--panel); border-left: 1px solid var(--rule); }
.side .bar { display: flex; align-items: center; gap: 8px; margin-bottom: 10px; }
.side .bar span { flex: 1; font-size: 14px; color: var(--muted); }
.side .bar button { min-width: 40px; min-height: 36px; padding: 2px 10px; border: 1px solid var(--rule); background: none; color: inherit; font: inherit; font-size: 16px; line-height: 1; cursor: pointer; }
.side .bar button:disabled { opacity: .35; cursor: default; }
.side .bar button:focus-visible, .head select:focus-visible { outline: 2px solid var(--rubric); outline-offset: 2px; }
.side .shut { display: none; }
.note { position: fixed; left: 12px; bottom: 12px; z-index: 1; padding: 6px 12px; background: var(--panel); border: 1px solid var(--rule); font-size: 15px; }
.side .when { font-size: 15px; color: var(--muted); }
.side h2 { margin: 2px 0 4px; font-family: var(--display); font-weight: 400; font-size: 27px; line-height: 1.15; }
.side .go { margin-bottom: 14px; font-size: 16px; }
.side .caveat { margin-bottom: 12px; font-size: 15px; font-style: italic; color: var(--muted); }
/* On a narrow screen the details lie over the lower part of the wall, and only while an excerpt is selected. */
@media (max-width: 860px) {
  .split { display: block; }
  .side { position: fixed; inset: auto 0 0; z-index: 2; height: auto; max-height: 68vh; max-height: 68dvh; border-left: 0; border-top: 3px double var(--ink); padding: 10px 16px 20px; }
  .side:not(.open) { display: none; }
  .side .shut { display: block; }
  .head { padding: 0 12px; } .head h1 { font-size: 26px; } .head .tools { gap: 12px; font-size: 15px; } .head .far { display: none; }
}
__RECS_CSS__
.recs { border-top: 0; padding-top: 0; }
.recs .tall .shot img { height: auto; width: 100%; }
.recs .open.tall { grid-template-columns: minmax(44px, var(--strip, 120px)) minmax(0, 1fr); }
.recs .tall .shot { width: 100%; }
.recs .noimg { padding: 10px; }
__DIALOG_CSS__
</style>
</head>
<body>
<header class="head">
  <h1>Excerpts</h1>
  <div class="tools">
    <label>Century <select id="jump"></select></label>
    <a href="./"><span class="far">Back to the </span>timeline</a>
  </div>
</header>
<p class="intro">__COUNT__ excerpts from the records themselves, in order of date: annals, letters, diaries and ships' logs, cut to the lines about each event. Select one to read it.</p>
<div class="split">
  <main class="wall" id="wall" aria-label="Excerpts, in order of date"></main>
  <aside class="side" id="side" aria-label="The selected excerpt" tabindex="-1">
    <div class="bar"><span id="place"></span><button type="button" id="prev" aria-label="Previous excerpt">←</button><button type="button" id="next" aria-label="Next excerpt">→</button><button type="button" class="shut" id="shut">Close</button></div>
    <div id="info" aria-live="polite"></div>
  </aside>
</div>
<p class="note" id="note" role="status" hidden></p>
<dialog id="bigmap" aria-labelledby="bigmaptitle"><div class="bar"><h2 id="bigmaptitle"></h2><button class="close" type="button">Close</button></div><div id="bigmapbody"></div></dialog>
<script type="application/json" id="data">__DATA__</script>
<script>
const TYPES = __TYPES__;
const PACKS = __PACKS__; // the name of each pack of pictures, and how many excerpts it covers
const recHome = "./"; // where the links to the timeline page lead
const bigmap = document.getElementById("bigmap");
const urls = new Map(); // the pictures of the packs that are loaded
const recSrc = name => urls.get(name) || "excerpts/" + name + ".webp";
__RECS_JS__
/* layout: begin */
// The wall is a stack of bands, each as wide as the wall. A band takes the next excerpts in order and nests them
// in rows and columns. In a row all parts have one height and in a column one width, so each picture keeps its
// shape and nothing is left empty. Of the many ways to nest, `band` looks for the one that brings every
// tile closest to the area that suits it.
const GAP = 3, THIN = 1 / 13, WIDE = 11;
// The shapes that an excerpt may have (width / height) and the area that suits it, in pixels.
function leaf(it, i) {
  const vary = .75 + (i * .618034 % 1) * .7; // some larger, some smaller, always the same ones
  if (it.q !== undefined) return {shapes: [.75, 1.2, 1.9, 2.8], area: Math.min(44000, 8000 + it.q.length * (it.wide ? 520 : 200))};
  const a = it.w / it.h;
  return {shapes: [Math.max(THIN, Math.min(WIDE, a))], area: vary * Math.max(9000, Math.min(95000, 62 * Math.sqrt(it.w * it.h)))};
}
// A block of height 1: its shape a and the logarithm l of that, and the sums n, s and q of 1, d and d * d over its
// tiles, where d is the logarithm of a tile's height over the height that suits it. In a block of height h every d
// grows by log h, so the spread of d, q - s * s / n, does not depend on h. For each run of excerpts we keep the KEPT
// blocks of least spread, at most one for each class of shapes.
const KEPT = 8, CLASSES = 40, least = new Float64Array(CLASSES), won = [];
const classOf = l => Math.max(0, Math.min(CLASSES - 1, Math.round(l * 2.2) + CLASSES / 2));
function solve(leaves) {
  const N = leaves.length, best = [];
  for (let i = 0; i < N; i++) {
    best[i] = [];
    best[i][i + 1] = leaves[i].shapes.map(a => { const d = Math.log(a / leaves[i].area) / 2; return {a, l: Math.log(a), n: 1, s: d, q: d * d, tile: i}; });
  }
  for (let n = 2; n <= N; n++) for (let i = 0; i + n <= N; i++) {
    least.fill(Infinity);
    for (let k = i + 1; k < i + n; k++) for (const x of best[i][k]) for (const y of best[k][i + n]) {
      // side by side
      let s = x.s + y.s, q = x.q + y.q, l = x.l + Math.log(1 + y.a / x.a), w = q - s * s / n, c = classOf(l);
      if (w < least[c]) { least[c] = w; won[c] = {a: x.a + y.a, l, n, s, q, x, y, row: true, w}; }
      // one above the other: u and v are the logarithms of their shares of the height
      const u = -Math.log(1 + x.a / y.a), v = u + x.l - y.l;
      q += 2 * u * x.s + x.n * u * u + 2 * v * y.s + y.n * v * v; s += x.n * u + y.n * v; l = x.l + u; w = q - s * s / n; c = classOf(l);
      if (w < least[c]) { least[c] = w; won[c] = {a: Math.exp(l), l, n, s, q, x, y, row: false, w}; }
    }
    best[i][i + n] = won.filter((b, c) => least[c] < Infinity).sort((x, y) => x.w - y.w).slice(0, KEPT);
  }
  return best[0];
}
// With the gaps, the height of a block is m * width + b.
function line(t) {
  if (t.tile !== undefined) { t.m = 1 / t.a; t.b = 0; return; }
  line(t.x); line(t.y);
  const {x, y} = t;
  if (t.row) { t.m = 1 / (1 / x.m + 1 / y.m); t.b = t.m * (x.b / x.m + y.b / y.m - GAP); }
  else { t.m = x.m + y.m; t.b = x.b + y.b + GAP; }
}
const px = v => Math.round(v + 1e-6); // a hair more, so that equal edges round alike
function put(t, left, top, w, h, out) {
  if (t.tile !== undefined) {
    const l = px(left), u = px(top);
    out[t.tile] = [l, u, px(left + w) - l, px(top + h) - u]; return;
  }
  if (t.row) { const v = (h - t.x.b) / t.x.m; put(t.x, left, top, v, h, out); put(t.y, left + v + GAP, top, w - v - GAP, h, out); }
  else { const v = t.x.m * w + t.x.b; put(t.x, left, top, w, v, out); put(t.y, left, top + v + GAP, w, h - v - GAP, out); }
}
// The next band of a wall of width W from excerpt `from`: its height and a [left, top, width, height] for each tile.
function band(items, from, W) {
  const left = items.length - from, most = Math.min(left, W < 500 ? 9 : W < 900 ? 14 : 20), few = Math.min(left, W < 500 ? 3 : 7);
  const leaves = []; for (let i = 0; i < most; i++) leaves.push(leaf(items[from + i], from + i));
  const ways = solve(leaves);
  let pick = null;
  for (let n = few; n <= most; n++) {
    if (n < left && left - n < few) continue; // leave enough for the last band
    for (const t of ways[n]) {
      line(t); const H = t.m * W + t.b; if (!(H > 30)) continue;
      const out = []; put(t, 0, 0, W, H, out);
      let cost = 0;
      out.forEach(([, , w, h], i) => {
        const d = Math.log(w * h / leaves[i].area) / 2, short = Math.min(w, h);
        cost += d * d * (d < 0 ? 1.6 : 1) + (short < 34 ? 1.5 * (34 / Math.max(short, 1) - 1) + .15 : 0);
      });
      cost /= n; if (H > 760) cost += (H - 760) / 900;
      if (!pick || cost < pick.cost) pick = {cost, from, n, H: px(H), tiles: out};
    }
  }
  return pick;
}
/* layout: end */

const EVENTS = [], ITEMS = [];
for (const [year, when, title, type, file, computed, cultures, list] of JSON.parse(document.getElementById("data").textContent)) {
  const e = {year, when, title, type, file, computed, cultures, key: [year, when, title].join("|"), count: list.length}; EVENTS.push(e);
  list.forEach((r, n) => ITEMS.push(typeof r[1] === "number" ? {e, n, short: r[0], w: r[1], h: r[2], x: r[3], y: r[4], image: r[5], size: r[6]}
    : {e, n, short: r[0], q: r[1], lang: r[2], wide: /^(zh|ja|ko)$/.test(r[2])}));
}
{ let i = 0; PACKS.forEach(([, n], k) => { for (let at = 0; n--; i++) { ITEMS[i].pack = k; if (ITEMS[i].image) { ITEMS[i].at = at; at += ITEMS[i].size; } } }); }
const yr = y => y < 0 ? (-y) + " BCE" : y + " CE";
const idOf = it => it.image || it.e.key + "|" + it.n;
const wall = document.getElementById("wall"), side = document.getElementById("side"), info = document.getElementById("info"), jump = document.getElementById("jump");
const narrow = matchMedia("(max-width: 860px)"), TOP = 54; // the height of the bar at the top, --top
let bands = [], tall = 0, width = 0, picked = -1;

// The pictures come in packs, a few requests for a screen and not one for each tile: the host refuses a reader who
// asks for thousands of files. Only the packs of bands that stay near the screen for a moment are loaded, two at a
// time and the nearest first. After a refusal we ask for nothing for a while, and longer each time.
const AT_ONCE = 2, KEEP = 60, packs = new Map(), note = document.getElementById("note");
let soon = 0, busy = 0, wait = 0, until = 0;
const want = (ms = 150) => { clearTimeout(soon); soon = setTimeout(fetchPacks, Math.max(ms, until - Date.now())); };
function fetchPacks() {
  const mid = innerHeight / 2 - wall.getBoundingClientRect().top, need = new Set();
  bands.filter(b => b.node).sort((a, b) => Math.abs(a.top + a.H / 2 - mid) - Math.abs(b.top + b.H / 2 - mid))
    .forEach(b => b.node.querySelectorAll("img[data-pack]").forEach(m => need.add(+m.dataset.pack)));
  for (const k of need) {
    if (busy >= AT_ONCE) return;
    if (packs.has(k)) continue;
    busy++; packs.set(k, null);
    fetch(`packs/${PACKS[k][0]}.bin`).then(r => { if (!r.ok) throw r.status; return r.arrayBuffer(); }).then(body => {
      const mine = ITEMS.filter(it => it.pack === k && it.image);
      mine.forEach(it => urls.set(it.image, URL.createObjectURL(new Blob([new Uint8Array(body, it.at, it.size)], {type: "image/webp"}))));
      packs.set(k, mine); wait = 0; note.hidden = true;
      wall.querySelectorAll(`img[data-pack="${k}"]`).forEach(m => { m.src = urls.get(m.dataset.name); delete m.dataset.pack; });
      forget();
    }).catch(() => {
      packs.delete(k); wait = Math.min(600, wait * 2 || 30); until = Date.now() + wait * 1000;
      note.textContent = "Some pictures could not be loaded. The page will try again in a little while."; note.hidden = false;
    }).finally(() => { busy--; want(0); });
  }
}
// Let go of the packs loaded longest ago, so that a long scroll does not fill the memory.
function forget() {
  const used = new Set(bands.filter(b => b.node).flatMap(b => b.tiles.map((_, j) => ITEMS[b.from + j].pack)));
  for (const [k, mine] of packs) {
    if (packs.size <= KEEP) return;
    if (!mine || used.has(k)) continue;
    mine.forEach(it => { URL.revokeObjectURL(urls.get(it.image)); urls.delete(it.image); }); packs.delete(k);
  }
}

// Lay out bands until `enough` says so, or to the end.
function grow(enough) {
  while (true) {
    const last = bands[bands.length - 1], from = last ? last.from + last.n : 0;
    if (from >= ITEMS.length || enough(last)) break;
    const b = band(ITEMS, from, width); b.top = tall; bands.push(b); tall += b.H + GAP;
  }
  wall.style.height = tall + "px";
}
function tile(it, i, [l, t, w, h]) {
  const b = document.createElement("button"); b.type = "button"; b.className = "tile"; b.dataset.i = i; b.setAttribute("aria-pressed", i === picked);
  b.style.cssText = `left:${l}px;top:${t}px;width:${w}px;height:${h}px`;
  b.title = `${yr(it.e.year)}: ${it.e.title}\n${it.short}`; b.setAttribute("aria-label", `${it.short}. ${yr(it.e.year)}: ${it.e.title}`);
  if (it.image) {
    const m = new Image(), src = urls.get(it.image); m.alt = ""; m.decoding = "async"; if (src) m.src = src; else { m.dataset.pack = it.pack; m.dataset.name = it.image; }
    // Only the longest strips are cut: then the marked words stay in the middle.
    const scale = Math.max(w / it.w, h / it.h), at = (c, seen) => seen > .995 ? 50 : 100 * Math.min(1, Math.max(0, (c - seen / 2) / (1 - seen)));
    m.style.objectPosition = `${at(it.x, w / (it.w * scale))}% ${at(it.y, h / (it.h * scale))}%`; b.append(m);
  } else {
    b.classList.add("text"); b.lang = it.lang; b.dir = "auto"; b.textContent = it.q;
    b.style.fontSize = Math.max(11, Math.min(24, Math.sqrt((w - 20) * (h - 16) / (it.q.length * (it.wide ? 1.55 : .92))))) + "px";
  }
  return b;
}
// The size of the words is an estimate at first; make them smaller until they fit.
function fitText(t) { for (let s = parseFloat(t.style.fontSize); s > 8 && (t.scrollHeight > t.clientHeight || t.scrollWidth > t.clientWidth); s--) t.style.fontSize = s - 1 + "px"; }
// Keep in the page only the bands near the screen.
function show() {
  const up = -wall.getBoundingClientRect().top, vh = innerHeight;
  grow(last => last && last.top + last.H > up + 3 * vh);
  for (const b of bands) {
    const near = b.top < up + 2 * vh && b.top + b.H > up - vh;
    if (near && !b.node) {
      b.node = document.createElement("div"); b.node.style.cssText = `position:absolute;left:0;top:${b.top}px`;
      b.node.append(...b.tiles.map((r, j) => tile(ITEMS[b.from + j], b.from + j, r)));
      const after = bands.find(o => o.top > b.top && o.node); wall.insertBefore(b.node, after ? after.node : null);
      b.node.querySelectorAll(".text").forEach(fitText); want();
    } else if (!near && b.node && !b.node.contains(document.activeElement)) { b.node.remove(); b.node = null; }
  }
  if (jumped && Math.abs(jumped.y - scrollY) < 3) { jump.value = jumped.f; return; } // stays as chosen until the next scroll
  // The century in the middle of the screen; at the start of the page, the first one.
  const line = up + TOP + Math.min(scrollY, (vh - TOP) / 2), here = bands.find(b => b.top + b.H > line);
  if (here) jump.value = ITEMS[here.from + Math.max(0, Math.floor((line - here.top) / here.H * here.n))].e.file;
}
let asked = false, jumped = null;
const ask = () => { if (!asked) { asked = true; requestAnimationFrame(() => { asked = false; show(); }); } };
// The rest of the wall is laid out in short steps between other work, so that the scroll bar soon has its true length.
let run = 0;
function rest(mine) {
  if (mine !== run) return;
  const until = performance.now() + 10; grow(() => performance.now() > until);
  const last = bands[bands.length - 1]; if (last && last.from + last.n < ITEMS.length) setTimeout(rest, 16, mine);
}
function spot(i) {
  grow(last => last && last.from + last.n > i);
  const b = bands.find(o => i >= o.from && i < o.from + o.n), [l, t, w, h] = b.tiles[i - b.from];
  return {top: b.top + t, h};
}
function goTo(i, middle) {
  const {top, h} = spot(i), at = wall.getBoundingClientRect().top + scrollY + top, room = innerHeight - TOP - (narrow.matches && side.classList.contains("open") ? side.offsetHeight : 0);
  if (middle && at > scrollY + TOP && at + h < scrollY + TOP + room) return;
  grow(last => last && last.top + last.H > top + 2 * innerHeight);
  scrollTo(0, middle ? at - TOP - Math.max(10, (room - h) / 2) : at - TOP); show();
}
function relay() {
  const w = wall.clientWidth; if (w === width || !w) return;
  const up = -wall.getBoundingClientRect().top, b = up > 0 && bands.find(o => o.top + o.H > up + TOP), from = b ? b.from : -1;
  width = w; bands = []; tall = 0; wall.replaceChildren();
  if (from >= 0) goTo(from); else show();
  rest(++run);
}

function select(i, move) {
  const it = ITEMS[i], e = it.e; picked = i;
  wall.querySelectorAll(".tile[aria-pressed=true]").forEach(t => t.setAttribute("aria-pressed", false));
  side.classList.add("open"); side.scrollTop = 0;
  const words = document.createElement("section"); words.className = "recs"; words.style.minHeight = "50vh";
  const when = document.createElement("div"); when.className = "when"; when.textContent = `${yr(e.year)}${e.when ? ", " + e.when : ""} · ${TYPES[e.type]}${e.cultures ? " · " + e.cultures : ""}`;
  const h = document.createElement("h2"); h.textContent = e.title;
  const go = document.createElement("p"), a = document.createElement("a"); go.className = "go"; a.href = "./#event=" + encodeURIComponent(e.key); a.textContent = "See this event on the timeline"; go.append(a);
  info.replaceChildren(when, h, go);
  if (e.computed) { const p = document.createElement("p"); p.className = "caveat"; p.textContent = "This supernova is dated from its remnant. The excerpt shows what an observer wrote about this part of the sky; it does not report the supernova."; info.append(p); }
  info.append(words);
  document.getElementById("place").textContent = e.count > 1 ? `Excerpt ${it.n + 1} of ${e.count} of this event` : "";
  document.getElementById("prev").disabled = i === 0; document.getElementById("next").disabled = i === ITEMS.length - 1;
  history.replaceState(null, "", "#" + encodeURIComponent(idOf(it)));
  recLoad(e.file).then(d => {
    if (picked !== i) return;
    const r = d[e.key][it.n], o = document.createElement("div"); o.className = "open" + (r.image && r.h > 1.6 * r.w ? " tall" : "");
    // A strip is drawn as large as the panel allows, so that its characters can be read.
    o.style.setProperty("--strip", Math.min(150, r.w || 0) + "px");
    o.append(...recOpen(r)); words.style.minHeight = ""; words.replaceChildren(o);
  }, () => {
    if (picked !== i) return;
    const p = document.createElement("p"), b = document.createElement("button"); p.className = "held"; b.type = "button"; b.className = "again"; b.textContent = "Try again"; b.onclick = () => select(i);
    p.append("The words of this excerpt could not be loaded. ", b); words.replaceChildren(p);
  });
  if (move) goTo(i, true);
  wall.querySelector(`.tile[data-i="${i}"]`)?.setAttribute("aria-pressed", true);
}
wall.addEventListener("click", ev => { const t = ev.target.closest(".tile"); if (t) select(+t.dataset.i, narrow.matches); });
document.getElementById("prev").onclick = () => select(picked - 1, true);
document.getElementById("next").onclick = () => select(picked + 1, true);
document.getElementById("shut").onclick = () => side.classList.remove("open");
addEventListener("keydown", ev => {
  if (ev.altKey || ev.ctrlKey || ev.metaKey || bigmap.open || ev.target.closest("select")) return;
  const to = picked + ({ArrowLeft: -1, ArrowRight: 1}[ev.key] || 0);
  if (ev.key === "Escape") side.classList.remove("open");
  else if (to !== picked && picked >= 0 && to >= 0 && to < ITEMS.length) { ev.preventDefault(); select(to, true); wall.querySelector(`.tile[data-i="${to}"]`)?.focus({preventScroll: true}); }
});
bigmap.addEventListener("close", () => { document.documentElement.style.overflow = ""; });
bigmap.addEventListener("click", ev => { if (ev.target.closest(".close") || ev.target === bigmap && (ev.clientY < bigmap.getBoundingClientRect().top || ev.clientY > bigmap.getBoundingClientRect().bottom)) bigmap.close(); });

const th = n => n + (n % 100 > 10 && n % 100 < 14 ? "th" : {1: "st", 2: "nd", 3: "rd"}[n % 10] || "th");
new Set(EVENTS.map(e => e.file)).forEach(f => { const [, era, n] = f.match(/^(bce|ce)(\d+)$/); jump.append(new Option(`${th(+n)} ${era.toUpperCase()}`, f)); });
jump.onchange = () => { const f = jump.value; goTo(ITEMS.findIndex(it => it.e.file === f)); jumped = {f, y: scrollY}; jump.value = f; };
function fromLink() {
  let id = ""; try { id = decodeURIComponent(location.hash.slice(1)); } catch {}
  return id ? ITEMS.findIndex(it => idOf(it) === id) : -1;
}
history.scrollRestoration = "manual";
relay();
{ const i = fromLink(); if (i >= 0) select(i, true); else if (!narrow.matches) { select(0); history.replaceState(null, "", location.pathname + location.search); } }
addEventListener("hashchange", () => { const i = fromLink(); if (i >= 0 && i !== picked) select(i, true); });
addEventListener("scroll", ask, {passive: true}); addEventListener("resize", ask);
new ResizeObserver(() => relay()).observe(wall);
</script>
</body>
</html>
"""


def quote(text: str) -> str:
    """The marked words of a record, or its start, for the tile of an excerpt without a picture."""
    parts = text.split("==")
    words = " … ".join(" ".join(p.split()) for p in parts[1::2] if p.strip()) or " ".join(text.split())
    return words if len(words) <= QUOTE else words[:QUOTE].rsplit(" ", 1)[0] + " …"


def small(r: dict, images: Path) -> list:
    """What the wall needs of an excerpt: its size, the middle of its marked words, its picture and the bytes of that, or a quotation."""
    if not r.get("image"):
        return [r["short"], quote(r["text"]), r["lang"]]
    x, y, w, h = (r["box"] or [[0, 0, 1, 1]])[0]
    return [r["short"], r["w"], r["h"], round(x + w / 2, 2), round(y + h / 2, 2), r["image"], (images / f"{r['image']}.webp").stat().st_size]


def pack(tiles: list[list], dest: Path) -> list[list]:
    """Join the pictures of the wall into packs; returns the name of each and how many tiles it covers.

    A name comes from the content, so a page never cuts its pictures from a pack of another build."""
    out, body, count = [], bytearray(), 0
    folder = dest / "packs"
    folder.mkdir(exist_ok=True)

    def close() -> None:
        name = hashlib.sha256(body).hexdigest()[:12]
        if not (path := folder / f"{name}.bin").exists() or path.stat().st_size != len(body):
            path.write_bytes(body)
        out.append([name, count])

    for t in tiles:
        if len(body) >= PACK:
            close()
            body, count = bytearray(), 0
        if isinstance(t[1], int):
            body += (dest / "excerpts" / f"{t[5]}.webp").read_bytes()
        count += 1
    close()
    for old in folder.glob("*.bin"):
        if old.stem not in {name for name, _ in out}:
            old.unlink()
    return out


def build(events: list[dict], dest: Path, types: dict[str, str]) -> int:
    """Write the page beside index.html and return the number of its excerpts."""
    files, data = {}, []
    for e in events:
        if not (name := e.get("x")):
            continue
        if name not in files:
            files[name] = json.loads((dest / "excerpts" / f"{name}.json").read_text(encoding="utf-8"))
        if rows := files[name].get(f"{e['year']}|{e['when']}|{e['title']}"):
            data.append([e["year"], e["when"], e["title"], e["type"], name, int(bool(e.get("computed"))),
                         ", ".join(e["cultures"]), [small(r, dest / "excerpts") for r in rows]])
    count = sum(len(d[-1]) for d in data)
    page = (fill(PAGE).replace("__COUNT__", f"{count:,}").replace("__TYPES__", json.dumps(types))
            .replace("__PACKS__", json.dumps(pack([s for d in data for s in d[-1]], dest), separators=(",", ":")))
            .replace("__DATA__", json.dumps(data, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")))
    (dest / "collage.html").write_text(page, encoding="utf-8", newline="\n")
    return count
