"""Render data/timeline.csv as a single HTML page: out/timeline/index.html."""

from __future__ import annotations

import csv
import json
import re
from pathlib import Path

from . import DATA, OUT

PAGE = r"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Sky events before SN 185</title>
<meta name="claude:search" content="A timeline of comets, guest stars, fireballs and other sky events recorded between 687 BCE and 185 CE in Chinese, Korean, Babylonian, Assyrian, Greek and Roman texts. Each event has an icon for its most likely type and appears in the lane of the culture that recorded it. Select an event to read the record and its source; filter the list by type.">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=IM+Fell+DW+Pica:ital@0;1&family=IM+Fell+DW+Pica+SC&family=Gentium+Book+Plus:ital,wght@0,400;0,700;1,400&display=swap" rel="stylesheet">
<style>
/* Layout: a plate from a printed annal. Four culture lanes on one scrolling time axis inside a
   double-ruled border; the register of records sits below as a ruled ledger.
   Type: Fell types (cut c. 1670) for display, Gentium Book for text, since it carries Akkadian diacritics.
   Color: laid paper and iron-gall ink; one pigment per culture (cinnabar, verdigris, lapis, Tyrian purple). */
:root {
  --paper: #e9e6da;
  --panel: #f2efe5;
  --ink: #1d1d26;
  --muted: #5e5a4e;
  --rule: #b8b3a0;
  --accent: #27325c;
  --rubric: #8a1a14;
  --lead: #96650a;
  --c-china: #b3261e;
  --c-korea: #1f6f5c;
  --c-meso: #1f3f8a;
  --c-rome: #6b2a6e;
  --display: "IM Fell DW Pica", "Gentium Book Plus", Georgia, serif;
  --caps: "IM Fell DW Pica SC", "IM Fell DW Pica", Georgia, serif;
  --body: "Gentium Book Plus", "Iowan Old Style", Georgia, serif;
}
@media (prefers-color-scheme: dark) {
  :root:not([data-theme="light"]) {
    color-scheme: dark;
    --paper: #0d1021; --panel: #13172e; --ink: #ebe4cf; --muted: #a59e89; --rule: #3a4066;
    --accent: #d2ba6e; --rubric: #e37b68; --lead: #ecc552;
    --c-china: #f08672; --c-korea: #62c8ab; --c-meso: #8eabf5; --c-rome: #cf98dc;
  }
}
:root[data-theme="dark"] {
  color-scheme: dark;
  --paper: #0d1021; --panel: #13172e; --ink: #ebe4cf; --muted: #a59e89; --rule: #3a4066;
  --accent: #d2ba6e; --rubric: #e37b68; --lead: #ecc552;
  --c-china: #f08672; --c-korea: #62c8ab; --c-meso: #8eabf5; --c-rome: #cf98dc;
}
* { box-sizing: border-box; }
html, body { margin: 0; }
body {
  background-color: var(--paper);
  background-image: repeating-linear-gradient(90deg, color-mix(in srgb, var(--ink) 4%, transparent) 0 1px, transparent 1px 27px);
  color: var(--ink); font-family: var(--body); font-size: 17px; line-height: 1.5;
}
main { max-width: 1180px; margin: 0 auto; padding: 40px 24px 64px; display: flex; flex-direction: column; gap: 30px; }
header { display: flex; flex-direction: column; gap: 14px; padding-bottom: 22px; border-bottom: 3px double var(--ink); }
.kicker { font-family: var(--caps); font-size: 15px; letter-spacing: .14em; color: var(--rubric); }
h1 { font-family: var(--display); font-weight: 400; font-size: 58px; line-height: 1.02; margin: 0; text-wrap: balance; letter-spacing: -.005em; }
h1 em { font-style: italic; }
h2 { font-family: var(--display); font-style: italic; font-weight: 400; font-size: 30px; margin: 0; }
p { margin: 0; max-width: 66ch; }
.lede::first-letter { font-family: var(--display); font-size: 3.1em; line-height: .82; float: left; padding: 5px 2px 0 0; color: var(--rubric); }
.legend { display: flex; flex-wrap: wrap; gap: 6px 22px; align-items: center; font-size: 15px; font-style: italic; color: var(--muted); clear: both; }
.legend span { display: inline-flex; align-items: center; gap: 7px; }
.legend svg { width: 19px; height: 19px; color: var(--ink); }
.legend button { font: inherit; font-style: italic; color: inherit; background: none; border: 0; border-bottom: 1px solid transparent; padding: 1px 0; cursor: pointer; display: inline-flex; align-items: center; gap: 7px; }
.legend button:hover { color: var(--ink); border-bottom-color: var(--rule); }
.legend button[aria-pressed="true"] { color: var(--rubric); border-bottom-color: var(--rubric); }
.legend button[aria-pressed="true"] svg { color: var(--rubric); }
.legend button:focus-visible { outline: 2px solid var(--accent); outline-offset: 3px; }
#chart .ev, #chart .join { transition: opacity .2s; }
#chart.focus .ev:not(.match) { opacity: .12; }
#chart.focus .join:not(.match) { opacity: .06; }
svg.region { width: 20px; height: 20px; flex: none; }
.lanes svg.region { width: 24px; height: 24px; }
.legend svg.region { width: 21px; height: 21px; }
.culture { display: inline-flex; align-items: center; gap: 5px; margin-right: 12px; white-space: nowrap; }
.culture svg.region { width: 17px; height: 17px; }
.swatch { width: 9px; height: 9px; display: inline-block; transform: rotate(45deg); }
.frame { background: var(--panel); border: 1px solid var(--ink); box-shadow: 0 0 0 3px var(--paper), 0 0 0 4px var(--ink); }
.scroll { overflow-x: auto; flex: 1; min-width: 0; }
.chartrow { display: flex; }
.lanes { flex: none; width: 124px; border-right: 1px solid var(--ink); position: relative; font-family: var(--caps); font-size: 14px; letter-spacing: .04em; color: var(--ink); }
.lanes div { position: absolute; left: 12px; right: 6px; display: flex; gap: 8px; align-items: center; line-height: 1.15; }
@media (max-width: 520px) { .lanes { width: 92px; font-size: 12px; } }
#chart { display: block; }
#chart text { font-family: var(--body); fill: var(--muted); font-size: 13px; }
#chart .tick { font-family: var(--display); font-style: italic; font-size: 14px; fill: var(--ink); }
#chart .ev { cursor: pointer; }
#chart .ev:focus { outline: none; }
#chart .ev:focus-visible .hit, #chart .ev.on .hit { stroke: var(--accent); stroke-width: 1.5; fill: color-mix(in srgb, var(--accent) 13%, transparent); }
#chart .hit { fill: transparent; stroke: transparent; }
#chart .leadring { fill: none; stroke: var(--lead); stroke-width: 1.5; stroke-dasharray: 2 3; }
#chart .leadlabel { fill: var(--lead); font-family: var(--display); font-style: italic; font-size: 15px; }
#detail { padding: 22px 26px; display: flex; gap: 20px; align-items: flex-start; min-height: 120px; }
#detail svg { width: 46px; height: 46px; flex: none; color: var(--rubric); }
#detail .when { font-family: var(--caps); font-size: 14px; letter-spacing: .08em; color: var(--muted); }
#detail h3 { font-family: var(--display); font-size: 30px; line-height: 1.1; margin: 4px 0 10px; font-weight: 400; text-wrap: balance; }
#detail .src { color: var(--muted); font-size: 15px; font-style: italic; margin-top: 10px; padding-top: 8px; border-top: 1px dotted var(--rule); }
.pill { font-family: var(--caps); font-size: 14px; letter-spacing: .06em; margin-right: 8px; }
.pill::after { content: "."; }
.pill.lead { color: var(--lead); }
.pill.unchecked { color: var(--muted); }
.filters { display: flex; flex-wrap: wrap; gap: 4px 20px; }
.filters button { font: inherit; font-size: 16px; font-style: italic; color: var(--muted); background: none; border: 0; border-bottom: 1px solid transparent; padding: 2px 0; cursor: pointer; display: inline-flex; gap: 6px; align-items: center; }
.filters button svg { width: 16px; height: 16px; }
.filters button:hover { color: var(--ink); border-bottom-color: var(--rule); }
.filters button[aria-pressed="true"] { color: var(--rubric); border-bottom-color: var(--rubric); }
.filters button:focus-visible { outline: 2px solid var(--accent); outline-offset: 3px; }
.filters button span { font-style: normal; font-size: 13px; }
.tablewrap { overflow-x: auto; }
table { border-collapse: collapse; width: 100%; font-size: 16px; }
th, td { text-align: left; padding: 7px 14px; border-bottom: 1px dotted var(--rule); vertical-align: top; }
th { font-family: var(--caps); font-size: 14px; letter-spacing: .08em; color: var(--ink); font-weight: 400; border-bottom: 3px double var(--ink); padding-top: 10px; }
tbody tr:last-child td { border-bottom: 0; }
td.y { font-variant-numeric: tabular-nums; white-space: nowrap; text-align: right; width: 1%; }
th:first-child { text-align: right; }
td.i { width: 1%; padding-right: 0; }
td.i svg { width: 20px; height: 20px; display: block; margin-top: 2px; }
td:nth-child(3) { font-family: var(--display); font-size: 18px; }
td:nth-child(4), td:nth-child(5) { color: var(--muted); font-size: 15px; }
td:nth-child(5) { font-style: italic; }
tr.rowlead td { background: color-mix(in srgb, var(--lead) 13%, transparent); }
tbody tr { cursor: pointer; }
tbody tr:hover td { background: color-mix(in srgb, var(--accent) 8%, transparent); }
#detail .src a, td a { color: inherit; text-decoration: underline; text-decoration-color: var(--rule); text-underline-offset: 2px; }
#detail .src a:hover, td a:hover { color: var(--rubric); text-decoration-color: currentColor; }
.note { color: var(--muted); font-size: 15px; font-style: italic; }
@media (max-width: 620px) { h1 { font-size: 38px; } h2 { font-size: 24px; } #detail { flex-direction: column; gap: 10px; padding: 16px; } #detail h3 { font-size: 24px; } body { font-size: 16px; } }
</style>
</head>
<body>
<svg width="0" height="0" style="position:absolute" aria-hidden="true">
  <defs>
    <symbol id="i-comet" viewBox="0 0 24 24"><path d="M3 4l9.5 9.5M6.5 3l7.6 9M3 7.5l8.6 7.4" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round"/><circle cx="16" cy="16" r="4.2" fill="currentColor"/></symbol>
    <symbol id="i-nova" viewBox="0 0 24 24"><path d="M12 2l2.4 7.6L22 12l-7.6 2.4L12 22l-2.4-7.6L2 12l7.6-2.4z" fill="currentColor"/></symbol>
    <symbol id="i-supernova" viewBox="0 0 24 24"><circle cx="12" cy="12" r="10" fill="none" stroke="currentColor" stroke-width="1.4"/><path d="M12 3l1.7 5 4.7-2.4-2.4 4.7 5 1.7-5 1.7 2.4 4.7-4.7-2.4L12 21l-1.7-5-4.7 2.4 2.4-4.7-5-1.7 5-1.7-2.4-4.7 4.7 2.4z" fill="currentColor"/></symbol>
    <symbol id="i-meteor" viewBox="0 0 24 24"><path d="M21 3L8 16" stroke="currentColor" stroke-width="2.4" stroke-linecap="round"/><path d="M17 3l-7 7M21 8l-6 6" stroke="currentColor" stroke-width="1.2" stroke-linecap="round"/><path d="M6.5 14.5l1.2 2.3 2.3 1.2-2.3 1.2-1.2 2.3-1.2-2.3L3 18l2.3-1.2z" fill="currentColor"/></symbol>
    <symbol id="i-sky" viewBox="0 0 24 24"><path d="M2 9c3-4 5 4 8 0s5 4 8 0 3 1 4 0M2 14c3-4 5 4 8 0s5 4 8 0 3 1 4 0M2 19c3-4 5 4 8 0s5 4 8 0 3 1 4 0" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round"/></symbol>
    <symbol id="i-planet" viewBox="0 0 24 24"><circle cx="12" cy="12" r="5" fill="currentColor"/><ellipse cx="12" cy="12" rx="10.5" ry="3.6" fill="none" stroke="currentColor" stroke-width="1.5" transform="rotate(-22 12 12)"/></symbol>
    <symbol id="i-uncertain" viewBox="0 0 24 24"><circle cx="12" cy="12" r="9.5" fill="none" stroke="currentColor" stroke-width="1.6" stroke-dasharray="3.2 2.6"/><path d="M9.2 9.6a2.9 2.9 0 1 1 4.3 2.5c-.9.5-1.5 1.1-1.5 2.2" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"/><circle cx="12" cy="17.2" r="1.1" fill="currentColor"/></symbol>
    <symbol id="r-china" viewBox="0 0 24 24"><path d="M7.5 7.5V3.5h2.6v4M13.9 7.5v-4h2.6v4" fill="none" stroke="currentColor" stroke-width="1.5"/><path d="M3.5 7.5h17v1.3h-1C19 13 16 16 12 16s-7-3-7.5-7.2h-1z" fill="currentColor"/><path d="M8 14.6l-1.6 6.4M16 14.6l1.6 6.4M12 16v5" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"/></symbol>
    <symbol id="r-meso" viewBox="0 0 24 24"><path d="M2.5 21h19v-3.6h-2.2v-3.6h-2.6v-3.6H14V6.6h-4v3.6H7.3v3.6H4.7v3.6H2.5zM11.2 21v-10h1.6v10z" fill="currentColor" fill-rule="evenodd"/><path d="M10.6 6.6V4h2.8v2.6" fill="none" stroke="currentColor" stroke-width="1.3"/></symbol>
    <symbol id="r-korea" viewBox="0 0 24 24"><path d="M4.5 21h15v-1.8h-15z" fill="currentColor"/><path d="M6.6 19.2C7.2 14.2 8.8 10.2 9.5 7h5c.7 3.2 2.3 7.2 2.9 12.2zM11 11.6h2v2.2h-2z" fill="currentColor" fill-rule="evenodd"/><path d="M8.8 3.2h6.4V7H8.8z" fill="none" stroke="currentColor" stroke-width="1.4"/></symbol>
    <symbol id="r-rome" viewBox="0 0 24 24"><g id="r-rome-branch" fill="currentColor"><path d="M11 20.5C5 19 3.5 12 6.5 4.5" fill="none" stroke="currentColor" stroke-width="1.3" stroke-linecap="round"/><ellipse cx="6.4" cy="19.8" rx="2.1" ry=".95" transform="rotate(25 6.4 19.8)"/><ellipse cx="3.9" cy="15.4" rx="2.1" ry=".95" transform="rotate(-40 3.9 15.4)"/><ellipse cx="3.4" cy="10.6" rx="2.1" ry=".95" transform="rotate(-75 3.4 10.6)"/><ellipse cx="4.6" cy="6.4" rx="1.9" ry=".9" transform="rotate(-105 4.6 6.4)"/><ellipse cx="8" cy="16.2" rx="1.9" ry=".9" transform="rotate(-55 8 16.2)"/><ellipse cx="6.9" cy="11.7" rx="1.9" ry=".9" transform="rotate(-85 6.9 11.7)"/><ellipse cx="7.6" cy="7.4" rx="1.7" ry=".85" transform="rotate(-110 7.6 7.4)"/></g><use href="#r-rome-branch" transform="matrix(-1 0 0 1 24 0)"/></symbol>
  </defs>
</svg>
<main>
  <header>
    <div class="kicker">Annals of the sky, 687 BCE to 185 CE</div>
    <h1>Sky events <em>before</em> SN 185</h1>
    <p class="lede">Comets, guest stars, fireballs and other sky events recorded between 687 BCE and 185 CE in the texts that we searched. Each icon marks the most likely type of the event, and its color marks the region that recorded it. Select a type in the list below to pick out its events on the timeline. A line joins records of the same year in different cultures.</p>
    <div class="legend" id="legend"></div>
  </header>
  <section class="frame chartrow"><div class="lanes" id="lanes" aria-hidden="true"></div><div class="scroll" id="scroll"><svg id="chart" role="group" aria-label="Timeline of events by culture"></svg></div></section>
  <section class="frame" id="detail" aria-live="polite"></section>
  <section style="display:flex;flex-direction:column;gap:16px">
    <h2>Register of records</h2>
    <div class="filters" id="filters"></div>
    <div class="frame tablewrap"><table><thead><tr><th>Year</th><th></th><th>Event</th><th>Recorded in</th><th>Source</th></tr></thead><tbody id="rows"></tbody></table></div>
    <p class="note">We assigned each type from the wording of the record: we class an object with a tail or motion as a comet, and a fixed object without a tail as a nova candidate. Korean dates follow the traditional reign years of the Samguk sagi, and many of its early entries are copied from Chinese histories. The time axis is compressed before 250 BCE.</p>
  </section>
</main>
<script>
const EVENTS = __DATA__;
const TYPES = {comet:"Comet", nova:"Guest star (nova candidate)", supernova:"Supernova", meteor:"Meteor or fireball", sky:"Sky glow or dimming", planet:"Planet by day", uncertain:"Comet or nova, unclear"};
const LANES = [["meso","Assyria and Babylonia",["Assyria","Babylonia"]],["china","China",["China"]],["korea","Korea",["Korea"]],["rome","Greece and Rome",["Greece","Rome","Judea"]]];
const laneOf = c => LANES.findIndex(l => l[2].includes(c));
const yr = y => y < 0 ? (-y) + " BCE" : y + " CE";
const NS = "http://www.w3.org/2000/svg";
const el = (n, a = {}, t) => { const e = document.createElementNS(NS, n); for (const k in a) e.setAttribute(k, a[k]); if (t != null) e.textContent = t; return e; };
const region = k => `<svg class="region" viewBox="0 0 24 24" aria-hidden="true" style="color:var(--c-${k})"><use href="#r-${k}"/></svg>`;
const cites = e => { const f = document.createDocumentFragment(); e.cites.forEach((c, i) => {
  if (i) f.append("; ");
  if (!c.url) { f.append(c.text); return; }
  const a = document.createElement("a"); a.href = c.url; a.textContent = c.text; a.target = "_blank"; a.rel = "noopener";
  a.addEventListener("click", ev => ev.stopPropagation()); f.append(a);
}); return f; };
const icon = (type, cls) => `<svg class="${cls || ""}" viewBox="0 0 24 24" aria-hidden="true"><use href="#i-${type}"/></svg>`;

// time scale: 1 px per year before 250 BCE, 5.4 px per year after
const X0 = 30, BREAK = -250, A = 1, B = 5.4;
const xOf = y => X0 + (y <= BREAK ? (y + 700) * A : (BREAK + 700) * A + (y - BREAK) * B);
const W = xOf(200) + 30, LH = 84, TOP = 38, H = TOP + LANES.length * LH + 34;

const chart = document.getElementById("chart");
chart.setAttribute("width", W); chart.setAttribute("height", H); chart.setAttribute("viewBox", `0 0 ${W} ${H}`);
const css = v => getComputedStyle(document.documentElement).getPropertyValue(v).trim();

LANES.forEach((l, i) => {
  const y = TOP + i * LH;
  chart.append(el("line", {x1: 0, x2: W, y1: y, y2: y, stroke: "var(--rule)"}));
  const d = document.createElement("div");
  d.style.top = y + "px"; d.style.height = LH + "px";
  d.innerHTML = `${region(l[0])}<span>${l[1]}</span>`;
  document.getElementById("lanes").append(d);
});
chart.append(el("line", {x1: 0, x2: W, y1: TOP + LANES.length * LH, y2: TOP + LANES.length * LH, stroke: "var(--rule)"}));
for (let y = -700; y <= 200; y += 50) {
  if (y === 0) continue;
  if (y < BREAK && (y % 100 || y === -300)) continue;
  const x = xOf(y);
  chart.append(el("line", {x1: x, x2: x, y1: TOP, y2: TOP + LANES.length * LH, stroke: "var(--rule)", "stroke-dasharray": "2 4"}));
  chart.append(el("text", {x, y: 24, "text-anchor": "middle", class: "tick"}, yr(y)));
  chart.append(el("text", {x, y: H - 10, "text-anchor": "middle", class: "tick"}, yr(y)));
}

// place icons: stagger within a lane when years are close
const last = LANES.map(() => [-99, -99, -99]);
const marks = [];
EVENTS.forEach((e, idx) => {
  const x = xOf(e.year);
  const lanes = [...new Set(e.cultures.map(laneOf))].sort();
  const pts = lanes.map(li => {
    let row = [1, 0, 2].find(r => x - last[li][r] >= 24);
    if (row === undefined) row = last[li].indexOf(Math.min(...last[li]));
    last[li][row] = x;
    return {li, y: TOP + li * LH + 20 + row * 22};
  });
  marks.push({e, idx, x, pts});
});
marks.forEach(m => { if (m.pts.length > 1) chart.append(el("line", {class: "join", "data-t": m.e.type, x1: m.x, x2: m.x, y1: m.pts[0].y, y2: m.pts[m.pts.length - 1].y, stroke: "var(--muted)", "stroke-width": 1, opacity: .55})); });
marks.forEach(m => m.pts.forEach(p => {
  const g = el("g", {class: "ev", "data-t": m.e.type, tabindex: 0, role: "button", "data-i": m.idx, "aria-label": `${yr(m.e.year)}: ${m.e.title}`});
  g.append(el("circle", {class: "hit", cx: m.x, cy: p.y, r: 13}));
  if (m.e.status === "lead") {
    g.append(el("circle", {class: "leadring", cx: m.x, cy: p.y, r: 16}));
    if (p === m.pts[0]) g.append(el("text", {class: "leadlabel", x: m.x + 22, y: p.y - 12}, "possible match, 210 BCE"));
  }
  const u = el("use", {href: `#i-${m.e.type}`, x: m.x - 10, y: p.y - 10, width: 20, height: 20});
  u.style.color = `var(--c-${LANES[p.li][0]})`;
  g.append(u);
  const t = el("title"); t.textContent = `${yr(m.e.year)}: ${m.e.title}`; g.append(t);
  g.addEventListener("click", () => select(m.idx, true));
  g.addEventListener("keydown", ev => { if (ev.key === "Enter" || ev.key === " ") { ev.preventDefault(); select(m.idx, true); } });
  chart.append(g);
}));

document.getElementById("legend").innerHTML =
  Object.keys(TYPES).map(t => `<button type="button" data-t="${t}" aria-pressed="false">${icon(t)}${TYPES[t]}</button>`).join("") +
  LANES.map(l => `<span>${region(l[0])}${l[1]}</span>`).join("");

const detail = document.getElementById("detail");
function select(i, fromChart) {
  const e = EVENTS[i];
  document.querySelectorAll("#chart .ev").forEach(g => g.classList.toggle("on", +g.dataset.i === i));
  const pill = e.status === "lead" ? '<span class="pill lead">Lead, unconfirmed match</span>' : e.status === "unchecked" ? '<span class="pill unchecked">Not checked against a catalog</span>' : "";
  detail.innerHTML = `${icon(e.type)}<div><div class="when">${yr(e.year)}${e.when ? ", " + e.when : ""} · ${TYPES[e.type]} · ${e.cultures.join(" and ")}</div><h3></h3><p></p><div class="src"></div></div>`;
  detail.querySelector("h3").textContent = e.title;
  detail.querySelector("p").innerHTML = pill;
  detail.querySelector("p").append(e.detail);
  detail.querySelector(".src").append("Source: ", cites(e));
  if (!fromChart) {
    const g = document.querySelector(`#chart .ev[data-i="${i}"]`), sc = document.getElementById("scroll");
    if (g) sc.scrollTo({left: Math.max(0, xOf(e.year) - sc.clientWidth / 2), behavior: matchMedia("(prefers-reduced-motion: reduce)").matches ? "auto" : "smooth"});
  }
}

let filter = null;
const rows = document.getElementById("rows");
function drawRows() {
  rows.innerHTML = "";
  EVENTS.forEach((e, i) => {
    if (filter && e.type !== filter) return;
    const tr = document.createElement("tr");
    if (e.status === "lead") tr.className = "rowlead";
    tr.innerHTML = `<td class="y">${yr(e.year)}</td><td class="i">${icon(e.type)}</td><td></td><td></td><td></td>`;
    tr.children[2].textContent = e.title;
    e.cultures.forEach(c => { const s = document.createElement("span"); s.className = "culture"; s.innerHTML = region(LANES[laneOf(c)][0]); s.append(c); tr.children[3].append(s); });
    tr.children[4].append(cites(e));
    tr.addEventListener("click", () => { select(i, false); detail.scrollIntoView({block: "nearest"}); });
    rows.append(tr);
  });
}
const fb = document.getElementById("filters");
[["", "All"], ...Object.entries(TYPES)].forEach(([t, label]) => {
  const n = t ? EVENTS.filter(e => e.type === t).length : EVENTS.length;
  const b = document.createElement("button");
  b.type = "button"; b.innerHTML = (t ? icon(t) : "") + `${label} <span>${n}</span>`;
  b.setAttribute("aria-pressed", t ? "false" : "true");
  b.dataset.t = t;
  b.addEventListener("click", () => setType(t || null));
  fb.append(b);
});
// One type choice drives the legend, the timeline highlight and the table filter.
function setType(t) {
  filter = t;
  fb.querySelectorAll("button").forEach(x => x.setAttribute("aria-pressed", x.dataset.t === (t || "")));
  document.querySelectorAll("#legend button").forEach(x => x.setAttribute("aria-pressed", x.dataset.t === t));
  chart.classList.toggle("focus", !!t);
  chart.querySelectorAll("[data-t]").forEach(n => n.classList.toggle("match", n.dataset.t === t));
  drawRows();
}
document.querySelectorAll("#legend button").forEach(b => b.addEventListener("click", () => setType(filter === b.dataset.t ? null : b.dataset.t)));
drawRows();
const leadI = EVENTS.findIndex(e => e.status === "lead");
select(leadI < 0 ? 0 : leadI, true);
document.getElementById("scroll").scrollLeft = Math.max(0, xOf(-250) - 40);
addEventListener("claude:export", e => e.detail.setRows("#rows", EVENTS.map(v => ({Year: yr(v.year), When: v.when, Type: TYPES[v.type], Event: v.title, "Recorded in": v.cultures.join(", "), Detail: v.detail, Source: v.source, Status: v.status}))));
</script>
</body>
</html>
"""


ORACC = "https://oracc.museum.upenn.edu"
KANRIPO = "https://github.com/kanripo"
LATIN = "https://www.thelatinlibrary.com"
THAYER = "https://penelope.uchicago.edu/Thayer/E/Roman/Texts"
WIKISOURCE = "https://zh.wikisource.org/wiki/%E4%B8%89%E5%9C%8B%E5%8F%B2%E8%A8%98"

# A citation in the source column, matched by regex, and the work it links to.
# Literature goes to the DOI where there is one, otherwise to its SciX record;
# primary texts go to the edition the project searched.
CITATIONS: list[tuple[str, str]] = [
    (r"Hoffmann, Vogt & Protte 2020", "https://doi.org/10.1002/asna.202013682"),
    (r"Yang & Hoffmann 2024", "https://doi.org/10.1088/1674-4527/ad89aa"),
    (r"Zhao, Strom & Jiang 2006", "https://doi.org/10.1088/1009-9271/6/5/17"),
    (r"Stephenson & Green 2009\b.*", "https://doi.org/10.1177/002182860904000104"),
    (r"Kronk 1999", "https://scixplorer.org/abs/1999ccc..book.....K/abstract"),
    (r"Yau 1988\b.*", "https://scixplorer.org/abs/1988PhDT........52Y/abstract"),
    (r"SAA 8 339 \(Oracc\)", f"{ORACC}/saao/saa08/P336489"),
    (r"SAA 8 456 \(Oracc\)", f"{ORACC}/saao/saa08/P237796"),
    (r"SAA 10 104 \(Oracc\)", f"{ORACC}/saao/saa10/P334747"),
    (r"ADART -234A \(Oracc\)", f"{ORACC}/adsd/adart2/X202340"),
    (r"ADART -209D \(Oracc\)", f"{ORACC}/adsd/adart2/X202094"),
    (r"ADART -163B \(Oracc\)", f"{ORACC}/adsd/adart3/X301632"),
    (r"ADART -162 \(Oracc\)", f"{ORACC}/adsd/adart3/X301620"),
    (r"ADART -109A \(Oracc\)", f"{ORACC}/adsd/adart3/X301091"),
    (r"Obsequens( \d+)?", "https://www.attalus.org/translate/obsequens.html"),
    # Kanripo's Shiji keeps all twelve annals in one file; the Qin annals start here.
    (r"Shiji 5", f"{KANRIPO}/KR2a0001/blob/master/KR2a0001_100.txt#L4959"),
    (r"Hanshu (?P<n>\d+)", KANRIPO + "/KR2a0007/blob/master/KR2a0007_{n:03d}.txt"),
    (r"Hanshu", f"{KANRIPO}/KR2a0007"),
    (r"Hou Hanshu (?P<n>\d+)", KANRIPO + "/KR2a0009/blob/master/KR2a0009_{n:03d}.txt"),
    (r"Kaiyuan zhanjing (?P<n>\d+)", KANRIPO + "/KR3g0018/blob/master/KR3g0018_{n:03d}.txt"),
    (r"Samguk sagi (?P<n>\d+)", WIKISOURCE + "/%E5%8D%B7{n:02d}"),
    (r"Samguk sagi", WIKISOURCE),
    (r"Barrett 1978 no\. \d+", "https://scixplorer.org/abs/1978JRASC..72...81B/abstract"),
    (r"Livy (?P<n>\d+)\.\d+", LATIN + "/livy/liv.{n}.shtml"),
    (r"Pliny, NH 2\.[\d\-,. ]+", LATIN + "/pliny.nh2.html"),
    (r"Seneca, NQ (?P<n>\d+)\.[\d\-,. ]+", LATIN + "/sen/sen.qn{n}.shtml"),
    (r"Cicero, De nat\. deor\. 2\.[\d\-,. ]+", LATIN + "/cicero/nd2.shtml"),
    (r"Justin 37\.[\d\-,. ]+", LATIN + "/justin/37.html"),
    (r"Tacitus, Ann\. (?P<n>\d+)\.[\d\-,. ]+", LATIN + "/tacitus/tac.ann{n}.shtml"),
    (r"Suetonius, Iul\. [\d.]+", LATIN + "/suetonius/suet.caesar.html"),
    (r"Suetonius, Claud\. [\d.]+", LATIN + "/suetonius/suet.claudius.html"),
    (r"Suetonius, Nero [\d.]+", LATIN + "/suetonius/suet.nero.html"),
    (r"Suetonius, Vesp\. [\d.]+", LATIN + "/suetonius/suet.vesp.html"),
    (r"Cassius Dio (?P<n>\d+)\.[\d\-,. ]+", THAYER + "/Cassius_Dio/{n}*.html"),
    (r"Plutarch, Caes\. [\d\-]+", THAYER + "/Plutarch/Lives/Caesar*.html"),
    (r"Plutarch, Luc\. [\d\-]+", THAYER + "/Plutarch/Lives/Lucullus*.html"),
    (r"Plutarch, Lys\. [\d\-]+", THAYER + "/Plutarch/Lives/Lysander*.html"),
    (r"Plutarch, Mar\. [\d\-]+", THAYER + "/Plutarch/Lives/Marius*.html"),
    (r"Plutarch, Tim\. [\d\-]+", THAYER + "/Plutarch/Lives/Timoleon*.html"),
    (r"Diodorus [\d.\-]+", THAYER + "/Diodorus_Siculus/home.html"),
    (r"Aristotle, Meteor\..*", "https://el.wikisource.org/wiki/%CE%9C%CE%B5%CF%84%CE%B5%CF%89%CF%81%CE%BF%CE%BB%CE%BF%CE%B3%CE%B9%CE%BA%CE%AC/%CE%91"),
    (r"Josephus, BJ 6\.[\d\-]+", "https://www.perseus.tufts.edu/hopper/text?doc=Perseus:text:1999.01.0148:book=6"),
    (r"Marmor Parium .*", "https://www-current.chs.harvard.edu/chapter/2-text-and-translation"),
]


def cite(source: str) -> list[dict]:
    """Split a source field on ';' and attach a link to each citation."""
    out = []
    for part in (x.strip() for x in source.split(";") if x.strip()):
        url = ""
        for pat, tmpl in CITATIONS:
            m = re.fullmatch(pat, part)
            if m:
                url = tmpl.format(**{k: int(v) for k, v in m.groupdict().items()})
                break
        else:
            print(f"no link for citation: {part}")
        out.append({"text": part, "url": url})
    return out


def build() -> Path:
    events = []
    with (DATA / "timeline.csv").open(encoding="utf-8") as f:
        for r in csv.DictReader(f):
            r["year"] = int(r["year"])
            r["cultures"] = r["cultures"].split("|")
            r["cites"] = cite(r["source"])
            events.append(r)
    events.sort(key=lambda r: r["year"])
    dest = OUT / "timeline" / "index.html"
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_text(PAGE.replace("__DATA__", json.dumps(events, ensure_ascii=False)),
                    encoding="utf-8", newline="\n")
    print(f"{len(events)} events -> {dest}")
    return dest
