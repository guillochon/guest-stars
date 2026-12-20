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
<title>Early guest stars</title>
<meta name="claude:search" content="A timeline of comets, guest stars, fireballs and other sky events recorded between 687 BCE and 185 CE in Chinese, Korean, Babylonian, Assyrian, Greek and Roman texts. Each event has an icon for its most likely type and appears in the lane of the culture that recorded it. Select an event to read the record and its source; filter the list by type.">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=IM+Fell+DW+Pica:ital@0;1&family=IM+Fell+DW+Pica+SC&family=Gentium+Book+Plus:ital,wght@0,400;0,700;1,400&display=swap" rel="stylesheet">
<style>
/* Layout: a plate from a printed annal. Four culture lanes on one scrolling time axis inside a
   double-ruled border; the register of records sits below as a ruled ledger.
   Type: Fell types (cut c. 1670) for display, Gentium Book for text, since it carries Akkadian diacritics.
   Color: celadon glaze and blue-black ink, as on a Han star map; an indigo rubric and a brass
   pointer; one pigment per culture (cinnabar, jade, lapis, Tyrian purple). By night the plate
   turns to a lacquered dark green. */
:root {
  --paper: #d9e1d6;
  --panel: #e6ece1;
  --ink: #14202a;
  --muted: #4a5a58;
  --rule: #9daca3;
  --accent: #8a5f12;
  --rubric: #243f86;
  --lead: #b0490c;
  --c-china: #b4271b;
  --c-korea: #17694f;
  --c-meso: #2e62b8;
  --c-rome: #772c84;
  --display: "IM Fell DW Pica", "Gentium Book Plus", Georgia, serif;
  --caps: "IM Fell DW Pica SC", "IM Fell DW Pica", Georgia, serif;
  --body: "Gentium Book Plus", "Iowan Old Style", Georgia, serif;
}
@media (prefers-color-scheme: dark) {
  :root:not([data-theme="light"]) {
    color-scheme: dark;
    --paper: #0b1716; --panel: #10211f; --ink: #e2e9da; --muted: #93a69c; --rule: #2c4641;
    --accent: #dcb15c; --rubric: #9fb8f5; --lead: #f0a15a;
    --c-china: #ff8466; --c-korea: #5fd0a5; --c-meso: #86aaf7; --c-rome: #d79be3;
  }
}
:root[data-theme="dark"] {
  color-scheme: dark;
  --paper: #0b1716; --panel: #10211f; --ink: #e2e9da; --muted: #93a69c; --rule: #2c4641;
  --accent: #dcb15c; --rubric: #9fb8f5; --lead: #f0a15a;
  --c-china: #ff8466; --c-korea: #5fd0a5; --c-meso: #86aaf7; --c-rome: #d79be3;
}
* { box-sizing: border-box; }
html, body { margin: 0; }
body {
  background-color: var(--paper);
  background-image: radial-gradient(circle at 1px 1px, color-mix(in srgb, var(--ink) 13%, transparent) 1px, transparent 1.4px);
  background-size: 22px 22px;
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
.scroll { overflow-x: auto; flex: 1; min-width: 0; scrollbar-width: none; }
.scroll::-webkit-scrollbar { display: none; }
.scrubrow { display: flex; border-top: 3px double var(--ink); }
.scrublabel { flex: none; width: 124px; border-right: 1px solid var(--ink); font-family: var(--caps); font-size: 13px; letter-spacing: .06em; color: var(--muted); display: flex; align-items: center; padding: 0 12px; line-height: 1.15; }
#scrub { flex: 1; min-width: 0; height: 52px; cursor: grab; touch-action: none; position: relative; }
#scrub:active { cursor: grabbing; }
#scrub:focus { outline: none; }
#scrub:focus-visible { outline: 2px solid var(--accent); outline-offset: -3px; }
#scrub svg { display: block; width: 100%; height: 100%; }
#scrub .base { stroke: var(--ink); stroke-width: 1; }
#scrub .tk { stroke: var(--muted); stroke-width: 1; }
#scrub .tk.minor { stroke: var(--rule); }
#scrub .tl { fill: var(--muted); font-family: var(--display); font-style: italic; font-size: 12px; }
#scrub .dot { opacity: .85; }
#scrub .win { fill: color-mix(in srgb, var(--accent) 14%, transparent); stroke: var(--accent); stroke-width: 1.2; }
#scrub .winedge { stroke: var(--accent); stroke-width: 3; stroke-linecap: square; }
#scrub .grip { stroke: var(--accent); stroke-width: 1; }
#scrub .shade { fill: color-mix(in srgb, var(--paper) 55%, transparent); }
.chartrow { display: flex; }
.lanes { flex: none; width: 124px; border-right: 1px solid var(--ink); position: relative; font-family: var(--caps); font-size: 14px; letter-spacing: .04em; color: var(--ink); }
.lanes div { position: absolute; left: 12px; right: 6px; display: flex; gap: 8px; align-items: center; line-height: 1.15; }
@media (max-width: 520px) { .lanes, .scrublabel { width: 92px; font-size: 12px; } }
#chart { display: block; }
#chart text { font-family: var(--body); fill: var(--muted); font-size: 13px; }
#chart .tick { font-family: var(--display); font-style: italic; font-size: 14px; fill: var(--ink); }
#chart .ev { cursor: pointer; }
#chart .ev:focus { outline: none; }
#chart .ev:focus-visible .hit, #chart .ev.on .hit { stroke: var(--accent); stroke-width: 1.5; fill: color-mix(in srgb, var(--accent) 13%, transparent); }
#chart .hit { fill: transparent; stroke: transparent; }
#chart .arc { fill: none; stroke: var(--accent); stroke-width: 1.3; stroke-dasharray: 5 3; opacity: .7; transition: opacity .2s; }
#chart .loose { stroke: var(--accent); stroke-width: 1.1; stroke-dasharray: 1 3; stroke-linecap: round; opacity: .8; }
#chart.focus .loose:not(.match) { opacity: .08; }
#chart .ghost use { color: var(--muted); opacity: .42; }
#chart .ghost:hover use, #chart .ghost.on use { opacity: .8; }
.ghosticon { width: 19px; height: 19px; color: var(--muted); opacity: .5; }
.lanes .tracklabel { font-family: var(--body); font-style: italic; font-size: 13px; letter-spacing: 0; color: var(--muted); }
.lanes .tracklabel svg.region { width: 18px; height: 18px; }
#chart .arc.hot { opacity: 1; stroke-width: 2; }
#chart .arclabel { fill: var(--accent); font-family: var(--display); font-style: italic; font-size: 13px; }
#chart.focus .arc:not(.match), #chart.focus .arclabel:not(.match) { opacity: .08; }
#chart .pos, .legend .pos { fill: var(--panel); stroke: var(--ink); stroke-width: 1.1; }
#chart .posdot, .legend .posdot { fill: var(--ink); }
#chart .leadring { fill: none; stroke: var(--lead); stroke-width: 1.5; stroke-dasharray: 2 3; }
#chart .leadlabel { fill: var(--lead); font-family: var(--display); font-style: italic; font-size: 15px; }
#detail { padding: 22px 26px; display: flex; gap: 20px; align-items: flex-start; min-height: 120px; }
#detail > svg { width: 46px; height: 46px; flex: none; color: var(--rubric); }
#detail .when { font-family: var(--caps); font-size: 14px; letter-spacing: .08em; color: var(--muted); }
#detail h3 { font-family: var(--display); font-size: 30px; line-height: 1.1; margin: 4px 0 10px; font-weight: 400; text-wrap: balance; }
#detail .body { flex: 1; min-width: 0; }
#detail .returns { margin-top: 8px; font-style: italic; color: var(--accent); font-size: 15px; }
.skymap { flex: none; width: 570px; margin: 0; }
.skymap svg { width: 100%; height: auto; display: block; border: 1px solid var(--rule); background: var(--paper); }
.skymap figcaption, .skymap .none { font-size: 14px; font-style: italic; color: var(--muted); margin-top: 6px; line-height: 1.35; }
.skymap .none { border: 1px dotted var(--rule); padding: 14px; margin: 0; }
.skymap .grid { stroke: var(--rule); stroke-width: .4; fill: none; }
.skymap .eq { stroke: var(--muted); stroke-width: .5; stroke-dasharray: 3 2; fill: none; }
.skymap .ecl { stroke: var(--lead); stroke-width: .6; stroke-dasharray: 1 2; fill: none; }
.skymap .con { stroke: var(--muted); stroke-width: .45; fill: none; opacity: .6; }
.skymap .star { fill: var(--ink); }
.skymap .patch { fill: color-mix(in srgb, var(--lead) 30%, transparent); stroke: var(--lead); stroke-width: .8; }
.skymap .pname { fill: var(--lead); font-family: var(--display); font-style: italic; font-size: 12px; paint-order: stroke; stroke: var(--paper); stroke-width: 3px; }
.skymap .axis { fill: var(--muted); font-size: 9px; font-family: var(--body); }
@media (max-width: 1100px) { .skymap { width: 100%; max-width: 640px; } #detail { flex-wrap: wrap; } #detail .body { flex-basis: 70%; } }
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
    <div class="kicker">Annals of the sky before the supernova of 185 CE</div>
    <h1>Early <em>guest</em> stars</h1>
    <p class="lede">Comets, guest stars, fireballs and other sky events recorded between 687 BCE and 185 CE in the texts that we searched. Each icon marks the most likely type of the event, and its color marks the region that recorded it. Select a type in the list below to pick out its events on the timeline. A line joins records of the same year in different cultures, and dashed arcs join the returns of Halley's comet. A faint comet in the top row marks a return with no record, from the comet's computed orbit; a dotted line ties it to a record that falls within a year of it. Select an event to read its record and to see the part of the sky that the record names.</p>
    <div class="legend" id="legend"></div>
  </header>
  <section class="frame"><div class="chartrow"><div class="lanes" id="lanes" aria-hidden="true"></div><div class="scroll" id="scroll"><svg id="chart" role="group" aria-label="Timeline of events by culture"></svg></div></div><div class="scrubrow"><div class="scrublabel" aria-hidden="true">All years</div><div id="scrub" role="scrollbar" tabindex="0" aria-controls="scroll" aria-orientation="horizontal" aria-label="Years shown on the timeline"></div></div></section>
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
const SKY = __SKY__;
const ARCS = __ARCS__;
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
// TRACK: the row above the lanes for computed returns that no record matches
const W = xOf(200) + 30, LH = 84, TOP = 72, TRACK = 52, H = TOP + LANES.length * LH + 34;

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
{ const d = document.createElement("div"); d.className = "tracklabel"; d.style.top = (TRACK - 16) + "px"; d.style.height = "32px";
  d.innerHTML = `<svg class="region ghosticon" viewBox="0 0 24 24" aria-hidden="true"><use href="#i-comet"/></svg><span>Halley, computed</span>`;
  document.getElementById("lanes").append(d); }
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
  if (e.computed) { marks.push({e, idx, x, pts: [{li: -1, y: TRACK}]}); return; }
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
// arcs between returns of one object, bowed upward; the label gives the interval in years
const arcsOf = {};
ARCS.forEach((a, ai) => a.pts.slice(1).forEach((q, k) => {
  const p = a.pts[k], m1 = marks.find(m => m.idx === p.i), m2 = marks.find(m => m.idx === q.i);
  const yOf = (m, c) => c ? m.pts.find(t => LANES[t.li][2].includes(c)).y : m.pts[0].y;
  const y1 = yOf(m1, p.culture), y2 = yOf(m2, q.culture);
  // a cubic whose two control points sit at the same height, so the arc rises from both ends
  // without overshooting; it stays below the year labels at the top
  const x1 = m1.x, x2 = m2.x, top = Math.min(y1, y2) - 11, dx = x2 - x1;
  const apex = Math.max(30, top - Math.min(60, dx * .22));
  const path = el("path", {class: "arc", "data-t": "comet", "data-a": ai, d: `M${x1},${y1 - 11} C${x1 + dx * .3},${apex} ${x2 - dx * .3},${apex} ${x2},${y2 - 11}`});
  const t = el("title"); t.textContent = `${a.label}: ${yr(m1.e.year)} to ${yr(m2.e.year)}`; path.append(t);
  chart.append(path);
  chart.append(el("text", {class: "arclabel", "data-t": "comet", x: (x1 + x2) / 2, y: .25 * (y1 + y2 - 22) / 2 + .75 * apex + 13, "text-anchor": "middle"}, `${m2.e.year - m1.e.year - (m1.e.year < 0 && m2.e.year > 0 ? 1 : 0)} yr`));
  [p.i, q.i].forEach(i => (arcsOf[i] = arcsOf[i] || new Set()).add(ai));
}));
// loose ties: a dotted line from a computed return to each record within a year of it
const looseOf = {};
ARCS.forEach((a, ai) => a.pts.forEach((p, n) => p.loose.forEach(li => {
  looseOf[li] = {ai, n};
  const g = marks.find(m => m.idx === p.i), r = marks.find(m => m.idx === li);
  r.pts.forEach(t => chart.append(el("line", {class: "loose", "data-t": "comet", x1: g.x, y1: TRACK + 9, x2: r.x, y2: t.y - 11})));
})));
marks.forEach(m => m.pts.forEach(p => {
  if (m.e.computed) {
    const g = el("g", {class: "ev ghost", "data-t": m.e.type, tabindex: 0, role: "button", "data-i": m.idx, "aria-label": `${yr(m.e.year)}: ${m.e.title}`});
    g.append(el("circle", {class: "hit", cx: m.x, cy: p.y, r: 12}));
    g.append(el("use", {href: "#i-comet", x: m.x - 9, y: p.y - 9, width: 18, height: 18}));
    const t = el("title"); t.textContent = `${yr(m.e.year)}: ${m.e.title}`; g.append(t);
    g.addEventListener("click", () => select(m.idx, true));
    g.addEventListener("keydown", ev => { if (ev.key === "Enter" || ev.key === " ") { ev.preventDefault(); select(m.idx, true); } });
    chart.append(g); return;
  }
  const g = el("g", {class: "ev", "data-t": m.e.type, tabindex: 0, role: "button", "data-i": m.idx, "aria-label": `${yr(m.e.year)}: ${m.e.title}`});
  g.append(el("circle", {class: "hit", cx: m.x, cy: p.y, r: 13}));
  if (m.e.status === "lead") {
    g.append(el("circle", {class: "leadring", cx: m.x, cy: p.y, r: 16}));
    if (p === m.pts[0]) g.append(el("text", {class: "leadlabel", x: m.x + 22, y: p.y - 12}, "possible match, 210 BCE"));
  }
  const u = el("use", {href: `#i-${m.e.type}`, x: m.x - 10, y: p.y - 10, width: 20, height: 20});
  u.style.color = `var(--c-${LANES[p.li][0]})`;
  g.append(u);
  if (m.e.sky.length) { g.append(el("circle", {class: "pos", cx: m.x + 9, cy: p.y - 9, r: 3.4})); g.append(el("circle", {class: "posdot", cx: m.x + 9, cy: p.y - 9, r: 1.1})); }
  const t = el("title"); t.textContent = `${yr(m.e.year)}: ${m.e.title}`; g.append(t);
  g.addEventListener("click", () => select(m.idx, true));
  g.addEventListener("keydown", ev => { if (ev.key === "Enter" || ev.key === " ") { ev.preventDefault(); select(m.idx, true); } });
  chart.append(g);
}));

// Scrubber: the whole time axis in miniature, with every event as a dot in its lane and a
// window that shows, and moves, the span in view.
const scroller = document.getElementById("scroll"), scrub = document.getElementById("scrub");
let sk = 1, winEl = null;
function drawScrub() {
  const SW = scrub.clientWidth, SH = 52; sk = SW / W;
  const s = el("svg", {viewBox: `0 0 ${SW} ${SH}`, "aria-hidden": "true"});
  const base = 30;
  s.append(el("line", {class: "base", x1: 0, x2: SW, y1: base, y2: base}));
  for (let y = -700; y <= 200; y += 25) {
    if (y === 0) continue;
    const major = y % 100 === 0 || y === -250, x = xOf(y) * sk;
    if (y < BREAK && y % 100) continue;
    s.append(el("line", {class: "tk" + (major ? "" : " minor"), x1: x, x2: x, y1: base, y2: base + (major ? 7 : 4)}));
    if (major && y < 200 && (y >= BREAK || y % 200 === 0)) s.append(el("text", {class: "tl", x, y: base + 19, "text-anchor": "middle"}, y < 0 ? -y : y));
  }
  const x0 = xOf(0) * sk;
  s.append(el("line", {class: "tk", x1: x0, x2: x0, y1: base - 4, y2: base + 9}));
  s.append(el("text", {class: "tl", x: x0 - 5, y: base + 19, "text-anchor": "end"}, "BCE"));
  s.append(el("text", {class: "tl", x: x0 + 5, y: base + 19}, "CE"));
  marks.forEach(m => m.pts.forEach(p => p.li >= 0 && s.append(el("rect", {class: "dot", x: m.x * sk - 1.2, y: 5 + p.li * 6, width: 2.4, height: 3.6, fill: `var(--c-${LANES[p.li][0]})`}))));
  winEl = el("g");
  winEl.append(el("rect", {class: "win", y: 1.5, height: base - 1.5}));
  winEl.append(el("line", {class: "winedge", y1: 1, y2: base}), el("line", {class: "winedge", y1: 1, y2: base}));
  s.append(winEl);
  scrub.replaceChildren(s);
  placeWin();
}
function placeWin() {
  if (!winEl) return;
  const x = scroller.scrollLeft * sk, w = Math.max(14, scroller.clientWidth * sk);
  const [r, l1, l2] = winEl.children;
  r.setAttribute("x", x); r.setAttribute("width", w);
  l1.setAttribute("x1", x); l1.setAttribute("x2", x); l2.setAttribute("x1", x + w); l2.setAttribute("x2", x + w);
  const first = Math.round(yearAt(scroller.scrollLeft)), lastY = Math.round(yearAt(scroller.scrollLeft + scroller.clientWidth));
  scrub.setAttribute("aria-valuemin", 0); scrub.setAttribute("aria-valuemax", 100);
  scrub.setAttribute("aria-valuenow", Math.round(100 * scroller.scrollLeft / Math.max(1, scroller.scrollWidth - scroller.clientWidth)));
  scrub.setAttribute("aria-valuetext", `${yr(first || 1)} to ${yr(lastY || 1)}`);
}
const yearAt = x => x <= xOf(BREAK) ? (x - X0) / A - 700 : BREAK + (x - xOf(BREAK)) / B;
let drag = null;
scrub.addEventListener("pointerdown", ev => {
  const r = scrub.getBoundingClientRect(), px = ev.clientX - r.left, x0 = scroller.scrollLeft * sk, w = scroller.clientWidth * sk;
  drag = px >= x0 && px <= x0 + w ? px - x0 : w / 2;
  scroller.scrollLeft = (px - drag) / sk;
  scrub.setPointerCapture(ev.pointerId);
});
scrub.addEventListener("pointermove", ev => { if (drag === null) return; const r = scrub.getBoundingClientRect(); scroller.scrollLeft = (ev.clientX - r.left - drag) / sk; });
scrub.addEventListener("pointerup", () => { drag = null; });
scrub.addEventListener("keydown", ev => {
  const step = { ArrowLeft: -120, ArrowRight: 120, PageUp: -scroller.clientWidth, PageDown: scroller.clientWidth }[ev.key];
  if (step) { scroller.scrollLeft += step; ev.preventDefault(); }
  if (ev.key === "Home") { scroller.scrollLeft = 0; ev.preventDefault(); }
  if (ev.key === "End") { scroller.scrollLeft = scroller.scrollWidth; ev.preventDefault(); }
});
scroller.addEventListener("scroll", placeWin, {passive: true});
addEventListener("resize", drawScrub);
drawScrub();

document.getElementById("legend").innerHTML =
  Object.keys(TYPES).map(t => `<button type="button" data-t="${t}" aria-pressed="false">${icon(t)}${TYPES[t]}</button>`).join("") +
  LANES.map(l => `<span>${region(l[0])}${l[1]}</span>`).join("") +
  `<span><svg class="ghosticon" viewBox="0 0 24 24" aria-hidden="true"><use href="#i-comet"/></svg>Halley's comet, computed return with no record</span>` +
  `<span><svg viewBox="0 0 12 12" aria-hidden="true" style="width:13px;height:13px"><circle class="pos" cx="6" cy="6" r="4.6"/><circle class="posdot" cx="6" cy="6" r="1.5"/></svg>Place in the sky named; select for a map</span>`;

const detail = document.getElementById("detail");
function select(i, fromChart) {
  const e = EVENTS[i];
  document.querySelectorAll("#chart .ev").forEach(g => g.classList.toggle("on", +g.dataset.i === i));
  const pill = e.computed ? '<span class="pill unchecked">Computed, not a record</span>' : e.status === "lead" ? '<span class="pill lead">Lead, unconfirmed match</span>' : e.status === "unchecked" ? '<span class="pill unchecked">Not checked against a catalog</span>' : "";
  detail.innerHTML = `${icon(e.type)}<div class="body"><div class="when">${yr(e.year)}${e.when ? ", " + e.when : ""} · ${e.computed ? "Halley's comet · computed from its orbit" : TYPES[e.type] + " · " + e.cultures.join(" and ")}</div><h3></h3><p></p><div class="src"></div></div>`;
  detail.append(skyMap(e));
  const hot = arcsOf[i] || new Set();
  chart.querySelectorAll(".arc").forEach(a => a.classList.toggle("hot", hot.has(+a.dataset.a)));
  const note = text => { const r = document.createElement("div"); r.className = "returns"; r.textContent = text;
    detail.querySelector(".body").insertBefore(r, detail.querySelector(".src")); };
  hot.forEach(ai => { const a = ARCS[ai], n = a.pts.findIndex(p => p.i === i);
    note(`Return ${n + 1} of the ${a.pts.length} returns of ${a.label} between ${yr(EVENTS[a.pts[0].i].year)} and ${yr(EVENTS[a.pts[a.pts.length - 1].i].year)}; perihelion ${a.pts[n].date}. The dashed arcs join them.`); });
  if (looseOf[i]) { const {ai, n} = looseOf[i], a = ARCS[ai];
    chart.querySelectorAll(".arc").forEach(x => x.classList.toggle("hot", +x.dataset.a === ai));
    note(`Possibly ${a.label}: it passed perihelion on ${a.pts[n].date}, by the computed orbit. The dotted line joins this record to that return.`); }
  detail.querySelector("h3").textContent = e.title;
  detail.querySelector("p").innerHTML = pill;
  detail.querySelector("p").append(e.detail);
  detail.querySelector(".src").append("Source: ", cites(e));
  if (!fromChart) {
    const g = document.querySelector(`#chart .ev[data-i="${i}"]`), sc = document.getElementById("scroll");
    if (g) sc.scrollTo({left: Math.max(0, xOf(e.year) - sc.clientWidth / 2), behavior: matchMedia("(prefers-reduced-motion: reduce)").matches ? "auto" : "smooth"});
  }
}

// Sky map: equirectangular, right ascension increasing to the left as on the sky,
// declination -60 to +90. One unit per degree.
const DEC0 = 90, DEC1 = -60, MW = 360, MH = DEC0 - DEC1;
const mx = ra => MW - ra, my = dec => DEC0 - dec;
const RAD = Math.PI / 180;
function circle(c) {
  // a small circle of angular radius c.r around (c.ra, c.dec), unwrapped in right ascension
  const pts = [], d = c.r * RAD, la = c.dec * RAD;
  let prev = null;
  for (let k = 0; k <= 48; k++) {
    const th = k / 48 * 2 * Math.PI;
    const lat = Math.asin(Math.sin(la) * Math.cos(d) + Math.cos(la) * Math.sin(d) * Math.cos(th));
    let ra = c.ra + Math.atan2(Math.sin(th) * Math.sin(d) * Math.cos(la), Math.cos(d) - Math.sin(la) * Math.sin(lat)) / RAD;
    if (prev !== null) while (ra - prev > 180) ra -= 360; while (prev !== null && prev - ra > 180) ra += 360;
    prev = ra; pts.push([ra, lat / RAD]);
  }
  return pts;
}
function skyMap(e) {
  const fig = document.createElement("figure"); fig.className = "skymap";
  if (e.computed) { fig.innerHTML = '<p class="none">A computed return: no record gives a place in the sky.</p>'; return fig; }
  if (!e.sky.length) { fig.innerHTML = '<p class="none">The record names no place in the sky, so we show no map.</p>'; return fig; }
  const s = el("svg", {viewBox: `-14 -4 ${MW + 18} ${MH + 16}`, role: "img", "aria-label": `Sky map shading ${e.sky.map(a => a.name).join(", ")}`});
  const cp = el("clipPath", {id: "skyclip"}); cp.append(el("rect", {x: 0, y: 0, width: MW, height: MH})); s.append(cp);
  const g = el("g", {"clip-path": "url(#skyclip)"}); s.append(g);
  for (let ra = 0; ra <= 360; ra += 30) g.append(el("line", {class: "grid", x1: mx(ra), x2: mx(ra), y1: 0, y2: MH}));
  for (let dec = -60; dec <= 90; dec += 30) g.append(el("line", {class: dec ? "grid" : "eq", x1: 0, x2: MW, y1: my(dec), y2: my(dec)}));
  let ecl = ""; for (let ra = 0; ra <= 360; ra += 5) ecl += `${ra ? "L" : "M"}${mx(ra)},${my(Math.atan(Math.sin(ra * RAD) * Math.tan(23.44 * RAD)) / RAD)}`;
  g.append(el("path", {class: "ecl", d: ecl}));
  SKY.lines.forEach(l => { let d = ""; l.forEach((p, k) => { d += (k && Math.abs(p[0] - l[k - 1][0]) < 180 ? "L" : "M") + `${mx(p[0])},${my(p[1])}`; }); g.append(el("path", {class: "con", d})); });
  SKY.stars.forEach(([ra, dec, mag]) => { if (dec >= DEC1) g.append(el("circle", {class: "star", cx: mx(ra), cy: my(dec), r: Math.max(.35, 2.1 - mag * .4)})); });
  e.sky.forEach(a => {
    let pts = circle(a);
    if (a.dec + a.r >= 90) pts = [[0, a.dec - a.r], [360, a.dec - a.r], [360, 90], [0, 90]];
    [-360, 0, 360].forEach(sh => g.append(el("polygon", {class: "patch", points: pts.map(([ra, dec]) => `${mx(ra + sh)},${my(Math.min(90, dec))}`).join(" ")})));
  });
  const seen = new Set();
  e.sky.forEach(a => { const k = a.ra + "," + a.dec; if (seen.has(k)) return; seen.add(k);
    const y = a.dec + a.r >= 90 ? my(a.dec - a.r) + 12 : my(a.dec) - a.r - 3;
    g.append(el("text", {class: "pname", x: Math.min(MW - 20, Math.max(20, mx(a.ra))), y: Math.max(9, y), "text-anchor": "middle"}, a.name)); });
  for (let h = 0; h < 24; h += 4) s.append(el("text", {class: "axis", x: mx(h * 15), y: MH + 9, "text-anchor": "middle"}, h + "h"));
  [60, 30, 0, -30].forEach(d => s.append(el("text", {class: "axis", x: -2, y: my(d) + 2.5, "text-anchor": "end"}, (d > 0 ? "+" : d < 0 ? "−" : "") + Math.abs(d) + "°")));
  fig.append(s);
  const cap = document.createElement("figcaption");
  cap.textContent = `Shaded: the part of the sky that the text names (${e.sky.map(a => a.name).join(", ")}). The patches are approximate and show where the object was, not its path. Stars to magnitude 4.5 with the Western constellation figures; east is to the left; dotted line: ecliptic.`;
  fig.append(cap);
  return fig;
}

let filter = null;
const rows = document.getElementById("rows");
function drawRows() {
  rows.innerHTML = "";
  EVENTS.forEach((e, i) => {
    if (e.computed || (filter && e.type !== filter)) return;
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
  const n = EVENTS.filter(e => !e.computed && (!t || e.type === t)).length;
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
addEventListener("claude:export", e => e.detail.setRows("#rows", EVENTS.filter(v => !v.computed).map(v => ({Year: yr(v.year), When: v.when, Type: TYPES[v.type], Event: v.title, "Recorded in": v.cultures.join(", "), Detail: v.detail, Source: v.source, Status: v.status}))));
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
    (r"Ho 1962 nos?\.? [\d*, ]+", "https://doi.org/10.1016/0083-6656(62)90007-7"),
    (r"Hasegawa 1980", "https://doi.org/10.1016/0083-6656(80)90005-7"),
    (r"Ramsey 2007 (no\.|app\.) \w+", "https://doi.org/10.1177/002182860703800203"),
    (r"Stothers 1979", "https://doi.org/10.1086/352156"),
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
    # The ten tables (Shiji 13-22) are KR2a0001_201 to _210.
    (r"Shiji 14", f"{KANRIPO}/KR2a0001/blob/master/KR2a0001_202.txt"),
    (r"Shiji 15", f"{KANRIPO}/KR2a0001/blob/master/KR2a0001_203.txt"),
    (r"Hanshu (?P<n>\d+)", KANRIPO + "/KR2a0007/blob/master/KR2a0007_{n:03d}.txt"),
    (r"Hanshu", f"{KANRIPO}/KR2a0007"),
    (r"Hou Hanshu (?P<n>\d+)", KANRIPO + "/KR2a0009/blob/master/KR2a0009_{n:03d}.txt"),
    (r"Kaiyuan zhanjing (?P<n>\d+)", KANRIPO + "/KR3g0018/blob/master/KR3g0018_{n:03d}.txt"),
    (r"Samguk sagi (?P<n>\d+)", WIKISOURCE + "/%E5%8D%B7{n:02d}"),
    (r"Samguk sagi", WIKISOURCE),
    (r"Barrett 1978 nos?\.? [\d, ]+", "https://scixplorer.org/abs/1978JRASC..72...81B/abstract"),
    (r"Livy (?P<n>\d+)\.[\d.]+", LATIN + "/livy/liv.{n}.shtml"),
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
    (r"Lucan (?P<n>\d+)\.[\d\-]+", LATIN + "/lucan/lucan{n}.shtml"),
    (r"Silius (?P<n>\d+)\.[\d\-]+", LATIN + "/silius/silius{n}.shtml"),
    (r"Juvenal (?P<n>\d+)\.[\d\-]+", LATIN + "/juvenal/{n}.shtml"),
    (r"Hist\. Aug\., Ant\. Pius [\d.]+", LATIN + "/sha/ant.shtml"),
    (r"Cicero, Cat\. (?P<n>\d+)\.[\d\-]+", LATIN + "/cicero/cat{n}.shtml"),
    (r"Orosius (?P<n>\d+)\.[\d.\-]+", LATIN + "/orosius/orosius{n}.shtml"),
    (r"Dionysius, Ant\. Rom\. (?P<n>\d+)\.[\d.\-]+", THAYER + "/Dionysius_of_Halicarnassus/{n}A*.html"),
    (r"Diodorus [\d.\-]+", THAYER + "/Diodorus_Siculus/home.html"),
    (r"Aristotle, Meteor\..*", "https://el.wikisource.org/wiki/%CE%9C%CE%B5%CF%84%CE%B5%CF%89%CF%81%CE%BF%CE%BB%CE%BF%CE%B3%CE%B9%CE%BA%CE%AC/%CE%91"),
    (r"Josephus, BJ 6\.[\d\-]+", "https://www.perseus.tufts.edu/hopper/text?doc=Perseus:text:1999.01.0148:book=6"),
    (r"Marmor Parium .*", "https://www-current.chs.harvard.edu/chapter/2-text-and-translation"),
]


# Where the named lunar mansions, asterisms and constellations lie: J2000 right ascension and
# declination of the determinative star or the middle of the group, and a radius in degrees
# that covers the group. Names are matched as whole words in an event's title and detail.
# Ambiguous romanizations (the three mansions spelled Wei, and Yi) are left out on purpose.
ASTERISMS: dict[str, tuple[float, float, float]] = {
    "Jiao": (201.3, -11.2, 5), "Kang": (213.2, -10.3, 5), "Fang": (239.7, -26.1, 5),
    "Dachen": (247.4, -26.4, 4), "Antares": (247.4, -26.4, 4), "Ji": (271.5, -30.4, 5),
    "Nandou": (283.0, -27.0, 7), "Qianniu": (305.3, -14.8, 5), "Wunü": (311.9, -9.5, 5),
    "Xu": (322.9, -5.6, 5), "Yingshi": (346.2, 15.2, 6), "Dongbi": (3.3, 15.2, 6),
    "Kui": (15.0, 28.0, 8), "Lou": (28.7, 20.8, 5), "Mao": (56.9, 24.1, 4), "Bi": (67.0, 17.0, 6),
    "Shen": (83.0, 0.0, 9), "Dongjing": (95.7, 22.5, 7), "Yugui": (127.9, 18.1, 4),
    "Liu": (129.4, 5.7, 5), "Zhang": (147.9, -14.8, 6),
    "Ziwei": (0.0, 80.0, 14), "Zigong": (0.0, 80.0, 14), "pole": (0.0, 86.0, 6),
    "Taiwei": (177.0, 10.0, 10), "Tianshi": (255.0, 10.0, 14), "Xuanyuan": (150.0, 22.0, 10),
    "Dipper": (180.0, 55.0, 12), "Dajiao": (213.9, 19.2, 4), "Sheti": (214.0, 16.0, 6),
    "Zhaoyao": (218.0, 38.3, 4), "Genghe": (221.0, 27.0, 4), "Guansuo": (234.0, 28.0, 5),
    "Corona": (234.0, 28.0, 5), "Tianji": (255.0, 27.0, 6), "Zhinü": (279.2, 38.8, 4),
    "Dizuo": (258.7, 14.4, 4), "Scorpius": (250.0, -30.0, 10), "Hegu": (297.7, 8.9, 4),
    "Wangliang": (2.3, 59.1, 5), "Gedao": (25.0, 65.0, 5), "Juanshe": (58.0, 40.0, 4),
    "Tianchuan": (51.0, 49.9, 5), "Santai": (145.0, 45.0, 10), "Tianyuan": (62.0, -18.0, 8),
    "Langhu": (105.0, -22.0, 8), "Hu": (111.0, -27.0, 6), "Yulin": (340.0, -15.0, 8),
    "Zuozhifa": (184.9, -0.7, 3), "Nanmen": (211.0, -55.0, 5),
}
# Every perihelion of comet 1P/Halley on the time axis, joined by arcs: (year, Julian date,
# culture of the record to join or None). From 240 BCE the dates are Yeomans & Kiang's (1981),
# as tabulated by Yau (1988, Table 3.2). Before that no observation fixes the orbit, and the dates
# come from JPL Horizons' solution for the return of 240 BCE (record 90000001) integrated
# backward, which matches Yeomans & Kiang to 0.1 day at 240 BCE; they may be off by weeks.
HALLEY = [(-691, "16 Sep", None), (-616, "5 Mar", None), (-540, "3 Feb", None), (-466, "2 Jul", None),
          (-391, "30 Aug", None), (-315, "31 Aug", None), (-240, "25 May", "China"),
          (-164, "12 Nov", "Babylonia"), (-87, "6 Aug", "China"), (-12, "10 Oct", "China"),
          (66, "26 Jan", "China"), (141, "22 Mar", "China")]
HORIZONS = "https://ssd.jpl.nasa.gov/horizons/app.html#/"


def yr(y: int) -> str:
    return f"{-y} BCE" if y < 0 else f"{y} CE"


def near_comet(e: dict, year: int) -> bool:
    """A record that may be a comet and falls within a year of the given year."""
    gap = abs(e["year"] - year) - (1 if (e["year"] < 0) != (year < 0) else 0)
    return gap <= 1 and (e["type"] in ("comet", "uncertain") or "comet" in e["title"].lower())


def halley(events: list[dict]) -> dict:
    """Join recorded returns, add a computed marker for each return with no record, and tie
    records that fall within a year of an unrecorded return to it loosely."""
    pts, ghosts = [], []
    for year, date, culture in HALLEY:
        if culture:
            hits = [i for i, e in enumerate(events) if e["year"] == year and culture in e["cultures"]
                    and "Halley" in e["title"]]
            assert len(hits) == 1, (year, culture, hits)
            pts.append({"i": hits[0], "culture": culture, "date": f"{date} {yr(year)}", "loose": []})
            continue
        loose = [i for i, e in enumerate(events) if near_comet(e, year)]
        names = "; ".join(f"\u201c{events[i]['title']}\u201d ({' and '.join(events[i]['cultures'])}, "
                          f"{yr(events[i]['year'])})" for i in loose)
        detail = (f"Halley's comet passed perihelion on {date} {yr(year)} (Julian calendar). The date comes "
                  "from JPL's orbit for the return of 240 BCE, integrated backward; no record before 240 BCE "
                  "fixes the orbit, so it may be off by weeks. ")
        detail += (f"Records within a year of it that may be this return: {names}. The dotted lines join them."
                   if loose else "No record on this timeline is dated to this return.")
        ghosts.append({"year": year, "when": date, "type": "comet", "cultures": [], "computed": True,
                       "title": "Halley's comet, computed return", "detail": detail, "status": "computed",
                       "source": "JPL Horizons, 1P record 90000001",
                       "cites": [{"text": "JPL Horizons, 1P record 90000001", "url": HORIZONS}], "sky": []})
        pts.append({"ghost": len(ghosts) - 1, "date": f"{date} {yr(year)}", "loose": loose})
    base = len(events)
    events.extend(ghosts)
    for q in pts:
        if "ghost" in q:
            q["i"] = base + q.pop("ghost")
    return {"name": "1P/Halley", "label": "Halley's comet", "pts": pts}


def sky(e: dict) -> list[dict]:
    """Asterisms named in an event's record, in the order in which the text names them."""
    text = f"{e['title']} {e['detail']}"
    hits = []
    for name, (ra, dec, rad) in ASTERISMS.items():
        m = re.search(rf"(?<![\w-]){re.escape(name)}(?![\w-])", text)
        if m:
            hits.append((m.start(), {"name": name, "ra": ra, "dec": dec, "r": rad}))
    return [h for _, h in sorted(hits, key=lambda h: h[0])]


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
            r["sky"] = sky(r)
            events.append(r)
    events.sort(key=lambda r: r["year"])
    arcs = [halley(events)]
    stars = json.loads((DATA / "sky.json").read_text(encoding="utf-8"))
    dest = OUT / "timeline" / "index.html"
    dest.parent.mkdir(parents=True, exist_ok=True)
    page = (PAGE.replace("__DATA__", json.dumps(events, ensure_ascii=False))
            .replace("__SKY__", json.dumps({"stars": stars["stars"], "lines": stars["lines"]}, separators=(",", ":")))
            .replace("__ARCS__", json.dumps(arcs)))
    dest.write_text(page, encoding="utf-8", newline="\n")
    print(f"{sum(not e.get('computed') for e in events)} events and "
          f"{sum(bool(e.get('computed')) for e in events)} computed returns -> {dest}")
    return dest
