"""Render data/timeline.csv as a single HTML page: out/timeline/index.html."""

from __future__ import annotations

import csv
import functools
import html
import json
import math
import re
import shutil
from pathlib import Path

from . import DATA, OUT, ROOT, citations, excerpts, lightcurves
from .grade import LANE, grade, overrides
from .paragraphs import GROUPS, arrangements, paragraphs
from .places import land, observers, packed, places

PAGE = r"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Guest stars</title>
<link rel="icon" type="image/png" sizes="48x48" href="favicon.png">
<link rel="icon" type="image/svg+xml" sizes="any" href="favicon.svg">
<link rel="apple-touch-icon" href="apple-touch-icon.png">
<meta name="claude:search" content="A timeline of comets, guest stars, fireballs and other sky events recorded from antiquity to 1900, with firm dates from 687 BCE, in the texts, catalogs and oral traditions of Asia, the Near East, India, Africa, Europe, the Americas and Oceania. Each event has an icon for its most likely type and appears in the lane of the culture that recorded it. Select an event to read the record and its source; filter the list by type.">
<link rel="alternate" type="text/csv" href="guest-stars.csv" title="Every record as CSV, with a link for each source">
<link rel="alternate" type="text/plain" href="llms.txt" title="A plain-text guide to this page and its data, for agents">
<script type="application/ld+json">__LD__</script>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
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
.topbar { display: flex; flex-wrap: wrap; justify-content: space-between; align-items: baseline; gap: 4px 28px; }
.toplinks { display: flex; flex-wrap: wrap; gap: 4px 20px; color: var(--muted); }
.byline { font-style: italic; }
.toplinks a { color: inherit; text-decoration: underline; text-decoration-color: var(--rule); text-underline-offset: 2px; }
.toplinks a:hover { color: var(--rubric); text-decoration-color: currentColor; }
.headgrid { display: grid; grid-template-columns: minmax(0, 66ch) minmax(0, 1fr); gap: 18px 40px; align-items: start; }
.headtext { display: flex; flex-direction: column; gap: 14px; }
/* The outer frame line, 4px outside the button, meets the top of the letters of the title, 5px down its box. */
.plate { margin: 9px 4px 0 0; }
.platebtn { display: block; position: relative; width: 100%; padding: 0; border: 1px solid var(--ink); box-shadow: 0 0 0 3px var(--paper), 0 0 0 4px var(--ink); background: var(--panel); cursor: pointer; line-height: 0; }
.platebtn img { width: 100%; height: auto; display: block; }
.platebtn:focus-visible { outline: 2px solid var(--accent); outline-offset: 6px; }
.plate .ring { position: absolute; left: 48.7%; top: 74.9%; width: 7.9%; aspect-ratio: 1; box-sizing: border-box; translate: -50% -50%; border: 1.6px solid var(--lead); border-radius: 50%; animation: halo 2.8s ease-in-out infinite; }
.plate .ringlabel { position: absolute; left: 54%; top: 78.5%; font-family: var(--display); font-style: italic; font-size: 13px; line-height: 1; color: #7a2a05; background: color-mix(in srgb, #efe4cf 85%, transparent); padding: 2px 5px; opacity: 0; transition: opacity .2s; }
.platebtn:hover .ringlabel, .platebtn:focus-visible .ringlabel { opacity: 1; }
@keyframes halo { 0%, 100% { transform: scale(.85); opacity: .95; } 50% { transform: scale(1.25); opacity: .35; } }
@media (prefers-reduced-motion: reduce) { .plate .ring { animation: none; } }
.plate figcaption { font-size: 14px; font-style: italic; color: var(--muted); margin-top: 12px; line-height: 1.38; }
:root[data-theme="dark"] .platebtn img { filter: brightness(.86) contrast(1.04); }
@media (prefers-color-scheme: dark) { :root:not([data-theme="light"]) .platebtn img { filter: brightness(.86) contrast(1.04); } }
@media (max-width: 980px) { .headgrid { grid-template-columns: 1fr; } .plate { display: none; } }
.legend { display: grid; grid-template-columns: 7.5em 1fr; gap: 14px 24px; font-size: 15px; font-style: italic; color: var(--muted); clear: both; }
.legend .items { display: flex; flex-wrap: wrap; gap: 6px 22px; align-items: center; }
.legend .items.marks { display: grid; grid-template-columns: repeat(4, 1fr); column-gap: 16px; justify-items: start; }
.legend .marks svg { width: 24px; height: 24px; margin-left: -2px; flex: none; }
/* The marks are drawn as on the chart, with the thin lines a little stronger, since each stands alone here. */
.legend .conf { fill: none; stroke: currentColor; stroke-width: 1.2; stroke-opacity: .7; }
.legend .faded { opacity: .45; }
.legend .faint { opacity: .25; }
.legend .leadring { fill: none; stroke: var(--lead); stroke-width: 1.5; stroke-dasharray: 2 3; }
.legend .join { stroke: var(--muted); stroke-width: 1.2; }
.legend .arc { fill: none; stroke: var(--accent); stroke-width: 1.4; stroke-dasharray: 5 3; opacity: .8; }
.legend .loose { stroke: var(--accent); stroke-width: 1.6; stroke-dasharray: 1 3; stroke-linecap: round; opacity: .8; }
.legend .span { stroke: var(--muted); stroke-width: 3; stroke-linecap: round; opacity: .5; }
.legend .span.open { stroke-dasharray: 3 4; }
@media (max-width: 980px) { .legend { grid-template-columns: 1fr; gap: 4px; } .legend .items:not(:last-child) { margin-bottom: 12px; } .legend .items.marks { grid-template-columns: repeat(auto-fill, minmax(215px, 1fr)); } }
/* On a phone the groups that filter nothing are folded; their heading opens them. */
.fold { display: none; }
@media (max-width: 620px) {
  .fold { display: flex; align-items: center; gap: 7px; width: 100%; min-height: 32px; padding: 1px 0; font: inherit; color: inherit; letter-spacing: inherit; background: none; border: 0; cursor: pointer; }
  .fold:focus-visible { outline: 2px solid var(--accent); outline-offset: 3px; }
  .fold::after { content: ""; width: 6px; height: 6px; border: solid var(--muted); border-width: 0 1.5px 1.5px 0; transform: translateY(-2px) rotate(45deg); }
  .fold[aria-expanded="true"]::after { transform: translateY(1px) rotate(225deg); }
  .fold + .plain, .folded { display: none !important; }
  .legendlabel:has(.fold[aria-expanded="false"]) { margin-bottom: 2px; }
}
.legend span { display: inline-flex; align-items: center; gap: 7px; }
.legend svg { width: 19px; height: 19px; color: var(--ink); }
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
/* The opaque background, the same as the frame's, lets the browser scroll the chart as a layer of its own. */
.scroll { cursor: grab; background: var(--panel); will-change: scroll-position; }
.scroll.panning, .scroll.panning * { cursor: grabbing !important; user-select: none; }
.lanes .lanelabel { cursor: help; }
.lanes .lanelabel span { border-bottom: 1px dotted var(--rule); }
.lanes .lanelabel:hover span { border-bottom-color: var(--ink); }
.lanetip { position: fixed; z-index: 20; background: var(--panel); border: 1px solid var(--ink); box-shadow: 0 0 0 3px var(--paper), 0 0 0 4px var(--ink), 0 10px 28px rgb(0 0 0 / .22); padding: 12px 16px 12px; min-width: 210px; max-width: 360px; pointer-events: none; }
.lanetip .tiphead { font-family: var(--caps); font-size: 14px; letter-spacing: .08em; color: var(--rubric); border-bottom: 3px double var(--ink); padding-bottom: 4px; margin-bottom: 6px; }
.lanetip .regionall + .tiphead { margin-top: 12px; }
.lanetip ul { list-style: none; margin: 0; padding: 0; columns: 2; column-gap: 22px; }
.lanetip ul:has(li:only-child), .lanetip ul:has(li:nth-child(2):last-child) { columns: 1; }
.lanetip li { display: flex; align-items: center; gap: 6px; font-size: 15px; line-height: 1.5; break-inside: avoid; white-space: nowrap; }
.lanetip li svg.region { width: 15px; height: 15px; }
.lanetip li span { flex: 1; }
.lanetip li i { font-size: 13px; color: var(--muted); font-variant-numeric: tabular-nums; }
/* The list of a lane's cultures can be pointed at, and a culture in it chosen. */
.lanetip:not(.centtip) { pointer-events: auto; max-width: min(440px, calc(100vw - 16px)); max-height: calc(100vh - 16px); overflow-y: auto; overscroll-behavior: contain; }
.lanetip li button { flex: 1; display: flex; align-items: center; gap: 6px; font: inherit; color: inherit; text-align: left; background: none; border: 0; padding: 0; cursor: pointer; }
.lanetip li button:hover span { text-decoration: underline; text-underline-offset: 3px; }
.lanetip li button:hover span, .lanetip li button[aria-pressed="true"] { color: var(--rubric); }
.lanetip .showall { font: inherit; font-size: 14px; color: var(--rubric); background: none; border: 0; border-bottom: 1px solid currentColor; padding: 0; margin-top: 6px; cursor: pointer; }
.lanetip .showall:disabled { visibility: hidden; }
.lanetip .regionall { display: block; font: inherit; font-size: 14px; color: var(--ink); background: none; border: 0; border-bottom: 1px dotted currentColor; padding: 0; margin-top: 4px; cursor: pointer; }
.lanetip .regionall:hover, .lanetip .regionall[aria-pressed="true"] { color: var(--rubric); }
.lanes .lanelabel.chosen span { color: var(--rubric); border-bottom: 1px solid var(--rubric); }
.types[hidden] { display: none; }
.lanetip p { font-size: 13px; font-style: italic; color: var(--muted); margin-top: 8px; border-top: 1px dotted var(--rule); padding-top: 5px; }
/* Records per century: stacked columns, one color and icon per region, below the register. */
.centframe { padding: 16px 18px 10px; }
.centkey { display: flex; flex-wrap: wrap; gap: 6px 20px; margin: 0 0 8px; padding: 0; list-style: none; font-size: 15px; }
.centkey li { display: flex; align-items: center; gap: 6px; }
.centkey .sw { width: 12px; height: 12px; border-radius: 2px; }
.centkey svg.region { width: 17px; height: 17px; }
#cent { display: block; width: 100%; height: 340px; overflow: visible; }
#cent .grid { stroke: var(--rule); stroke-width: 1; stroke-dasharray: 2 3; }
#cent .base { stroke: var(--ink); stroke-width: 1.2; }
#cent .gap { stroke: var(--ink); stroke-width: 1.2; fill: none; }
#cent text { font-family: var(--body); fill: var(--muted); font-size: 13px; font-variant-numeric: tabular-nums; }
#cent text.era { font-family: var(--caps); letter-spacing: .08em; fill: var(--ink); }
#cent .col { cursor: default; }
#cent .col .hit { fill: transparent; }
#cent .col:hover .hit, #cent .col.on .hit { fill: color-mix(in srgb, var(--accent) 10%, transparent); }
#cent .seg { stroke: var(--panel); stroke-width: 2; }
.centtip td { padding: 0; }
details.centtable { margin-top: 6px; font-size: 15px; }
details.centtable summary { cursor: pointer; color: var(--muted); font-style: italic; }
details.centtable table { margin-top: 8px; font-size: 14px; }
details.centtable th, details.centtable td { padding: 4px 10px; text-align: right; font: inherit; font-size: 14px; color: var(--ink); font-style: normal; position: static; }
details.centtable th { font-family: var(--caps); letter-spacing: .06em; border-bottom: 1px solid var(--ink); background: none; }
details.centtable th:first-child, details.centtable td:first-child { text-align: left; }
details.centtable tbody tr { cursor: default; }
details.centtable tbody tr:hover td { background: none; }
.scrubrow { display: flex; border-top: 3px double var(--ink); }
.scrublabel { flex: none; width: 144px; border-right: 1px solid var(--ink); font-family: var(--caps); font-size: 13px; letter-spacing: .06em; color: var(--muted); display: flex; align-items: center; padding: 0 12px; line-height: 1.15; }
#scrub { flex: 1; min-width: 0; height: 52px; cursor: grab; touch-action: none; position: relative; }
#scrub:active { cursor: grabbing; }
#scrub:focus { outline: none; }
#scrub:focus-visible { outline: 2px solid var(--accent); outline-offset: -3px; }
#scrub svg { display: block; width: 100%; height: 100%; }
#scrub .winbox { position: absolute; inset: 0; overflow: hidden; }
#scrub .winlayer { overflow: visible; will-change: transform; }
#scrub .base { stroke: var(--ink); stroke-width: 1; }
#scrub .tk { stroke: var(--muted); stroke-width: 1; }
#scrub .tk.minor { stroke: var(--rule); }
#scrub .tl { fill: var(--muted); font-family: var(--display); font-style: italic; font-size: 12px; }
#scrub .dot { fill-opacity: .85; }  /* not opacity, which would make each of the thousands of dots a paint layer */
#scrub .win { fill: color-mix(in srgb, var(--accent) 14%, transparent); stroke: var(--accent); stroke-width: 1.2; }
#scrub .winedge { stroke: var(--accent); stroke-width: 3; stroke-linecap: square; }
#scrub .grip { stroke: var(--accent); stroke-width: 1; }
#scrub .shade { fill: color-mix(in srgb, var(--paper) 55%, transparent); }
.chartrow { display: flex; position: relative; }
.compact { position: absolute; left: 0; bottom: 0; box-sizing: border-box; width: 144px; height: 33px; padding: 0 6px 0 12px; display: flex; align-items: center; gap: 8px; font-family: var(--caps); font-size: 13px; letter-spacing: .04em; color: var(--muted); cursor: pointer; white-space: nowrap; }
.compact i { font-style: normal; }
.compact input { width: 14px; height: 14px; margin: 0; flex: none; accent-color: var(--accent); cursor: pointer; }
.compact:hover { color: var(--ink); }
.compact input:focus-visible { outline: 2px solid var(--accent); outline-offset: 2px; }
@media (max-width: 520px) { .compact { width: 44px; padding: 0; flex-direction: column; justify-content: center; gap: 2px; font-size: 9.5px; letter-spacing: 0; line-height: 1; } .compact i { display: none; } .compact input { width: 13px; height: 13px; } }
.lanes { flex: none; width: 144px; border-right: 1px solid var(--ink); position: relative; font-family: var(--caps); font-size: 14px; letter-spacing: .04em; color: var(--ink); }
.lanes div { position: absolute; left: 12px; right: 6px; display: flex; gap: 8px; align-items: center; line-height: 1.15; }
@media (max-width: 520px) { .lanes, .scrublabel { width: 44px; font-size: 11px; } .lanes div { left: 9px; } .lanes div span { display: none; } .scrublabel { font-size: 0; } }
#chart { display: block; }
#chart text { font-family: var(--body); fill: var(--muted); font-size: 13px; }
#chart .tick { font-family: var(--display); font-style: italic; font-size: 14px; fill: var(--ink); }
#chart .ev { cursor: pointer; }
#chart .ev.g-uncertain use { opacity: .45; }
#chart .ev.g-story use { opacity: .3; filter: grayscale(1); }
#chart .ev .conf { fill: none; stroke: currentColor; stroke-width: 1.2; stroke-opacity: .55; }
/* a recorded event's icon brightens under the pointer, or under one of its object's arcs; a dim one also becomes more solid */
#chart .ev:not(.ghost):hover use, #chart .ev.over:not(.ghost) use { filter: brightness(1.35); }
#chart .ev.g-uncertain:hover use, #chart .ev.g-uncertain.over use { opacity: .8; }
#chart .ev.g-story:not(.ghost):hover use, #chart .ev.g-story.over:not(.ghost) use { opacity: .65; filter: grayscale(1) brightness(1.35); }
#chart .ev.below, #chart .join.below { display: none; }
/* The filters stick to the top of the page once it scrolls past them; the notes on the levels scroll away beneath. */
html { scroll-padding-top: calc(var(--bar, 0px) + 12px); }
.filterhead { margin-bottom: -20px; }
.filterbar { position: sticky; top: 0; z-index: 10; display: flex; flex-direction: column; gap: 8px; padding: 8px 0; border-bottom: 1px solid transparent; }
.filterbar.stuck { background: var(--paper); box-shadow: 0 0 0 100vmax var(--paper); clip-path: inset(0 -100vmax); border-bottom-color: var(--ink); }
.filterbar, .trustnotes { font-size: 15px; font-style: italic; color: var(--muted); }
.types, .trust, .trustnotes { display: grid; grid-template-columns: 7.5em 1fr; gap: 0 24px; }
.trust, .trustnotes { grid-template-columns: 7.5em 1.25fr .9fr .9fr 2fr; }
.types .strip { display: flex; flex-wrap: wrap; gap: 4px 20px; }
.trust .strip { display: contents; }
.legendlabel { font-family: var(--caps); font-style: normal; letter-spacing: .08em; font-size: 13px; line-height: 26px; color: var(--ink); }
.filterbar button { font: inherit; color: inherit; background: none; border: 0; border-bottom: 1px solid transparent; padding: 1px 0; cursor: pointer; display: inline-flex; align-items: center; justify-self: start; gap: 7px; white-space: nowrap; }
.filterbar button svg { width: 19px; height: 19px; flex: none; color: var(--ink); }
.filterbar button span { font-style: normal; font-size: 13px; }
.filterbar button:hover { color: var(--ink); border-bottom-color: var(--rule); }
.filterbar button[aria-pressed="true"] { color: var(--rubric); border-bottom-color: var(--rubric); }
.filterbar button[aria-pressed="true"] svg { color: var(--rubric); }
.filterbar button:focus-visible { outline: 2px solid var(--accent); outline-offset: 3px; }
.trust .sw { display: inline-block; flex: none; width: 11px; height: 11px; border-radius: 50%; background: var(--ink); }
.trust .sw.g-confirmed { box-shadow: 0 0 0 2px var(--panel), 0 0 0 3.2px var(--ink); }
.trust .sw.g-uncertain { opacity: .45; }
.trust .sw.g-story { opacity: .25; }
.trustnotes { margin-top: -28px; }
.trustnotes p { margin: 0; font-size: 14px; line-height: 1.4; max-width: 66ch; text-wrap: pretty; }
.trustnotes p b { display: none; }
/* On a narrow screen each filter is one line that scrolls sideways, so that the bar stays low. */
@media (max-width: 980px) {
  .types, .trust { grid-template-columns: 3.2em minmax(0, 1fr); gap: 0 10px; }
  .types .strip, .trust .strip { display: flex; flex-wrap: nowrap; gap: 20px; overflow-x: auto; scrollbar-width: none; padding: 3px 26px 3px 3px; mask-image: linear-gradient(to right, #000 calc(100% - 30px), transparent); }
  .strip::-webkit-scrollbar { display: none; }
  .filterbar button { flex: none; }
  .trustnotes { grid-template-columns: 1fr 1fr; gap: 10px 24px; margin-top: -20px; }
  .trustnotes > :first-child, .trustnotes > .fold { grid-column: 1 / -1; }
  .trustnotes p b { display: inline; font-weight: normal; color: var(--ink); }
}
@media (max-width: 620px) { .trustnotes { grid-template-columns: 1fr; } }
@media (max-height: 480px) { .filterbar { position: static; } html { scroll-padding-top: 0; } }
.trustline { margin-top: 10px; font-size: 15px; color: var(--muted); }
.trustline b { font-family: var(--caps); font-weight: normal; letter-spacing: .06em; color: var(--ink); }
#rows tr.g-uncertain td { opacity: .7; }
#rows tr.g-story td { opacity: .5; }
#chart .ev:focus { outline: none; }
#chart .ev:focus-visible .hit, #chart .ev.on .hit { stroke: var(--accent); stroke-width: 1.5; fill: color-mix(in srgb, var(--accent) 13%, transparent); }
#chart .hit { fill: transparent; stroke: transparent; }
#chart .arc { fill: none; stroke: var(--accent); stroke-width: 1.3; stroke-dasharray: 5 3; opacity: .3; transition: opacity .2s; }
#chart .loose { stroke: var(--accent); stroke-width: 1.1; stroke-dasharray: 1 3; stroke-linecap: round; opacity: .35; }
#chart .join { opacity: .22; }
#chart .join.hot, #chart .loose.hot { opacity: 1; }
#chart .arclabel { opacity: .5; transition: opacity .2s; }
#chart .arclabel.hot { opacity: 1; }
#chart.focus .loose:not(.match) { opacity: .08; }
#chart .span { stroke: var(--muted); stroke-width: 3; opacity: .22; stroke-linecap: round; }
#chart .span.open { stroke-dasharray: 3 4; }
#chart .ghost use { color: var(--muted); opacity: .42; }
#chart .ghost:hover use, #chart .ghost.over use, #chart .ghost.on use { opacity: .8; }
.ghosticon { width: 19px; height: 19px; color: var(--muted); opacity: .5; }
.lanes .tracklabel { font-family: var(--body); font-style: italic; font-size: 12px;  letter-spacing: 0; color: var(--muted); }
.lanes .tracklabel svg.region { width: 18px; height: 18px; }
.lanes .tracklabel[hidden] { display: none; }
#chart .arc.hot, #chart .arc.over { opacity: 1; stroke-width: 2; }
#chart .arclabel.over { opacity: 1; }
#chart .archit { fill: none; stroke: transparent; stroke-width: 10; pointer-events: stroke; }
#chart .archit, #chart .arclabel { cursor: pointer; }
#chart .arclabel { fill: var(--accent); font-family: var(--display); font-style: italic; font-size: 13px; }
#chart.focus .arc:not(.match), #chart.focus .arclabel:not(.match) { opacity: .08; }
#chart .pos, .legend .pos { fill: var(--panel); stroke: var(--ink); stroke-width: 1.1; }
#chart .posdot, .legend .posdot { fill: var(--ink); }
#chart .leadring { fill: none; stroke: var(--lead); stroke-width: 1.5; stroke-dasharray: 2 3; }
#chart .leadlabel { fill: var(--lead); font-family: var(--display); font-style: italic; font-size: 15px; }
/* The maps float at the right, so that a long text runs on below them at the full width. */
#detail { padding: 22px 26px; display: flow-root; min-height: 120px; }
#detail > svg { float: left; width: 46px; height: 46px; color: var(--rubric); }
#detail .when { font-family: var(--caps); font-size: 14px; letter-spacing: .08em; color: var(--muted); }
#detail h3 { font-family: var(--display); font-size: 30px; line-height: 1.1; margin: 4px 0 10px; font-weight: 400; text-wrap: balance; }
#detail .body { margin-left: 66px; }
#detail .body p { max-width: none; text-wrap: pretty; }
#detail .body p + p { margin-top: .75em; }
#detail .where { font-family: var(--caps); font-weight: normal; letter-spacing: .06em; color: var(--rubric); margin-right: .2em; }
#detail .where::after { content: "."; }
#detail .returns { margin-top: 8px; font-style: italic; color: var(--accent); font-size: 15px; }
.skymap { flex: none; width: 570px; margin: 0; }
.skymap .enlarge svg, .skymap .pan svg { width: 100%; height: auto; display: block; border: 1px solid var(--rule); background: var(--paper); }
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
.skymap .enlarge { display: block; width: 100%; margin: 0; padding: 0; border: 0; background: none; font: inherit; cursor: zoom-in; }
.skymap .enlarge:hover svg { border-color: var(--muted); }
.skymap .enlarge:focus-visible, #bigmap .close:focus-visible { outline: 2px solid var(--rubric); outline-offset: 2px; }
/* The sky map and, below it, the world map of the observers. */
.maps { float: right; width: 570px; margin: 0 0 16px 26px; display: flex; flex-direction: column; gap: 18px; }
.maps .skymap { width: 100%; }
.worldmap .land { fill: color-mix(in srgb, var(--muted) 26%, var(--paper)); stroke: var(--muted); stroke-linejoin: round; }
.worldmap .leader { stroke: var(--c); opacity: .85; }
.worldmap .mark circle:not(.ring, .hit) { fill: var(--c); stroke: var(--paper); }
.worldmap .mark .half { fill: var(--c); }
.worldmap .mark.hollow circle:not(.ring, .hit) { fill: var(--paper); stroke: var(--c); }
.worldmap .mark.hollow .half { fill: none; stroke: var(--c); }
.worldmap .mapkey { display: flex; flex-wrap: wrap; gap: 2px 16px; margin-bottom: 4px; font-style: normal; color: var(--ink); }
.worldmap .mapkey svg, .observers svg { width: 1.15em; height: 1.15em; vertical-align: -.2em; margin-right: 5px; }
.worldmap .mdate { fill: var(--ink); font-family: var(--body); paint-order: stroke; stroke: var(--paper); stroke-linejoin: round; }
.worldmap .mdate.loose { fill: var(--muted); font-style: italic; }
.observers { list-style: none; margin: 10px 0 0; padding: 0; columns: 3 260px; column-gap: 30px; font-size: 15px; line-height: 1.4; }
.observers li { break-inside: avoid; padding: 0 0 5px; }
.observers i { color: var(--muted); }
#bigmap { box-sizing: border-box; width: 100vw; max-width: none; max-height: 100dvh; margin: auto 0; padding: 12px 20px 16px; border: 0; background: var(--panel); color: var(--ink); overflow: auto; }
#bigmap::backdrop { background: rgb(0 0 0 / .65); }
#bigmap .bar { display: flex; justify-content: space-between; align-items: center; gap: 16px; margin-bottom: 8px; }
#bigmap h2 { margin: 0; font-family: var(--display); font-size: 24px; font-weight: 400; line-height: 1.15; }
#bigmap .close { flex: none; min-height: 40px; padding: 4px 16px; border: 1px solid var(--rule); background: none; color: inherit; font-family: var(--body); font-size: 16px; cursor: pointer; }
#bigmap .skymap { width: 100%; max-width: none; }
#bigmap .pan { overflow-x: auto; }
/* As wide as the window, unless that would make the map taller than the window. */
#bigmap .skymap .pan svg { width: min(100%, (100dvh - 150px) * 378 / 196); min-width: 820px; margin: 0 auto; }
#bigmap .worldmap .pan svg { width: min(100%, (100dvh - 170px) * 360 / 144); }
#bigmap .axis { font-size: 4.5px; }
#bigmap .grid, #bigmap .con { stroke-width: .25; }
#bigmap .eq, #bigmap .ecl { stroke-width: .35; }
#bigmap .patch { stroke-width: .4; }
#bigmap .pname { font-size: 7px; stroke-width: 1.8px; }
@media (max-width: 1100px) { #detail { display: flex; flex-wrap: wrap; gap: 20px; align-items: flex-start; } #detail .body { margin: 0; flex: 1 1 70%; min-width: 0; } .maps { order: 1; float: none; margin: 0; width: 100%; max-width: 640px; } }
#detail .src { color: var(--muted); font-size: 15px; font-style: italic; margin-top: 10px; padding-top: 8px; border-top: 1px dotted var(--rule); }
.pill { font-family: var(--caps); font-size: 14px; letter-spacing: .06em; margin-right: 8px; }
.pill::after { content: "."; }
.pill.lead { color: var(--lead); }
.pill.unchecked { color: var(--muted); }
.findrow { display: flex; align-items: center; gap: 18px; flex-wrap: wrap; }
.find { flex: 1; max-width: 560px; min-width: 240px; display: flex; align-items: center; gap: 10px; background: var(--panel); border: 1px solid var(--ink); box-shadow: 0 0 0 3px var(--paper), 0 0 0 4px var(--ink); padding: 7px 12px; }
.find:focus-within { box-shadow: 0 0 0 3px var(--paper), 0 0 0 4px var(--accent); border-color: var(--accent); }
.find svg { width: 18px; height: 18px; flex: none; color: var(--muted); }
.find input { flex: 1; min-width: 0; font: inherit; font-size: 17px; font-style: italic; color: var(--ink); background: none; border: 0; outline: none; padding: 0; }
.find input::placeholder { color: var(--muted); opacity: .8; }
.find input::-webkit-search-cancel-button { cursor: pointer; }
.dl { margin-left: auto; display: inline-flex; align-items: center; gap: 7px; font-family: var(--caps); font-size: 15px; letter-spacing: .06em; color: var(--ink); text-decoration: none; border: 1px solid var(--ink); background: var(--panel); padding: 6px 13px; }
.dl svg { width: 17px; height: 17px; }
.dl:hover { color: var(--rubric); border-color: var(--rubric); }
.dl:focus-visible { outline: 2px solid var(--accent); outline-offset: 3px; }
.found { font-family: var(--caps); font-size: 14px; letter-spacing: .06em; color: var(--rubric); }
.aka { font-style: italic; color: var(--rubric); }
#detail h3 .aka { font-size: .82em; }
#rows tr.ghost td:nth-child(4) { font-style: italic; color: var(--muted); }
#rows tr.empty td { font-style: italic; color: var(--muted); text-align: center; padding: 24px; cursor: default; }
/* The register scrolls in a frame whose scrollbar we draw ourselves: a brass slider in a ruled
   channel. Browsers' own scrollbars are hidden, since Firefox will not draw a wide one. */
.regframe { display: flex; }
.tablewrap { flex: 1; min-width: 0; max-height: min(560px, 70vh); overflow: auto; overscroll-behavior: contain; overflow-anchor: none; scrollbar-width: none; }
.tablewrap::-webkit-scrollbar { display: none; }
/* Only the rows near the view exist; a padding body above and below stands in for the others. The
   probe is an unseen table whose rows decide the column widths (see drawRows). */
#tablewrap tbody.pad td { padding: 0; border: 0; }
.probe { position: absolute; height: 0; overflow: hidden; visibility: hidden; contain: strict; }
.vbar { flex: none; width: 24px; position: relative; border-left: 3px double var(--ink); cursor: pointer; touch-action: none; user-select: none; -webkit-user-select: none;
  background: repeating-linear-gradient(0deg, transparent 0 9px, color-mix(in srgb, var(--rule) 55%, transparent) 9px 10px), var(--paper); }
.vbar[hidden] { display: none; }
.vbar .thumb { position: absolute; left: 4px; right: 4px; top: 0; min-height: 40px; border-radius: 9px; cursor: grab;
  background-color: var(--accent); background-image: repeating-linear-gradient(0deg, transparent 0 4px, color-mix(in srgb, var(--panel) 38%, transparent) 4px 5px);
  box-shadow: 0 0 0 1px color-mix(in srgb, var(--ink) 35%, transparent); }
/* The grab area: the whole width of the channel, past the rounded corners and the outline. */
.vbar .thumb::before { content: ""; position: absolute; inset: -3px -4px -3px -7px; }
.vbar:hover .thumb { background-color: color-mix(in srgb, var(--accent) 80%, var(--ink)); }
.vbar.drag .thumb { background-color: var(--lead); cursor: grabbing; }
th button { font: inherit; letter-spacing: inherit; color: inherit; background: none; border: 0; border-bottom: 1px solid transparent; padding: 1px 0; cursor: pointer; display: inline-flex; align-items: center; gap: 5px; white-space: nowrap; }
th button::after { content: "\2195"; font-family: var(--body); font-size: 12px; color: var(--rule); }
th[aria-sort="ascending"] button::after { content: "\25B2"; font-size: 9px; color: var(--rubric); }
th[aria-sort="descending"] button::after { content: "\25BC"; font-size: 9px; color: var(--rubric); }
th[aria-sort="ascending"] button, th[aria-sort="descending"] button { color: var(--rubric); }
th button:hover { border-bottom-color: var(--rule); }
th button:focus-visible { outline: 2px solid var(--accent); outline-offset: 3px; }
th:nth-child(2) { padding-left: 0; padding-right: 0; font-size: 12px; }
table { border-collapse: collapse; width: 100%; font-size: 16px; }
th, td { text-align: left; padding: 7px 14px; border-bottom: 1px dotted var(--rule); vertical-align: top; }
th { position: sticky; top: 0; background: var(--panel); z-index: 1; font-family: var(--caps); font-size: 14px; letter-spacing: .08em; color: var(--ink); font-weight: 400; border-bottom: 3px double var(--ink); padding-top: 10px; }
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
#detail .src .page, td .page { color: var(--muted); white-space: nowrap; }
#detail .src a, td a { color: inherit; text-decoration: underline; text-decoration-color: var(--rule); text-underline-offset: 2px; }
#detail .src a:hover, td a:hover { color: var(--rubric); text-decoration-color: currentColor; }
.note { color: var(--muted); font-size: 15px; font-style: italic; }
.requests { display: flex; flex-direction: column; gap: 10px; }
.requests a { color: inherit; text-decoration: underline; text-decoration-color: var(--rule); text-underline-offset: 2px; }
.requests a:hover { text-decoration-color: currentColor; }
.requests ul { list-style: none; margin: 8px 0 0; padding: 0; columns: 2 340px; column-gap: 36px; font-size: 15px; line-height: 1.4; }
.requests li { break-inside: avoid; padding: 0 0 8px; overflow-wrap: anywhere; }
.requests li span { color: var(--muted); }
.requests summary { cursor: pointer; }
@media (max-width: 620px) { h1 { font-size: 38px; } h2 { font-size: 24px; } #detail { flex-direction: column; gap: 10px; padding: 16px; } #detail h3 { font-size: 24px; } body { font-size: 16px; } }
/* The light curve of a supernova. Its points share the highlight of the excerpts and the map. */
.lcurve { position: relative; }
.lcurve svg { display: block; width: 100%; height: auto; border: 1px solid var(--rule); background: var(--paper); cursor: crosshair; touch-action: pan-y; }
.lcurve svg:focus-visible { outline: 2px solid var(--rubric); outline-offset: 2px; }
.lcurve .axis { font-size: 12px; }
.lcurve .ref { stroke: var(--rule); stroke-width: 1; stroke-dasharray: 1 4; stroke-linecap: round; }
.lcurve .refname, .lcurve .striphead { fill: var(--muted); font-family: var(--display); font-style: italic; font-size: 13.5px; paint-order: stroke; stroke: var(--paper); stroke-width: 3px; }
.lcurve .dim { fill: color-mix(in srgb, var(--muted) 11%, transparent); }
.lcurve .edge { stroke: var(--rule); }
.lcurve .guide { fill: none; stroke: var(--accent); stroke-linecap: round; stroke-linejoin: round; stroke-width: 2; opacity: .75; }
.lcurve .glow { fill: none; stroke: var(--accent); stroke-linecap: round; stroke-linejoin: round; stroke-width: 11; opacity: .14; }
.lcurve .pt { color: var(--c); }
.lcurve .pt .shape { fill: currentColor; stroke: var(--paper); stroke-width: .8; }
.lcurve .pt .err, .lcurve .pt .span { stroke: currentColor; fill: none; }
.lcurve .pt .err { opacity: .45; }
.lcurve .pt .span { stroke-width: 5; stroke-linecap: round; opacity: .55; }
.lcurve .pt .span.loose { stroke-width: 1.6; stroke-dasharray: 2 4; opacity: .9; }
.lcurve .pt.limit .shape { fill: var(--paper); stroke: currentColor; stroke-width: 1.5; }
.lcurve .pt .halo { fill: none; stroke: none; }
.lcurve .pt.on .shape { stroke: var(--link); stroke-width: 1.6; }
.lcurve .pt.hot .halo { stroke: var(--link); stroke-width: 2; }
.lcurve .pt.hot .span { opacity: 1; }
.lcurve .pt.cur .halo { stroke: var(--link); stroke-width: 3.5; }
.lcurve .tip { position: absolute; z-index: 3; pointer-events: none; width: max-content; max-width: 250px; padding: 7px 11px 8px; border: 1px solid var(--ink); background: var(--panel); font-size: 14px; line-height: 1.35; box-shadow: 0 6px 18px rgb(0 0 0 / .2); }
.lcurve .tip b { display: block; font-weight: 400; font-family: var(--caps); font-size: 15px; letter-spacing: .04em; }
.lcurve .tip i { color: var(--muted); }
.lcurve details { margin-top: 6px; font-size: 14px; }
.lcurve summary { cursor: pointer; color: var(--muted); }
.lcurve .values { max-height: 260px; overflow: auto; border-top: 1px solid var(--rule); margin-top: 4px; }
.lcurve table { width: 100%; border-collapse: collapse; font-size: 14px; }
.lcurve th, .lcurve td { padding: 3px 10px 3px 0; text-align: left; vertical-align: top; border-bottom: 1px dotted var(--rule); font-size: 14px; }
#detail .lcurve td, #detail .lcurve th { font: 400 14px/1.35 var(--body); letter-spacing: 0; text-transform: none; white-space: normal; position: static; }
#detail .lcurve td:first-child { min-width: 6.2em; }
#detail .lcurve th { color: var(--muted); }
.recs { border-top: 1px solid var(--rule); padding-top: 12px; }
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
@media (max-width: 480px) { .recs .open.tall { gap: 12px; } .recs .tall .shot img { height: 400px; } .recs .others { grid-template-columns: 1fr 1fr; } }
</style>
</head>
<body>
<svg width="0" height="0" style="position:absolute" aria-hidden="true">
  <defs>
    <symbol id="i-comet" viewBox="0 0 24 24"><path d="M3 4l9.5 9.5M6.5 3l7.6 9M3 7.5l8.6 7.4" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round"/><circle cx="16" cy="16" r="4.2" fill="currentColor"/></symbol>
    <symbol id="i-nova" viewBox="0 0 24 24"><path d="M12 2l2.4 7.6L22 12l-7.6 2.4L12 22l-2.4-7.6L2 12l7.6-2.4z" fill="currentColor"/></symbol>
    <symbol id="i-variable" viewBox="0 0 24 24"><path d="M12 4.5l1.7 5.8 5.8 1.7-5.8 1.7L12 19.5l-1.7-5.8L4.5 12l5.8-1.7z" fill="currentColor"/><path d="M5 5.6a9.5 9.5 0 0 1 14 0M19 18.4a9.5 9.5 0 0 1-14 0" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round"/></symbol>
    <symbol id="i-supernova" viewBox="0 0 24 24"><circle cx="12" cy="12" r="10" fill="none" stroke="currentColor" stroke-width="1.4"/><path d="M12 3l1.7 5 4.7-2.4-2.4 4.7 5 1.7-5 1.7 2.4 4.7-4.7-2.4L12 21l-1.7-5-4.7 2.4 2.4-4.7-5-1.7 5-1.7-2.4-4.7 4.7 2.4z" fill="currentColor"/></symbol>
    <symbol id="i-meteor" viewBox="0 0 24 24"><path d="M21 3L8 16" stroke="currentColor" stroke-width="2.4" stroke-linecap="round"/><path d="M17 3l-7 7M21 8l-6 6" stroke="currentColor" stroke-width="1.2" stroke-linecap="round"/><path d="M6.5 14.5l1.2 2.3 2.3 1.2-2.3 1.2-1.2 2.3-1.2-2.3L3 18l2.3-1.2z" fill="currentColor"/></symbol>
    <symbol id="i-sky" viewBox="0 0 24 24"><path d="M2 9c3-4 5 4 8 0s5 4 8 0 3 1 4 0M2 14c3-4 5 4 8 0s5 4 8 0 3 1 4 0M2 19c3-4 5 4 8 0s5 4 8 0 3 1 4 0" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round"/></symbol>
    <symbol id="i-planet" viewBox="0 0 24 24"><circle cx="12" cy="12" r="5" fill="currentColor"/><ellipse cx="12" cy="12" rx="10.5" ry="3.6" fill="none" stroke="currentColor" stroke-width="1.5" transform="rotate(-22 12 12)"/></symbol>
    <symbol id="i-sunspot" viewBox="0 0 24 24"><path d="M12 2.5a9.5 9.5 0 1 0 0 19a9.5 9.5 0 1 0 0-19zM14.6 7a2.9 2.9 0 1 1 0 5.8a2.9 2.9 0 1 1 0-5.8zM8.7 13.2a1.9 1.9 0 1 1 0 3.8a1.9 1.9 0 1 1 0-3.8z" fill="currentColor" fill-rule="evenodd"/></symbol>
    <symbol id="i-uncertain" viewBox="0 0 24 24"><circle cx="12" cy="12" r="9.5" fill="none" stroke="currentColor" stroke-width="1.6" stroke-dasharray="3.2 2.6"/><path d="M9.2 9.6a2.9 2.9 0 1 1 4.3 2.5c-.9.5-1.5 1.1-1.5 2.2" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"/><circle cx="12" cy="17.2" r="1.1" fill="currentColor"/></symbol>
    <symbol id="r-china" viewBox="0 0 24 24"><path d="M7.5 7.5V3.5h2.6v4M13.9 7.5v-4h2.6v4" fill="none" stroke="currentColor" stroke-width="1.5"/><path d="M3.5 7.5h17v1.3h-1C19 13 16 16 12 16s-7-3-7.5-7.2h-1z" fill="currentColor"/><path d="M8 14.6l-1.6 6.4M16 14.6l1.6 6.4M12 16v5" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"/></symbol>
    <symbol id="r-meso" viewBox="0 0 24 24"><path d="M2.5 21h19v-3.6h-2.2v-3.6h-2.6v-3.6H14V6.6h-4v3.6H7.3v3.6H4.7v3.6H2.5zM11.2 21v-10h1.6v10z" fill="currentColor" fill-rule="evenodd"/><path d="M10.6 6.6V4h2.8v2.6" fill="none" stroke="currentColor" stroke-width="1.3"/></symbol>
    <symbol id="r-korea" viewBox="0 0 24 24"><path d="M4.5 21h15v-1.8h-15z" fill="currentColor"/><path d="M6.6 19.2C7.2 14.2 8.8 10.2 9.5 7h5c.7 3.2 2.3 7.2 2.9 12.2zM11 11.6h2v2.2h-2z" fill="currentColor" fill-rule="evenodd"/><path d="M8.8 3.2h6.4V7H8.8z" fill="none" stroke="currentColor" stroke-width="1.4"/></symbol>
    <symbol id="r-rome" viewBox="0 0 24 24"><g id="r-rome-branch" fill="currentColor"><path d="M11 20.5C5 19 3.5 12 6.5 4.5" fill="none" stroke="currentColor" stroke-width="1.3" stroke-linecap="round"/><ellipse cx="6.4" cy="19.8" rx="2.1" ry=".95" transform="rotate(25 6.4 19.8)"/><ellipse cx="3.9" cy="15.4" rx="2.1" ry=".95" transform="rotate(-40 3.9 15.4)"/><ellipse cx="3.4" cy="10.6" rx="2.1" ry=".95" transform="rotate(-75 3.4 10.6)"/><ellipse cx="4.6" cy="6.4" rx="1.9" ry=".9" transform="rotate(-105 4.6 6.4)"/><ellipse cx="8" cy="16.2" rx="1.9" ry=".9" transform="rotate(-55 8 16.2)"/><ellipse cx="6.9" cy="11.7" rx="1.9" ry=".9" transform="rotate(-85 6.9 11.7)"/><ellipse cx="7.6" cy="7.4" rx="1.7" ry=".85" transform="rotate(-110 7.6 7.4)"/></g><use href="#r-rome-branch" transform="matrix(-1 0 0 1 24 0)"/></symbol>
    <symbol id="r-japan" viewBox="0 0 24 24"><path d="M2.3 4.2c3.1 1 6.2 1.4 9.7 1.4s6.6-.4 9.7-1.4v2.3c-3.1.9-6.2 1.2-9.7 1.2s-6.6-.3-9.7-1.2z" fill="currentColor"/><path d="M4 10h16v1.7H4zM11.2 7.6h1.6v2.4h-1.6z" fill="currentColor"/><path d="M6.6 7.4V21M17.4 7.4V21" fill="none" stroke="currentColor" stroke-width="1.9"/></symbol>
    <symbol id="r-oceania" viewBox="0 0 24 24"><path d="M12 1.0l0.93 2.27 2.27 0.93-2.27 0.93L12 7.4l-0.93-2.27-2.27-0.93 2.27-0.93z" fill="currentColor"/><path d="M13 16.6l0.99 2.41 2.41 0.99-2.41 0.99L13 23.4l-0.99-2.41-2.41-0.99 2.41-0.99z" fill="currentColor"/><path d="M5 8.3l0.78 1.92 1.92 0.78-1.92 0.78L5 13.7l-0.78-1.92-1.92-0.78 1.92-0.78z" fill="currentColor"/><path d="M19.2 9.9l0.72 1.77 1.77 0.72-1.77 0.72L19.2 14.9l-0.72-1.77-1.77-0.72 1.77-0.72z" fill="currentColor"/><path d="M15.6 13.9l0.43 1.06 1.06 0.43-1.06 0.43L15.6 16.9l-0.43-1.06-1.06-0.43 1.06-0.43z" fill="currentColor"/></symbol>
    <symbol id="r-americas" viewBox="0 0 24 24"><path d="M12 12.2c.9 0 1.3-.8.9-1.5-.6-.9-2.1-.8-2.7.2-.8 1.4.2 3.1 1.8 3.3 2.2.3 3.8-1.7 3.4-3.8-.5-2.6-3.4-3.9-5.8-3-3 1.2-4 4.8-2.4 7.5 1.9 3.2 6.2 4 9.2 1.9 3.4-2.4 3.8-7.3 1.3-10.4" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round"/><path d="M3.5 21h17" stroke="currentColor" stroke-width="1.5"/></symbol>
  </defs>
</svg>
<main>
  <header>
    <div class="topbar">
    <div class="kicker">Annals of the sky from antiquity to 1900</div>
    <nav class="toplinks" aria-label="About this site">
      <span class="byline">by James at <a href="https://astrocrash.net/">astrocrash.net</a></span>
      <a href="https://github.com/guillochon/guest-stars">GitHub</a>
      <a href="#requests">Contribute</a>
    </nav>
    </div>
    <div class="headgrid">
    <div class="headtext">
    <h1><em>Guest</em> stars</h1>
    <p class="lede">Comets, guest stars, fireballs and other sky events recorded up to 1900 in the texts and catalogs that we searched. The first with a firm date is a meteor shower of 687 BCE; the few entries before it are legends, omens told long afterwards, and finds with no year of their own, such as two oracle bones. Each icon marks the most likely type of the event, and its color marks the region that recorded it. Select a type in the list below to pick out its events on the timeline; hold Shift to select more than one. A line joins records of the same year in different cultures, and dashed arcs join the returns of six periodic comets (Halley, Swift–Tuttle, Tempel–Tuttle, Pons–Brooks, Ikeya–Zhang and C/1743 X1) and the eruptions of the recurrent nova T Coronae Borealis, about every 80 years. The band of unrecorded events at the top holds the returns that no record matches, computed from each comet's orbit, the eruptions of T CrB projected from its known ones, with bars for their uncertainty, supernovae dated from their remnants, the last visits of eleven great comets before the modern one, and three solar storms dated from tree rings; a dotted line ties each to any record close to its date. Select an event to read its record and to see the part of the sky that the record names.</p>
    </div>
    <figure class="plate">
      <button type="button" class="platebtn" id="plate" aria-label="Kepler's chart of the new star of 1604; select to read the record of the supernova of 1604">
        <img src="kepler-1606-de-stella-nova.jpg" width="1100" height="802" alt="An engraved star chart of Ophiuchus, the serpent-bearer, standing on the Scorpion, with Sagittarius below left and Aquila above; a letter N marks a new star at the serpent-bearer's right foot.">
        <span class="ring" aria-hidden="true"></span><span class="ringlabel" aria-hidden="true">the guest star of 1604</span>
      </button>
      <figcaption>Kepler, <i>De stella nova in pede Serpentarii</i> (Prague, 1606): the new star of October 1604, marked N at the foot of Ophiuchus. Observers in China and Korea recorded the same object as a guest star. Public domain; scan from Wikimedia Commons.</figcaption>
    </figure>
    </div>
  </header>
  <h2 class="filterhead" id="filterhead">Filter by</h2>
  <div class="filterbar" id="filterbar" role="group" aria-labelledby="filterhead">
    <div class="types" role="group" aria-label="Type"><div class="legendlabel">Type</div><div class="strip" id="types"></div></div>
    <div class="types" id="culturerow" role="group" aria-label="Culture" hidden><div class="legendlabel">Culture</div><div class="strip"></div></div>
    <div class="trust" id="trust" role="group" aria-label="How far to trust a record"><div class="legendlabel">Trust</div><div class="strip">
      <button type="button" data-g="3" aria-pressed="true" aria-describedby="trust3"><i class="sw g-story"></i>Everything, stories too</button>
      <button type="button" data-g="2" aria-pressed="false" aria-describedby="trust2"><i class="sw g-uncertain"></i>Uncertain and better</button>
      <button type="button" data-g="1" aria-pressed="false" aria-describedby="trust1"><i class="sw g-record"></i>Records and better</button>
      <button type="button" data-g="0" aria-pressed="false" aria-describedby="trust0"><i class="sw g-confirmed"></i>Confirmed only</button>
    </div></div>
  </div>
  <div class="trustnotes">
    <p>Choose a level of trust to hide everything below it.</p>
    <button type="button" class="fold" aria-expanded="false" aria-controls="trust3 trust2 trust1 trust0">What the levels mean</button>
    <p class="folded" id="trust3"><b>Everything, stories too.</b> Adds the faintest icons, the stories: legends, portents told after the fact, and modern proposals that an image shows the event.</p>
    <p class="folded" id="trust2"><b>Uncertain and better.</b> Adds the faded icons: records that are vague, second-hand or disputed.</p>
    <p class="folded" id="trust1"><b>Records and better.</b> Adds the dated sightings in a contemporary text, as solid icons.</p>
    <p class="folded" id="trust0"><b>Confirmed only.</b> Seen by observers in more than one region or tied to physical evidence, such as a remnant, a comet's orbit, a meteor stream or a meteorite. A ring marks these, and any record identified as a return of a known comet or an eruption of a recurrent nova.</p>
  </div>
  <section class="frame"><div class="chartrow"><div class="lanes" id="lanes" aria-hidden="true"></div><div class="scroll" id="scroll"><svg id="chart" role="group" aria-label="Timeline of events by culture"></svg></div><label class="compact" title="Close up the timeline around the events that the filters leave"><input type="checkbox" id="compact" checked autocomplete="off"><span>Compact<i> hidden</i></span></label></div><div class="scrubrow"><div class="scrublabel" aria-hidden="true">All years</div><div id="scrub" role="scrollbar" tabindex="0" aria-controls="scroll" aria-orientation="horizontal" aria-label="Years shown on the timeline"></div></div></section>
  <section class="frame" id="detail" aria-live="polite"></section>
  <section style="display:flex;flex-direction:column;gap:14px">
    <h2>Symbology</h2>
    <div class="legend" id="legend"></div>
  </section>
  <section style="display:flex;flex-direction:column;gap:16px">
    <h2>Register of records</h2>
    <div class="findrow"><label class="find"><svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="10.5" cy="10.5" r="6.5" fill="none" stroke="currentColor" stroke-width="1.8"/><path d="M15.5 15.5L21 21" stroke="currentColor" stroke-width="2" stroke-linecap="round"/></svg><input type="search" id="search" placeholder="Search the register: a year, name, culture or source" aria-label="Search the register" autocomplete="off" spellcheck="false"></label><span id="found" class="found" aria-live="polite"></span><a class="dl" href="guest-stars.csv" download type="text/csv"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 3v12M7 10.5l5 5 5-5M4 20h16" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round"/></svg>Download CSV</a></div>
    <div class="frame regframe"><div class="tablewrap" id="tablewrap"><table><thead><tr><th data-k="year" aria-sort="ascending"><button type="button">Year</button></th><th data-k="type" aria-sort="none"><button type="button" aria-label="Type">Type</button></th><th data-k="title" aria-sort="none"><button type="button">Event</button></th><th data-k="cultures" aria-sort="none"><button type="button">Recorded in</button></th><th data-k="source" aria-sort="none"><button type="button">Source</button></th></tr></thead><tbody class="pad" hidden><tr><td colspan="5"></td></tr></tbody><tbody id="rows"></tbody><tbody class="pad" hidden><tr><td colspan="5"></td></tr></tbody></table></div><div class="vbar" id="vbar" aria-hidden="true"><div class="thumb"></div></div></div>
    <p class="note">We assigned each type from the wording of the record: we class an object with a tail or motion as a comet, a guest star that stayed in one place as a nova candidate, and a bare “guest star” without more detail as uncertain. The variable stars are those that the naked eye can see at their brightest, each at its discovery or an early sighting; we do not mark their later maxima. Korean dates follow the traditional reign years of the Samguk sagi, and many of its early entries are copied from Chinese histories. The time axis stretches where records crowd together, so a span of fifty years takes more room in a busy century than in a quiet one. While “Compact hidden” is checked, the years that a filter leaves empty are drawn closer together. After 1700 the comets are those that Hasegawa lists as seen by eye, most of them found with telescopes.</p>
    <p class="note">A page number after the link of a citation, which is not part of the link, is the page of the source that was read for the entry. An AI model did this reading, not a specialist. The CSV file says of each citation how it was checked: the finished entry was read against the source (“checked”), the source was read for the entry (“used”), or a script matched the date (“matched”). It is empty where we have kept no record.</p>
  </section>
  <section style="display:flex;flex-direction:column;gap:12px">
    <h2>Records by century</h2>
    <div class="frame centframe"><ul class="centkey" id="centkey"></ul><svg id="cent" role="img" aria-label="Stacked columns of records per century, by region"></svg>
    <details class="centtable"><summary>The counts as a table</summary><div id="centtable"></div></details></div>
    <p class="note">Each column counts the records of one century, split by the region that made them; a record seen in two regions counts in both, so a column can stand taller than its number of events. The chart follows the filters for type and trust at the top of the page. Centuries without a record are left out, and a pair of slashes on the axis marks each place where some are missing. Few entries before 700 BCE have a firm date, and most of them stand in the century of a traditional or estimated date. A column of very few records is drawn a little taller than its count, so that it can be seen. Computed events are not counted. The counts follow what survives and what we have read, not how often the sky changed: when every record is shown, the peak in the 1500s comes chiefly from the annals of the Joseon court in Korea, and the drop after 1700 from our use of naked-eye comets only.</p>
  </section>
  <dialog id="bigmap" aria-labelledby="bigmaptitle"><div class="bar"><h2 id="bigmaptitle"></h2><button class="close" type="button">Close</button></div><div id="bigmapbody"></div></dialog>
  <section class="requests" id="requests">
    <h2>Literature requests</h2>
    <p class="note">These works would fill gaps in the record, but we have not been able to get them. If you have access to any of them, please send a direct message on X to <a href="https://x.com/spallingerrer">@spallingerrer</a>. A scan of the part named is enough. The same address takes free pictures of a record where the page of an event says that we cannot show one.</p>
__REQUESTS__
  </section>
  <section class="requests" id="acknowledgements">
    <h2>Acknowledgements</h2>
    <p>Thank you to <a href="https://x.com/andyglover">@andyglover</a> and <a href="https://x.com/scheme__theory">@scheme__theory</a> for their contributions.</p>
  </section>
</main>
<script type="application/json" id="data">__DATA__</script>
<script>
// The events, with the citations, trust notes and places in the sky that they share stored once; pack() in timeline.py writes this.
const EVENTS = (() => {
  const node = document.getElementById("data"), {events, cites, whys, skies} = JSON.parse(node.textContent);
  node.remove();
  const types = __TYPES__, own = cites.map(([text, url, where, level]) => ({text, url, where, level}));
  events.forEach(e => {
    e.cites = e.cites.map(k => own[k]); e.sky = (e.sky || []).map(k => skies[k]);
    if (e.why != null) e.why = whys[e.why];
    e.when = e.when || ""; e.name = e.name || ""; e.detail = e.detail || ""; e.status = e.status || "";
    e.source = e.cites.map(c => c.text).join("; ");
    e.year_label = e.year < 0 ? -e.year + " BCE" : e.year + " CE"; e.type_label = types[e.type];
  });
  return events;
})();
const SKY = __SKY__;
const ARCS = __ARCS__;
// A record that arcs join to other returns of a comet or eruptions of a nova shows under that type too, whatever its
// own type, so that the type filter does not break the chain.
ARCS.forEach(a => a.pts.length > 1 && a.pts.forEach(p => { const e = EVENTS[p.i], t = a.kind === "nova" ? "nova" : "comet"; if (e.type !== t) e.series = t; }));
const TYPES = __TYPES__;
const LANES = __LANES__;
// Any culture not listed (the peoples of the Americas, and of Australia and New Zealand)
// goes to the last lane, where its icons keep a color and symbol of their own.
const OCEANIA = __OCEANIA__;
const REGIONS = __REGIONS__;
// For the world map: each culture's usual places, [from year, place, latitude, longitude], and the coastlines.
const PLACES = __PLACES__;
const LAND = "__LAND__";
// The headings of the paragraphs of a long description; see paragraphs.py.
const GROUPS = __GROUPS__;
const isOceania = c => OCEANIA.includes(c);
const isAmericas = c => !LANE_OF.has(c) && !isOceania(c);
const kindOf = c => isAmericas(c) ? "americas" : isOceania(c) ? "oceania" : LANES[laneOf(c)][0];
const tint = (li, e) => li !== LANES.length - 1 || e.cultures.some(c => LANES[li][2].includes(c)) ? LANES[li][0] : e.cultures.some(isAmericas) ? "americas" : e.cultures.some(isOceania) ? "oceania" : LANES[li][0];
const LANE_OF = new Map(LANES.flatMap((l, i) => l[2].map(c => [c, i])));
const laneOf = c => LANE_OF.get(c) ?? LANES.length - 1;
const full = e => e.name ? `${e.title} (${e.name})` : e.title;
// The title, then the common name in parentheses, set in its own span.
const named = (node, e) => { node.textContent = e.title; if (e.name) { const s = document.createElement("span"); s.className = "aka"; s.textContent = ` (${e.name})`; node.append(s); } };
const yr = y => y < 0 ? (-y) + " BCE" : y + " CE";
const NS = "http://www.w3.org/2000/svg";
const el = (n, a = {}, t) => { const e = document.createElementNS(NS, n); for (const k in a) e.setAttribute(k, a[k]); if (t != null) e.textContent = t; return e; };
const region = k => `<svg class="region" viewBox="0 0 24 24" aria-hidden="true" style="color:var(--c-${k})"><use href="#r-${k}"/></svg>`;
// A citation whose source was read for the entry ends in its page. data/citations.csv holds the checks.
const cites = e => { const f = document.createDocumentFragment(); e.cites.forEach((c, i) => {
  if (i) f.append("; ");
  if (!c.url) { f.append(c.text); return; }
  const page = () => { if (!["used", "checked"].includes(c.level) || !/^pp?\. /.test(c.where) || /\bpp?\. ?\d/.test(c.text)) return; const s = document.createElement("span"); s.className = "page"; s.textContent = ", " + c.where; s.title = c.level === "checked" ? "This entry was checked against this page" : "This page was read for this entry"; f.append(s); };
  const a = document.createElement("a"); a.href = c.url; a.textContent = c.text; a.target = "_blank"; a.rel = "noopener";
  a.addEventListener("click", ev => ev.stopPropagation()); f.append(a); page();
}); return f; };
const icon = (type, cls) => `<svg class="${cls || ""}" viewBox="0 0 24 24" aria-hidden="true"><use href="#i-${type}"/></svg>`;

// The time axis. A year is at least 0.75 pixels wide before 1100 BCE, 1 from there to 250 BCE and 5.4 after.
// A year with more records than the three rows of a lane can hold is made wide enough to set them side by side,
// so no icon covers another. AT[k] is where the year Y0 + k begins.
// While "Compact hidden" is checked, the events that a filter hides take no room, and a stretch of years that they
// leave empty shrinks to GAP pixels. A stretch that was empty anyway keeps its width.
const Y0 = -2500, Y1 = 1900, X0 = 30, STEP = 26, GAP = 44, SPOT = new Map();
const compactBox = document.getElementById("compact");
let AT = [X0], W = 0, picked = -1, filter = null, trust = 3;  // filter: the set of types to show, or null for all
const RANK = {confirmed: 0, record: 1, uncertain: 2, story: 3};
const isBelow = e => !e.computed && RANK[e.grade] > trust;
const ofType = (e, types = filter) => !types || types.has(e.type) || types.has(e.series);
let cultures = null;  // the set of cultures to show, or null for all
// An unrecorded event belongs to the chosen cultures if its arcs or dotted ties reach one of their records.
let reached = new Set();
const ofCulture = e => !cultures || (e.computed ? reached.has(e) : e.cultures.some(c => cultures.has(c)));
function reach() {
  reached = new Set();
  if (cultures) ARCS.forEach(a => {
    const tied = a.pts.flatMap(p => [p.i, ...p.loose]).map(i => EVENTS[i]);
    if (tied.some(e => !e.computed && !isBelow(e) && ofCulture(e))) a.pts.forEach(p => EVENTS[p.i].computed && reached.add(EVENTS[p.i]));
  });
}
const shows = e => ofType(e) && ofCulture(e);
const isHidden = e => compactBox.checked && (isBelow(e) || !shows(e));
function setAxis() {
  const byYear = new Map(), wide = [], shown = new Set(), emptied = new Set();
  EVENTS.forEach((e, i) => {
    const hid = isHidden(e);
    (hid ? emptied : shown).add(Math.floor(e.year));
    if (!e.computed && !hid) byYear.has(e.year) ? byYear.get(e.year).push(i) : byYear.set(e.year, [i]);
  });
  for (let y = Y0; y <= Y1; y++) wide.push(y < -1100 ? .75 : y < -250 ? 1 : 5.4);
  if (emptied.size) for (let a = Y0; a <= Y1; a++) {
    if (shown.has(a)) continue;
    let b = a, sum = 0, hides = false;
    for (; b <= Y1 && !shown.has(b); b++) { sum += wide[b - Y0]; hides ||= emptied.has(b); }
    if (hides && sum > GAP) for (let y = a; y < b; y++) wide[y - Y0] *= GAP / sum;
    a = b;
  }
  AT = [X0]; SPOT.clear();
  const last = LANES.map(() => [-99, -99, -99]);  // the last icon in each row of each lane
  for (let y = Y0; y <= Y1; y++) {
    const x0 = AT[y - Y0];
    let end = x0 + wide[y - Y0];
    (byYear.get(y) || []).forEach(i => {
      const lanes = [...new Set(EVENTS[i].cultures.map(laneOf))].sort();
      const x = Math.max(x0, ...lanes.map(li => Math.min(...last[li]) + STEP));
      SPOT.set(i, {x, rows: lanes.map(li => { const row = [1, 0, 2].find(r => x - last[li][r] > STEP - .01); last[li][row] = x; return [li, row]; })});
      end = Math.max(end, x + 5.4);
    });
    AT.push(end);
  }
  // A few events could leave part of the frame empty: spread them over its width.
  const room = document.getElementById("scroll").clientWidth, end = AT[AT.length - 1];
  if (end + 30 < room) {
    const k = (room - 30 - X0) / (end - X0), wider = x => X0 + (x - X0) * k;
    AT = AT.map(wider); SPOT.forEach(p => { p.x = wider(p.x); });
  }
  W = AT[AT.length - 1] + 30;
}
const xOf = y => { const t = Math.min(Math.max(y - Y0, 0), Y1 - Y0), k = Math.floor(t); return AT[k] + (t - k) * (AT[k + 1] - AT[k]); };
const yearAt = x => { let a = 0, b = Y1 - Y0; while (b - a > 1) { const m = (a + b) >> 1; AT[m] <= x ? a = m : b = m; } return Y0 + Math.min(Y1 - Y0, Math.max(0, a + (x - AT[a]) / (AT[a + 1] - AT[a]))); };
// Tracks above the lanes hold computed markers that no record matches: one per periodic comet,
// then T CrB, then the supernova remnants, long-period comets, solar storms and meteorite craters, packed so that no two
// ranges of dates overlap on a track. Only the markers on view take a track, so the section grows and shrinks
// with the filters; layTracks() sets TRACKS (the middle of each marker's track), TOP and H.
// The first tracks hold the periodic comets and T CrB (to_tracks leaves them be). Each stands far enough
// from the next for its arcs and their intervals; the tracks below hold single markers and lie closer.
const BOWED = 5, LH = 84, TRACKS = new Map();
let TOP = 0, H = 0;
// The years that a marker needs on its track; the same as room() in to_tracks.
const room = e => { const lo = e.lo == null ? e.year : e.lo, hi = e.lo == null ? e.year : e.hi == null ? lo + __OPEN__ : e.hi,
  icon = e.year < -1100 ? 20 : e.year < -250 ? 15 : 3; return [Math.min(lo, e.year - icon), Math.max(hi, e.year + icon)]; };
function layTracks() {
  const seen = EVENTS.filter(e => e.computed && !isHidden(e)), own = new Map(), ends = [];
  seen.filter(e => e.track >= BOWED).map(e => [e, ...room(e)]).sort((a, b) => a[1] - b[1] || a[2] - b[2]).forEach(([e, lo, hi]) => {
    let k = ends.findIndex(end => lo > end + 2); if (k < 0) k = ends.length;
    ends[k] = hi; own.set(e, BOWED + k);
  });
  const trackOf = e => own.get(e) ?? e.track, used = [...new Set(seen.map(trackOf))].sort((a, b) => a - b);
  const at = new Map(); let y = 60;
  used.forEach((t, n) => { if (n) y += t < BOWED ? 32 : 17; at.set(t, y); });
  TRACKS.clear(); seen.forEach(e => TRACKS.set(e, at.get(trackOf(e))));
  TOP = used.length ? y + 15 : 38; H = TOP + LANES.length * LH + 34;
  chart.setAttribute("height", H);
  document.querySelectorAll(".lanes .lanelabel").forEach(d => d.style.top = (TOP + d.dataset.li * LH) + "px");
  const label = document.querySelector(".lanes .tracklabel"), tall = Math.max(30, y - 60 + 20);
  label.hidden = !used.length; label.style.top = (60 + (y - 60) / 2 - tall / 2) + "px"; label.style.height = tall + "px";
}

const chart = document.getElementById("chart");
const css = v => getComputedStyle(document.documentElement).getPropertyValue(v).trim();

LANES.forEach((l, i) => {
  const d = document.createElement("div");
  d.style.height = LH + "px";
  d.className = "lanelabel"; d.dataset.li = i;
  d.innerHTML = `${region(l[0])}<span>${l[1]}</span>`;
  document.getElementById("lanes").append(d);
});
// The records of each culture, and the regions with their cultures: one region to a lane, except that the last lane holds three.
const count = {}; EVENTS.forEach(e => { if (!e.computed) e.cultures.forEach(c => count[c] = (count[c] || 0) + 1); });
const byCount = (a, b) => (count[b] || 0) - (count[a] || 0) || a.localeCompare(b);
const GROUPED = LANES.flatMap((l, lane) => [
  {lane, key: l[0], name: lane === LANES.length - 1 ? "Europe" : l[1], cs: l[2].slice().sort(byCount)},
  ...lane === LANES.length - 1 ? [{lane, key: "americas", name: "The Americas", cs: Object.keys(count).filter(isAmericas).sort(byCount)},
    {lane, key: "oceania", name: "Oceania", cs: OCEANIA.filter(c => count[c])}] : []]);
const recorded = g => g.cs.filter(c => count[c]);
const allChosen = g => !!cultures && recorded(g).every(c => cultures.has(c));
// Hovering a lane's name lists the cultures it holds, with the number of records from each.
{
  const tip = document.createElement("div"); tip.className = "lanetip"; tip.hidden = true; document.body.append(tip);
  const list = (cs, k) => `<ul>${cs.map(c => `<li><button type="button" data-c="${c}" aria-pressed="${!!cultures?.has(c)}">${region(k)}<span>${c}</span><i>${(count[c] || 0).toLocaleString("en")}</i></button></li>`).join("")}</ul>`;
  const html = i => { const h = GROUPED.filter(g => g.lane === i).map(g => `<div class="tiphead">${g.name}</div>` + list(g.cs, g.key)
      + `<button type="button" class="regionall" data-g="${g.key}" aria-pressed="${allChosen(g)}">Select all of ${g.name.replace(/^The /, "the ")}</button>`).join("");
    return h + `<p>Records per culture; a record seen in two cultures counts in both. Select a culture to show only its records, or Shift+click to select more than one.</p><button type="button" class="showall"${cultures ? "" : " disabled"}>Show all cultures</button>`; };
  // The list stays for a moment after the pointer leaves the name, long enough to reach it.
  let on = null, leaving = 0, shownAt = 0;
  const stay = () => clearTimeout(leaving), leave = () => { stay(); leaving = setTimeout(() => hide(), 250); };
  const show = d => { stay(); on = d; tip.innerHTML = html(+d.dataset.li); tip.hidden = false;
    const r = d.getBoundingClientRect(), t = tip.getBoundingClientRect(); shownAt = r.top;
    const label = d.querySelector("span").getBoundingClientRect(), mid = r.top + r.height / 2;
    tip.style.left = Math.min(innerWidth - t.width - 8, (label.width ? label : r).right + 22) + "px";
    tip.style.top = Math.max(8, Math.min(innerHeight - t.height - 8, mid - 22)) + "px"; };
  const hide = () => { stay(); on = null; tip.hidden = true; };
  document.querySelectorAll(".lanes .lanelabel").forEach(d => {
    d.addEventListener("mouseenter", () => show(d));
    d.addEventListener("mouseleave", leave);
    d.addEventListener("click", ev => { ev.stopPropagation(); show(d); });
  });
  tip.addEventListener("mouseenter", stay);
  tip.addEventListener("mouseleave", leave);
  tip.addEventListener("mousedown", ev => { if (ev.shiftKey) ev.preventDefault(); });  // no text selection
  tip.addEventListener("click", ev => {
    ev.stopPropagation();
    const b = ev.target.closest("button");
    if (!b) return;
    // The filter bar may gain or lose a line: keep the name where it was, so that the list stays by it.
    const d = on, before = d.getBoundingClientRect().top, scrolled = tip.scrollTop;
    if (b.dataset.c) chooseCulture(b.dataset.c, ev.shiftKey);
    else if (b.dataset.g) chooseRegion(GROUPED.find(g => g.key === b.dataset.g), ev.shiftKey);
    else setCultures([]);
    scrollBy({top: d.getBoundingClientRect().top - before, behavior: "instant"});
    show(d); tip.scrollTop = scrolled;  // the list stays, for another choice
  });
  // Hidden when the page scrolls the name away from the list.
  addEventListener("scroll", () => { if (on && Math.abs(on.getBoundingClientRect().top - shownAt) > 2) hide(); }, {passive: true});
  document.addEventListener("click", hide);
}
{ const d = document.createElement("div"); d.className = "tracklabel";
  d.innerHTML = `<svg class="region ghosticon" viewBox="0 0 24 24" aria-hidden="true"><use href="#i-comet"/></svg><span>Unrecorded events</span>`;
  document.getElementById("lanes").append(d); }
// Parts of the chart, from back to front.
const layer = () => { const g = el("g"); chart.append(g); return g; };
const axisLayer = layer(), joinLayer = layer(), arcLayer = layer(), evLayer = layer();

// The place of each icon: in the rows and at the places worked out with the time axis.
const marks = EVENTS.map((e, idx) => ({e, idx, x: 0, pts: [], hid: false}));
const arcsOf = {}, looseOf = {};
function layOut() {
  setAxis();
  layTracks();
  chart.setAttribute("width", W); chart.setAttribute("viewBox", `0 0 ${W} ${H}`);
  axisLayer.replaceChildren(); arcLayer.replaceChildren();
  for (let i = 0; i <= LANES.length; i++) axisLayer.append(el("line", {x1: 0, x2: W, y1: TOP + i * LH, y2: TOP + i * LH, stroke: "var(--rule)"}));
  for (let y = Math.ceil(Y0 / 50) * 50, lastX = -99; y <= Y1; y += 50) {
    if (y === 0) continue;
    const x = xOf(y);
    if (x - lastX < 70 || (y % 100 && xOf(y + 50) - x < 70)) continue;
    lastX = x;
    axisLayer.append(el("line", {x1: x, x2: x, y1: TOP, y2: TOP + LANES.length * LH, stroke: "var(--rule)", "stroke-dasharray": "2 4"}));
    axisLayer.append(el("text", {x, y: 24, "text-anchor": "middle", class: "tick"}, yr(y)));
    axisLayer.append(el("text", {x, y: H - 10, "text-anchor": "middle", class: "tick"}, yr(y)));
  }
  marks.forEach(m => {
    const at = SPOT.get(m.idx);
    m.hid = isHidden(m.e);
    m.x = at ? at.x : xOf(m.e.year);
    m.pts = m.e.computed ? [{li: -1, y: TRACKS.get(m.e) ?? 0}] : at ? at.rows.map(([li, row]) => ({li, y: TOP + li * LH + 17 + row * 25})) : [];
  });
  // arcs between returns of one object, bowed upward; the label gives the interval in years
  ARCS.forEach((a, ai) => a.pts.length > 1 && a.pts.forEach(p => (arcsOf[p.i] = arcsOf[p.i] || new Set()).add(ai)));
  ARCS.forEach((a, ai) => a.pts.filter(p => ofCulture(EVENTS[p.i])).forEach((q, k, chain) => {
    if (!k) return;
    const p = chain[k - 1], m1 = marks[p.i], m2 = marks[q.i];
    if (m1.hid || m2.hid) return;
    const yOf = (m, c) => { const own = cultures && m.e.cultures.find(x => cultures.has(x)) || c; return own ? (m.pts.find(t => t.li === laneOf(own)) || m.pts[0]).y : m.pts[0].y; };
    const y1 = yOf(m1, p.culture), y2 = yOf(m2, q.culture);
    // a cubic whose two control points sit at the same height, so the arc rises from both ends
    // without overshooting; it stays below the year labels at the top
    const x1 = m1.x, x2 = m2.x, top = Math.min(y1, y2) - 11, dx = x2 - x1;
    // Among the unrecorded events the bow is low, to stay clear of the track above.
    const high = top < TOP, apex = Math.max(30, top - Math.min(high ? 18 : 60, dx * .22));
    const path = el("path", {"data-p": p.i, "data-q": q.i, class: "arc", "data-t": a.kind === "nova" ? "nova" : "comet", "data-a": ai, d: `M${x1},${y1 - 11} C${x1 + dx * .3},${apex} ${x2 - dx * .3},${apex} ${x2},${y2 - 11}`});
    const t = el("title"); t.textContent = `${a.label}: ${yr(m1.e.year)} to ${yr(m2.e.year)}`; 
    // a wide unseen copy of the arc, so that the pointer need not be on the thin line
    const ends = {"data-p": p.i, "data-q": q.i};
    const reach = el("path", {...ends, class: "archit", "data-a": ai, "data-t": a.kind === "nova" ? "nova" : "comet", d: path.getAttribute("d")}); reach.append(t);
    arcLayer.append(path, reach);
    // The interval sits under the middle of the bow. Where one end is far below, among the records, the middle
    // of the curve runs through other tracks, so the interval stays by the upper end.
    const labelAt = () => {
      if (!high || Math.abs(y2 - y1) < 20) return {x: (x1 + x2) / 2, y: .25 * (y1 + y2 - 22) / 2 + .75 * apex + 13};
      const [from, to] = y1 < y2 ? [x1, x2] : [x2, x1];
      return {x: from + .19 * (to - from), y: top - .5};
    };
    arcLayer.append(el("text", {...ends, class: "arclabel", "data-a": ai, "data-t": a.kind === "nova" ? "nova" : "comet", ...labelAt(), "text-anchor": "middle"}, `${m2.e.year - m1.e.year - (m1.e.year < 0 && m2.e.year > 0 ? 1 : 0)} yr`));
  }));
  // loose ties: a dotted line from a computed return to each record within a year of it
  ARCS.forEach((a, ai) => a.pts.forEach((p, n) => p.loose.forEach(li => {
    looseOf[li] = {ai, n};
    const g = marks[p.i], r = marks[li];
    if (g.hid || r.hid) return;
    const lanes = cultures && new Set(r.e.cultures.filter(c => cultures.has(c)).map(laneOf));
    r.pts.filter(t => !lanes?.size || lanes.has(t.li)).forEach(t => arcLayer.append(el("line", {class: "loose", "data-g": p.i, "data-r": li, "data-t": EVENTS[p.i].type, x1: g.x, y1: g.pts[0].y + 7, x2: r.x, y2: t.y - 11})));
  })));
  marks.forEach(m => { if (m.e.computed && m.e.lo != null && !m.hid) {
    const x1 = xOf(m.e.lo), x2 = m.e.hi == null ? xOf(Math.min(Y1, m.e.lo + __OPEN__)) : xOf(m.e.hi), y = m.pts[0].y;
    arcLayer.append(el("line", {class: "span" + (m.e.hi == null ? " open" : ""), x1, x2, y1: y, y2: y}));
  } });
}
layOut();
// Pointing at an arc or its interval lights all the arcs of that object, as selecting one of its events does.
const overArcs = ai => {
  const linked = new Set(ARCS[ai]?.pts.map(p => p.i));
  arcLayer.querySelectorAll(".arc, .arclabel").forEach(x => x.classList.toggle("over", x.dataset.a === ai));
  chart.querySelectorAll(".ev").forEach(g => g.classList.toggle("over", linked.has(+g.dataset.i)));
};
arcLayer.addEventListener("pointerover", ev => overArcs(ev.target.closest("[data-a]")?.dataset.a));
arcLayer.addEventListener("pointerout", () => overArcs());
// The icons and the lines that join them exist only near the span in view: the chart is cut into
// slices CW wide, which drawChart adds and removes as it scrolls. State that a click can change
// (the selection, the type filter, the trust level) is applied to a slice when it is made.
const CW = 400, live = new Map();
let slices = [];
function slice() {
  slices = Array.from({length: Math.ceil(W / CW)}, () => []);
  marks.forEach(m => { if (!m.hid) slices[Math.floor(m.x / CW)].push(m); });
  live.clear(); evLayer.replaceChildren(); joinLayer.replaceChildren();
}
slice();
const stateOf = m => ((filter || cultures) && shows(m.e) ? " match" : "") + (isBelow(m.e) ? " below" : "");
function iconOf(m, p) {
  const ghost = m.e.computed, name = `${yr(m.e.year)}: ${ghost ? m.e.title : full(m.e)}`;
  const g = el("g", {class: (ghost ? "ev ghost" : "ev g-" + m.e.grade) + stateOf(m) + (m.idx === picked ? " on" : ""), "data-t": m.e.type, "data-s": m.e.series || "", tabindex: 0, role: "button", "data-i": m.idx, "aria-label": name});
  if (ghost) {
    g.append(el("circle", {class: "hit", cx: m.x, cy: p.y, r: 10}));
    g.append(el("use", {href: `#i-${m.e.type}`, x: m.x - 7.5, y: p.y - 7.5, width: 15, height: 15}));
    g.append(el("title", {}, name)); return g;
  }
  g.append(el("circle", {class: "hit", cx: m.x, cy: p.y, r: 13}));
  if (m.e.status === "lead") {
    g.append(el("circle", {class: "leadring", cx: m.x, cy: p.y, r: 16}));
    if (p === m.pts[0]) g.append(el("text", {class: "leadlabel", x: m.x + 22, y: p.y - 12}, "possible match, 210 BCE"));
  }
  const color = `var(--c-${tint(p.li, m.e)})`;
  const u = el("use", {href: `#i-${m.e.type}`, x: m.x - 10, y: p.y - 10, width: 20, height: 20});
  u.style.color = color;
  g.append(u);
  // The ring: a confirmed record, or one joined by arcs to the other returns of a comet or eruptions of a nova.
  if (m.e.grade === "confirmed" || arcsOf[m.idx]) { const c = el("circle", {class: "conf", cx: m.x, cy: p.y, r: 12.5}); c.style.color = color; g.append(c); }
  if (m.e.sky.length) { g.append(el("circle", {class: "pos", cx: m.x + 9, cy: p.y - 9, r: 3.4})); g.append(el("circle", {class: "posdot", cx: m.x + 9, cy: p.y - 9, r: 1.1})); }
  g.append(el("title", {}, name));
  return g;
}
function drawChart(left, width) {
  const pad = Math.max(1200, width), a = Math.max(0, Math.floor((left - pad) / CW)), b = Math.min(slices.length - 1, Math.floor((left + width + pad) / CW));
  live.forEach((s, k) => { if ((k < a || k > b) && !s.ev.contains(document.activeElement)) { s.ev.remove(); s.join.remove(); live.delete(k); } });
  for (let k = a; k <= b; k++) {
    if (live.has(k)) continue;
    const s = {ev: el("g"), join: el("g")};
    slices[k].forEach(m => {
      if (m.pts.length > 1) s.join.append(el("line", {class: "join" + stateOf(m) + (m.idx === picked ? " hot" : ""), "data-i": m.idx, "data-t": m.e.type, "data-s": m.e.series || "", x1: m.x, x2: m.x, y1: m.pts[0].y, y2: m.pts[m.pts.length - 1].y, stroke: "var(--muted)", "stroke-width": 1}));
      m.pts.forEach(p => s.ev.append(iconOf(m, p)));
    });
    // Slices stay in order, so icons that overlap across an edge stack by year.
    let next = null, nk = Infinity;
    live.forEach((o, ok) => { if (ok > k && ok < nk) { nk = ok; next = o; } });
    evLayer.insertBefore(s.ev, next && next.ev); joinLayer.insertBefore(s.join, next && next.join);
    live.set(k, s);
  }
}
chart.addEventListener("keydown", ev => {
  const g = ev.target.closest(".ev");
  if (g && (ev.key === "Enter" || ev.key === " ")) { ev.preventDefault(); select(+g.dataset.i, true); }
});

function markMatches() {
  const on = !!(filter || cultures);
  chart.classList.toggle("focus", on);
  chart.querySelectorAll("[data-t]").forEach(n => {
    const d = n.dataset, ends = [d.i, d.r, d.p, d.q].filter(i => i !== undefined);
    n.classList.toggle("match", on && (!filter || filter.has(d.t) || filter.has(d.s)) && (!cultures || ends.some(i => ofCulture(EVENTS[+i]))));
  });
}
// Scrubber: the whole time axis in miniature, with every event as a dot in its lane and a
// window that shows, and moves, the span in view.
const scroller = document.getElementById("scroll"), scrub = document.getElementById("scrub");
let sk = 1, winEl = null, view = 0;  // view: the width of the chart in view
function drawScrub() {
  const SW = scrub.clientWidth, SH = 52; sk = SW / W; view = scroller.clientWidth;
  const s = el("svg", {viewBox: `0 0 ${SW} ${SH}`, "aria-hidden": "true"});
  const base = 30;
  s.append(el("line", {class: "base", x1: 0, x2: SW, y1: base, y2: base}));
  const x0 = xOf(0) * sk;
  for (let y = Math.ceil(Y0 / 50) * 50, lastX = -99; y <= Y1; y += 50) {
    if (y === 0) continue;
    const major = y % 100 === 0, x = xOf(y) * sk;
    s.append(el("line", {class: "tk" + (major ? "" : " minor"), x1: x, x2: x, y1: base, y2: base + (major ? 7 : 4)}));
    if (major && y < Y1 && x > 12 && x - lastX > 34 && Math.abs(x - x0) > 46) { s.append(el("text", {class: "tl", x, y: base + 19, "text-anchor": "middle"}, y < 0 ? -y : y)); lastX = x; }
  }
  s.append(el("line", {class: "tk", x1: x0, x2: x0, y1: base - 4, y2: base + 9}));
  s.append(el("text", {class: "tl", x: x0 - 5, y: base + 19, "text-anchor": "end"}, "BCE"));
  s.append(el("text", {class: "tl", x: x0 + 5, y: base + 19}, "CE"));
  marks.forEach(m => m.hid || m.pts.forEach(p => p.li >= 0 && s.append(el("rect", {class: "dot", x: m.x * sk - 1.2, y: 3 + p.li * 4.4, width: 2.4, height: 3.2, fill: `var(--c-${tint(p.li, m.e)})`}))));
  winEl = el("g");
  winEl.append(el("rect", {class: "win", y: 1.5, height: base - 1.5}));
  winEl.append(el("line", {class: "winedge", y1: 1, y2: base}), el("line", {class: "winedge", y1: 1, y2: base}));
  const over = el("svg", {class: "winlayer", viewBox: `0 0 ${SW} ${SH}`, "aria-hidden": "true"});
  over.append(winEl);
  const box = document.createElement("div"); box.className = "winbox"; box.append(over);
  scrub.replaceChildren(s, box);
  placeWin(); restWin();
}
function placeWin() {
  if (!winEl) return;
  const left = scroller.scrollLeft;
  drawChart(left, view);
  // While the chart scrolls, only the window's layer moves, which repaints nothing.
  winEl.parentNode.style.transform = `translateX(${left * sk - winX}px)`;
  clearTimeout(resting); resting = setTimeout(restWin, 200);
  const first = Math.round(yearAt(left)), lastY = Math.round(yearAt(left + view));
  scrub.setAttribute("aria-valuenow", Math.round(100 * left / Math.max(1, W - view)));
  scrub.setAttribute("aria-valuetext", `${yr(first || 1)} to ${yr(lastY || 1)}`);
}
scrub.setAttribute("aria-valuemin", 0); scrub.setAttribute("aria-valuemax", 100);
// At rest the window is drawn at its exact place, so its edges stay sharp.
let winX = 0, resting = 0;
function restWin() {
  clearTimeout(resting);
  const x = winX = scroller.scrollLeft * sk, w = Math.max(14, view * sk), [r, l1, l2] = winEl.children;
  r.setAttribute("x", x); r.setAttribute("width", w);
  l1.setAttribute("x1", x); l1.setAttribute("x2", x); l2.setAttribute("x1", x + w); l2.setAttribute("x2", x + w);
  winEl.parentNode.style.transform = "";
}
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
// Drag the timeline by its background with the mouse; touch screens already pan it natively.
// A drag of more than a few pixels swallows the click that ends it, so it does not deselect.
let pan = null, panned = false;
scroller.addEventListener("pointerdown", ev => {
  if (ev.pointerType !== "mouse" || ev.button !== 0 || ev.target.closest(".ev")) return;
  pan = {x: ev.clientX, left: scroller.scrollLeft, id: ev.pointerId}; panned = false;
});
scroller.addEventListener("pointermove", ev => {
  if (!pan) return;
  const dx = ev.clientX - pan.x;
  if (!panned && Math.abs(dx) > 4) { panned = true; scroller.classList.add("panning"); scroller.setPointerCapture(pan.id); }
  if (panned) { scroller.scrollLeft = pan.left - dx; ev.preventDefault(); }
});
const endPan = () => { pan = null; scroller.classList.remove("panning"); };
scroller.addEventListener("pointerup", endPan);
scroller.addEventListener("pointercancel", endPan);
scroller.addEventListener("click", ev => { if (panned) { ev.stopPropagation(); panned = false; } }, true);
scroller.addEventListener("scroll", placeWin, {passive: true});
drawScrub();
// Lay the chart out again after the events shown have changed. What the reader was looking at stays in place:
// the selected event if it is in view, or else the year in the middle.
let isCompact = false;
function relayOut() {
  const left = scroller.scrollLeft, m = marks[picked], keep = m && !m.hid && !isHidden(m.e) && m.x > left && m.x < left + view;
  const at = keep ? m.x - left : view / 2, year = yearAt(left + at);
  layOut(); slice(); drawScrub(); heat(picked);
  markMatches();
  scroller.scrollLeft = (keep ? m.x : xOf(year)) - at;
  isCompact = marks.some(m => m.hid);
}
// With nothing hidden before or after a change, the axis stays as it is.
const refresh = () => { if (isCompact || EVENTS.some(isHidden)) relayOut(); };
compactBox.addEventListener("change", refresh);
{
  let was = view;
  addEventListener("resize", () => { if (isCompact && scroller.clientWidth !== was) relayOut(); else drawScrub(); was = scroller.clientWidth; });
}

// Every mark that the chart can draw besides the types and regions, with a short label.
const glyph = (type, size, cls = "") => `<use class="${cls}" href="#i-${type}" x="${12 - size / 2}" y="${12 - size / 2}" width="${size}" height="${size}"/>`;
const MARKS = [
  [glyph("comet", 14) + '<circle class="conf" cx="12" cy="12" r="10.5"/>', "Confirmed or known return"],
  [glyph("comet", 18, "faded"), "Uncertain record"],
  [glyph("comet", 18, "faint"), "Story or legend"],
  ['<circle class="pos" cx="12" cy="12" r="5"/><circle class="posdot" cx="12" cy="12" r="1.7"/>', "Place in the sky named"],
  ['<line class="join" x1="12" x2="12" y1="5" y2="19"/><use href="#i-comet" x="7.5" y="0" width="9" height="9"/><use href="#i-comet" x="7.5" y="15" width="9" height="9"/>', "Same year, several regions"],
  ['<path class="arc" d="M2,18 C7,4 17,4 22,18"/>', "Returns of one object"],
  ['<line class="loose" x1="4" y1="20" x2="20" y2="4"/>', "Possible link to a record"],
  [glyph("comet", 14) + '<circle class="leadring" cx="12" cy="12" r="10.5"/>', "Possible match, unconfirmed"],
  ['<line class="span" x1="3" x2="21" y1="12" y2="12"/>', "Range of possible dates"],
  ['<line class="span open" x1="3" x2="21" y1="12" y2="12"/>', "Date range with no known end"],
  ...[["comet", "Comet visit, computed"], ["nova", "T CrB eruption, projected"], ["supernova", "Supernova, from its remnant"], ["sky", "Solar storm, from tree rings"], ["meteor", "Impact, from its crater"]]
    .map(([type, label]) => [glyph(type, 18, "faded"), label]),
];
document.getElementById("legend").innerHTML =
  [["Region", "regions", LANES.map(l => `<span>${region(l[0])}${l[0] === "rome" ? "Europe" : l[1]}</span>`).join("") + `<span>${region("americas")}The Americas</span><span>${region("oceania")}Oceania</span>`],
   ["Marks", "marks", MARKS.map(([draw, label]) => `<span><svg viewBox="0 0 24 24" aria-hidden="true">${draw}</svg>${label}</span>`).join("")]]
  .map(([label, cls, items]) => `<div class="legendlabel"><button type="button" class="fold" aria-expanded="false" aria-controls="legend-${cls}">${label}</button><span class="plain">${label}</span></div>` +
    `<div class="items ${cls} folded" id="legend-${cls}" role="group" aria-label="${label}">${items}</div>`).join("");
document.querySelectorAll(".fold").forEach(b => b.addEventListener("click", () => {
  const open = b.getAttribute("aria-expanded") !== "true";
  b.setAttribute("aria-expanded", open);
  b.getAttribute("aria-controls").split(" ").forEach(id => document.getElementById(id).classList.toggle("folded", !open));
}));
// The filter bar: a line below it while it is stuck, and its height, which scrolling to a part of the page allows for.
{
  const bar = document.getElementById("filterbar");
  const stick = () => bar.classList.toggle("stuck", bar.getBoundingClientRect().top < 1);
  stick(); addEventListener("scroll", stick, {passive: true}); addEventListener("resize", stick);
  new ResizeObserver(() => document.documentElement.style.setProperty("--bar", bar.offsetHeight + "px")).observe(bar);
}

// Excerpts: the lines of the record itself, best witness first. Words and images load when an event is opened.
const recFiles = {};
const recGet = n => fetch(`excerpts/${n}.json`).then(r => { if (!r.ok) throw r.status; return r.json(); });
const recLoad = n => recFiles[n] ||= recGet(n).catch(() => new Promise(r => setTimeout(r, 1200)).then(() => recGet(n))).catch(x => { delete recFiles[n]; throw x; });
function recShow(e, maps) {
  recLoad(e.x).then(d => { const list = d[[e.year, e.when, e.title].join("|")]; if (list && maps.isConnected) maps.append(recSection(e, list)); }, () => {
    if (!maps.isConnected) return;
    const s = document.createElement("section"), h = document.createElement("h4"), p = document.createElement("p"), b = document.createElement("button");
    s.className = "recs"; s.setAttribute("role", "status"); h.textContent = "Excerpts"; p.className = "held"; b.type = "button"; b.className = "again"; b.textContent = "Try again";
    b.onclick = () => { s.remove(); recShow(e, maps); };
    p.append("The excerpts of this record could not be loaded. ", b); s.append(h, p); maps.append(s);
  });
}
const recMark = s => s.split("==").map((t, i) => { const n = document.createElement(i % 2 ? "mark" : "span"); n.textContent = t; return n; });
const recBoxes = r => r.box.map(b => { const i = document.createElement("i"); ["left", "top", "width", "height"].forEach((k, j) => i.style[k] = b[j] * 100 + "%"); return i; });
const recImg = r => { const m = new Image(r.w, r.h); m.src = "excerpts/" + r.image + ".webp"; m.alt = "Lines from " + r.work + ", " + r.who; return m; };
function recLine(cls, label, body) { const p = document.createElement("p"); p.className = cls; if (label) { const l = document.createElement("span"); l.className = "lab"; l.textContent = label; p.append(l); } p.append(...[].concat(body)); return p; }
function recBig(e, r) {
  const d = document.createElement("div"); d.className = "bigshot"; d.append(recImg(r), ...recBoxes(r));
  d.style.width = r.h > 1.6 * r.w ? r.w + "px" : `min(100%, ${Math.round(r.w * 1.3)}px)`;
  document.getElementById("bigmaptitle").textContent = r.who + ", " + r.work;
  document.getElementById("bigmapbody").replaceChildren(d);
  document.documentElement.style.overflow = "hidden"; bigmap.showModal(); bigmap.scrollTop = 0;
}
// Stands in for the picture of a record that we cannot show: a written sheet, struck through.
const NOSCAN = '<svg viewBox="0 0 64 58" role="img" aria-label="No picture"><path class="sheet" d="M15 4h26l9 9v41H15z"/><path d="M41 4v9h9M22 20h20M22 27h20M22 34h20M22 41h12"/><path d="M8 52L56 7" stroke-width="2.4"/></svg>';
const atOf = r => r.at.join(",");
// Outline the marker, the excerpts and the points of the light curve of one place, or of none.
function hotPlace(place) {
  drawn?.curve?.querySelectorAll(".pt").forEach(p => p.classList.toggle("hot", !!place && p.dataset.at === place));
  drawn?.fig.querySelectorAll(".mark").forEach(m => m.classList.toggle("hot", !!place && m.dataset.at === place));
  detail.querySelectorAll(".recs [data-at]").forEach(x => x.classList.toggle("hot", !!place && x.dataset.at === place));
}
function recSection(e, list) {
  const s = document.createElement("section"); s.className = "recs";
  const draw = (n, focus) => {
    const r = list[n], tall = r.image && r.h > 1.6 * r.w;
    const h = document.createElement("h4"); h.append(e.computed ? "What observers wrote about this part of the sky " : "The record itself ");
    if (list.length > 1) { const c = document.createElement("small"); c.textContent = `${n + 1} of ${list.length} excerpts`; h.append(c); }
    const o = document.createElement("div"); o.className = "open" + (tall ? " tall" : ""); if (list.length === 1) o.dataset.at = atOf(r);
    o.onpointerenter = () => hotPlace(atOf(r)); o.onpointerleave = () => hotPlace();
    let b;
    if (r.image) { b = document.createElement("button"); b.type = "button"; b.className = "shot"; b.title = "Enlarge"; b.append(recImg(r), ...recBoxes(r)); b.onclick = () => recBig(e, r); }
    else { b = document.createElement("div"); b.className = "held"; b.tabIndex = -1; b.textContent = r.held; const m = document.createElement("a"); m.href = "#requests"; m.textContent = "How to contribute"; b.append(" ", m, "."); }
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
    o.append(b, w);
    const g = document.createElement("div"); g.className = "others";
    list.forEach((q, i) => { const x = document.createElement("button"); x.type = "button"; x.className = "other"; x.dataset.at = atOf(q); x.setAttribute("aria-pressed", i === n);
      const p = document.createElement("div"), z = (q.box || [])[0] || [0, 0, 0, 0]; if (!q.image) { p.className = "noimg"; p.innerHTML = NOSCAN; } else p.style.backgroundImage = `url(excerpts/${q.image}.webp)`;
      const wide = q.h <= 1.6 * q.w; if (q.image) p.style.backgroundSize = wide ? "240% auto" : "100% auto"; p.style.backgroundPosition = `${Math.min(100, Math.max(0, z[0] * 130))}% ${Math.min(100, (z[1] + z[3] / 2) * 100)}%`;
      const l = document.createElement("span"); l.textContent = q.short; x.append(p, l); x.onclick = () => draw(i, true); g.append(x);
      x.onpointerenter = x.onfocus = () => hotPlace(atOf(q)); x.onpointerleave = x.onblur = () => hotPlace(); });
    s.replaceChildren(h, o); if (e.computed) { const p = document.createElement("p"); p.className = "foot"; p.style.margin = "0 0 10px"; p.textContent = "None of these reports the supernova."; h.after(p); }
    if (list.length > 1) { o.before(g); if (focus) g.children[n].focus({preventScroll: true}); }
    if (drawn) { drawn.on = atOf(r); drawn.w = 0; fitWorld(); chosenPoints(); }
  };
  draw(0); return s;
}

const detail = document.getElementById("detail");
// The arcs and lines that belong to the selected event stand out.
function heat(i) {
  const hot = looseOf[i] ? new Set([looseOf[i].ai]) : arcsOf[i] || new Set();
  chart.querySelectorAll(".arc, .arclabel").forEach(a => a.classList.toggle("hot", hot.has(+a.dataset.a)));
  chart.querySelectorAll(".join").forEach(j => j.classList.toggle("hot", +j.dataset.i === i));
  chart.querySelectorAll(".loose").forEach(l => l.classList.toggle("hot", +l.dataset.g === i || +l.dataset.r === i));
}
function select(i, fromChart) {
  const e = EVENTS[i];
  picked = i;
  chart.querySelectorAll(".ev").forEach(g => g.classList.toggle("on", +g.dataset.i === i));
  const pill = e.computed ? '<span class="pill unchecked">Computed, not a record</span>' : e.status === "lead" ? '<span class="pill lead">Lead, unconfirmed match</span>' : e.status === "unchecked" ? '<span class="pill unchecked">Not checked against a catalog</span>' : "";
  detail.innerHTML = `${icon(e.type)}<div class="body"><div class="when">${yr(e.year)}${e.when ? ", " + e.when : ""} · ${e.computed ? e.kicker || ({supernova: "Supernova · dated from its remnant", nova: "Recurrent nova · projected from its eruptions"}[e.type] || "Periodic comet · computed from its orbit") : TYPES[e.type] + " · " + e.cultures.join(" and ")}</div><h3></h3><p></p><div class="src"></div></div>`;
  const maps = document.createElement("div"); maps.className = "maps"; maps.append(skyMap(e)); detail.prepend(maps);
  drawn = null;
  if (!e.computed) { const w = worldMap(e); maps.append(w); drawn = {e, fig: w}; fitWorld(); if (e.lc) { drawn.curve = lightCurve(e); maps.append(drawn.curve); fitCurve(); } }
  if (e.x) recShow(e, maps);
  heat(i);
  const hot = arcsOf[i] || new Set();
  const note = text => { const r = document.createElement("div"); r.className = "returns"; r.textContent = text;
    detail.querySelector(".body").insertBefore(r, detail.querySelector(".src")); };
  hot.forEach(ai => { const a = ARCS[ai], n = a.pts.findIndex(p => p.i === i); if (a.kind === "nova") { note(`Eruption ${n + 1} of the ${a.pts.length} known or projected eruptions of ${a.label} between ${yr(EVENTS[a.pts[0].i].year)} and ${yr(EVENTS[a.pts[a.pts.length - 1].i].year)}: ${a.pts[n].date}. The dashed arcs join them; the eruptions of 1217 and 1787 are identifications by Schaefer (2023), the others projections.`); return; }
    if (a.kind !== "comet") return;
    note(`Return ${n + 1} of the ${a.pts.length} returns of ${a.label} between ${yr(EVENTS[a.pts[0].i].year)} and ${yr(EVENTS[a.pts[a.pts.length - 1].i].year)}; perihelion ${a.pts[n].date}. The dashed arcs join them.`); });
  if (looseOf[i]) { const {ai, n} = looseOf[i], a = ARCS[ai];
    note(a.kind === "comet" ? `Possibly ${a.label}: it passed perihelion on ${a.pts[n].date}, by the computed orbit. The dotted line joins this record to that return.`
      : a.kind === "visit" ? `Possibly the previous visit of ${a.label}, computed for ${a.pts[n].date}. The dotted line joins this record to it.`
      : a.kind === "crater" ? `Proposed as the fall that made the crater ${a.label}, dated to ${a.pts[n].date} from the ground. The dotted line joins this record to it.`
      : a.kind === "storm" ? `Discussed with the solar storm that tree rings date to ${a.pts[n].date}. The dotted line joins this record to it.`
      : a.kind === "nova" ? `Possibly an eruption of ${a.label}, projected for ${a.pts[n].date}. The dotted line joins this record to it.`
      : `Possibly the supernova that left the remnant ${a.label}, dated to ${a.pts[n].date} from the remnant. The dotted line joins this record to it.`); }
  named(detail.querySelector("h3"), e);
  detail.querySelector(".body p").innerHTML = pill;
  if (!e.computed) { const t = document.createElement("div"); t.className = "trustline"; t.innerHTML = `<b>${{confirmed: "Confirmed", record: "Record", uncertain: "Uncertain", story: "Story"}[e.grade]}.</b> `; t.append(e.why); detail.querySelector(".body").append(t); }
  // A long description comes as a summary, then a paragraph or more for each region.
  const text = detail.querySelector(".body p");
  if (!e.paras) text.append(e.detail);
  else {
    let at = text, was = 0;
    if (e.gist) text.append(e.gist + (e.paras[0][0] ? "" : " "));
    e.paras.forEach(([k, ...ends]) => {
      if (k !== was || at !== text || (!e.gist && text.dataset.used)) { const p = document.createElement("p"); at.after(p); at = p; }
      if (k !== was) { const b = document.createElement("b"); b.className = "where"; b.textContent = GROUPS[k]; at.append(b, " "); }
      was = k; text.dataset.used = 1;
      const runs = []; for (let i = 0; i < ends.length; i += 2) runs.push(e.detail.slice(ends[i], ends[i + 1]));
      at.append(runs.join(" "));
    });
  }
  detail.querySelector(".src").append("Source: ", cites(e));
  if (!fromChart) {
    const sc = document.getElementById("scroll");
    sc.scrollTo({left: Math.max(0, marks[i].x - sc.clientWidth / 2), behavior: matchMedia("(prefers-reduced-motion: reduce)").matches ? "auto" : "smooth"});
  }
}

// A click on the chart away from any event clears the selection.
function deselect() {
  picked = -1;
  chart.querySelectorAll(".ev.on").forEach(g => g.classList.remove("on"));
  chart.querySelectorAll(".hot").forEach(x => x.classList.remove("hot"));
  detail.innerHTML = '<p class="none">Select an event on the timeline, or a row of the register, to read its record and see where it was in the sky and who saw it.</p>'; drawn = null;
}
// A click on an arc or its interval selects the return at the end nearer the pointer, and brings it into view.
chart.addEventListener("click", ev => {
  const g = ev.target.closest(".ev"), a = ev.target.closest("[data-p]");
  if (g) select(+g.dataset.i, true);
  else if (a) {
    const x = ev.clientX - chart.getBoundingClientRect().left, {p, q} = a.dataset;
    const i = Math.abs(marks[p].x - x) <= Math.abs(marks[q].x - x) ? +p : +q, at = marks[i].x - scroller.scrollLeft;
    select(i, at > 0 && at < scroller.clientWidth);
  } else deselect();
});

// Sky map: equirectangular, right ascension increasing to the left as on the sky,
// declination -90 to +90. One unit per degree.
const DEC0 = 90, DEC1 = -90, MW = 360, MH = DEC0 - DEC1;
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
  if (e.computed && !e.sky.length) { fig.innerHTML = '<p class="none">Computed, not recorded: we show no place in the sky.</p>'; return fig; }
  if (!e.sky.length) { fig.innerHTML = '<p class="none">The record names no place in the sky, so we show no sky map.</p>'; return fig; }
  const s = el("svg", {viewBox: `-14 -4 ${MW + 18} ${MH + 16}`, role: "img", "aria-label": `Sky map shading ${e.sky.map(a => a.name).join(", ")}`});
  const cp = el("clipPath", {id: "skyclip"}); cp.append(el("rect", {x: 0, y: 0, width: MW, height: MH})); s.append(cp);
  const g = el("g", {"clip-path": "url(#skyclip)"}); s.append(g);
  for (let ra = 0; ra <= 360; ra += 30) g.append(el("line", {class: "grid", x1: mx(ra), x2: mx(ra), y1: 0, y2: MH}));
  for (let dec = DEC1; dec <= 90; dec += 30) g.append(el("line", {class: dec ? "grid" : "eq", x1: 0, x2: MW, y1: my(dec), y2: my(dec)}));
  let ecl = ""; for (let ra = 0; ra <= 360; ra += 5) ecl += `${ra ? "L" : "M"}${mx(ra)},${my(Math.atan(Math.sin(ra * RAD) * Math.tan(23.44 * RAD)) / RAD)}`;
  g.append(el("path", {class: "ecl", d: ecl}));
  SKY.lines.forEach(l => { let d = ""; l.forEach((p, k) => { d += (k && Math.abs(p[0] - l[k - 1][0]) < 180 ? "L" : "M") + `${mx(p[0])},${my(p[1])}`; }); g.append(el("path", {class: "con", d})); });
  SKY.stars.forEach(([ra, dec, mag]) => { if (dec >= DEC1) g.append(el("circle", {class: "star", cx: mx(ra), cy: my(dec), r: Math.max(.35, 2.1 - mag * .4)})); });
  e.sky.forEach(a => {
    let pts = circle(a);
    if (a.dec + a.r >= 90) pts = [[0, a.dec - a.r], [360, a.dec - a.r], [360, 90], [0, 90]];
    if (a.dec - a.r <= -90) pts = [[0, a.dec + a.r], [360, a.dec + a.r], [360, -90], [0, -90]];
    [-360, 0, 360].forEach(sh => g.append(el("polygon", {class: "patch", points: pts.map(([ra, dec]) => `${mx(ra + sh)},${my(Math.min(90, dec))}`).join(" ")})));
  });
  const seen = new Set();
  e.sky.forEach(a => { const k = a.ra + "," + a.dec; if (seen.has(k)) return; seen.add(k);
    const y = a.dec + a.r >= 90 ? my(a.dec - a.r) + 12 : my(a.dec) - a.r - 3;
    g.append(el("text", {class: "pname", x: Math.min(MW - 20, Math.max(20, mx(a.ra))), y: Math.max(9, y), "text-anchor": "middle"}, a.name)); });
  for (let h = 0; h < 24; h += 4) s.append(el("text", {class: "axis", x: mx(h * 15), y: MH + 9, "text-anchor": "middle"}, h + "h"));
  [60, 30, 0, -30, -60].forEach(d => s.append(el("text", {class: "axis", x: -2, y: my(d) + 2.5, "text-anchor": "end"}, (d > 0 ? "+" : d < 0 ? "−" : "") + Math.abs(d) + "°")));
  const open = document.createElement("button"); open.type = "button"; open.className = "enlarge"; open.title = "Enlarge the map";
  open.setAttribute("aria-label", `Enlarge the sky map shading ${e.sky.map(a => a.name).join(", ")}`);
  open.append(s); open.addEventListener("click", () => enlargeSky(e, fig)); fig.append(open);
  const cap = document.createElement("figcaption");
  cap.textContent = (e.computed || e.type === "variable" ? `Marked: the position of ${e.type === "nova" || e.type === "variable" ? "" : "the remnant "}${e.sky[0].name}.` : `Shaded: the part of the sky that the text names (${e.sky.map(a => a.name).join(", ")}). The patches are approximate and show where the object was, not its path.`) + ` Stars to magnitude 4.5 with the Western constellation figures; east is to the left; dotted line: ecliptic.`;
  fig.append(cap);
  return fig;
}

// World map: equirectangular, 84 N to 60 S, one unit per degree. A marker for each observer that
// data/observers.csv lists, and one at the usual place of every other culture that recorded the event.
const WW = 360, WN = 84, WH = 144;
const NAMED = 0, REGION = 2;
const usualPlace = (c, year) => (PLACES[c] || []).filter(p => p[0] <= year).pop();
// The observers of an event, with those at one place joined: {place, lat, lon, sure, date, who}.
function observersOf(e) {
  const own = (e.obs || []).map(([place, lat, lon, k, date, who, cultures]) => ({place, lat, lon, k, date, who, cultures}));
  const covered = new Set(own.flatMap(o => o.cultures));
  e.cultures.filter(c => !covered.has(c)).forEach(c => { const p = usualPlace(c, e.year); if (p) own.push({place: p[1], lat: p[2], lon: p[3], k: REGION, date: "", who: c, cultures: [c]}); });
  const at = new Map();
  own.forEach(o => { const key = o.lat + "," + o.lon; at.has(key) ? at.get(key).push(o) : at.set(key, [o]); });
  return [...at.values()].map(list => { const first = list.find(o => o.date) || list[0];
    return {lat: first.lat, lon: first.lon, sure: list.some(o => o.k === NAMED), date: first.date, label: first.date || e.when || e.year_label, list}; });
}
// The colors of the timeline: the region of an observer's cultures or, for one who belongs to none of the
// event's cultures, that of the culture whose usual place is nearest.
const nearestCulture = (o, year) => Object.keys(PLACES).map(c => [c, usualPlace(c, year)]).filter(([, p]) => p)
  .reduce((b, [c, p]) => { const d = Math.hypot(p[2] - o.lat, p[3] - o.lon); return d < b[0] ? [d, c] : b; }, [Infinity, ""])[1];
const kindsOf = (o, year) => [...new Set((o.cultures.length ? o.cultures : [nearestCulture(o, year)]).map(kindOf))];
const overlaps = (a, b) => a[0] < b[2] && b[0] < a[2] && a[1] < b[3] && b[1] < a[3];
const PLACE_NOTE = [o => o.place, o => `probably ${o.place}`, o => `place not known, shown at ${o.place}`];
const dateOf = (e, o) => o.date || `${e.when || e.year_label} (the event's date)`;
const told = (e, o) => `${o.who[0].toUpperCase() + o.who.slice(1)}, ${PLACE_NOTE[o.k](o)}: ${dateOf(e, o)}`;
// Draw the map for a width on the page: px is the size of a pixel in degrees, so that text and markers keep their size.
// on: the marker of the chosen excerpt, "lat,lon", drawn larger and with a ring.
function drawWorld(e, px, on) {
  const obs = observersOf(e), size = 12.5 * px, r = 4 * px, h = size * 1.02, gap = 2.5 * px;
  const s = el("svg", {viewBox: `0 0 ${WW} ${WH}`, role: "img", "aria-label": "World map of the observers. " + obs.flatMap(o => o.list).map(o => told(e, o)).join(". ")});
  for (let x = 30; x < 360; x += 30) s.append(el("line", {class: "grid", x1: x, x2: x, y1: 0, y2: WH}));
  for (let lat = -30; lat <= 60; lat += 30) s.append(el("line", {class: lat ? "grid" : "eq", x1: 0, x2: WW, y1: WN - lat, y2: WN - lat}));
  const g = el("g", {transform: `translate(0 ${WN - 90}) scale(.1)`}); g.append(el("path", {class: "land", d: LAND, "fill-rule": "evenodd", "stroke-width": 7 * px})); s.append(g);
  pen.font = `20px ${css("--body")}`;
  const marks = obs.map(o => ({o, at: o.lat + "," + o.lon, r: o.lat + "," + o.lon === on ? r * 1.45 : r, x: o.lon + 180, y: WN - o.lat, w: pen.measureText(o.label).width / 20 * size * 1.04}));
  const reach = m => m.r + (m.at === on ? 3 * px : 0);
  const taken = marks.map(m => [m.x - reach(m), m.y - reach(m), m.x + reach(m), m.y + reach(m)]), lines = el("g"), dots = el("g"), names = el("g");
  // Labels sit above their markers. Where they would run into each other, each looks for the nearest
  // free place, upward first, and a thin line leads to it.
  const crowd = m => marks.reduce((n, k) => n + (Math.hypot(k.x - m.x, k.y - m.y) < 30 * px), 0);
  // How many marker-to-label lines a new line would cross, so that crossed lines are a last resort.
  const drawnLines = [], side = (a, b, c) => Math.sign((b[0] - a[0]) * (c[1] - a[1]) - (b[1] - a[1]) * (c[0] - a[0]));
  const crosses = (a, b) => drawnLines.filter(([c, d]) => side(a, b, c) !== side(a, b, d) && side(c, d, a) !== side(c, d, b)).length;
  const strikes = (a, b) => { let n = 0; for (const t of taken) for (let k = 1; k < 12; k++) { const x = a[0] + (b[0] - a[0]) * k / 12, y = a[1] + (b[1] - a[1]) * k / 12; if (Math.hypot(x - a[0], y - a[1]) > r * 1.3 && x > t[0] && x < t[2] && y > t[1] && y < t[3]) { n++; break; } } return n; };
  // Whether a label would stand nearer to another marker than to its own, and so be read as that one's.
  const off = (k, box) => Math.hypot(Math.max(box[0] - k.x, 0, k.x - box[2]), Math.max(box[1] - k.y, 0, k.y - box[3]));
  const strays = (m, box) => { const own = off(m, box); return marks.some(k => k !== m && off(k, box) < own + .3 * h); };
  marks.slice().sort((a, b) => crowd(a) - crowd(b) || a.y - b.y).forEach(m => {
    let best = null;
    for (let ring = 0; ring < 26; ring++) {
      const d = ring * h * .7;
      if (best && d > best.cost) break;
      for (let a = 0; a < (ring ? 24 : 1); a++) {
        const th = Math.PI / 12 * (a % 2 ? (a + 1) / 2 : -a / 2), up = Math.cos(th);
        const cx = Math.min(WW - m.w / 2 - px, Math.max(m.w / 2 + px, m.x + Math.sin(th) * (d + (ring ? m.w / 2 : 0))));
        const cy = up >= 0 ? m.y - reach(m) - gap - h / 2 - up * d : m.y + reach(m) + gap + h / 2 - up * d;
        const box = [cx - m.w / 2 - px, cy - h / 2, cx + m.w / 2 + px, cy + h / 2];
        if (box[1] < 0 || box[3] > WH || taken.some(t => overlaps(box, t))) continue;
        const end = [Math.min(box[2] - px, Math.max(box[0] + px, m.x)), Math.min(box[3], Math.max(box[1], m.y))];
        const cost = d + (1 - up) * h * 1.2 + (ring ? (crosses([m.x, m.y], end) + strikes([m.x, m.y], end)) * h * 5 : 0) + (strays(m, box) ? h * 2.5 : 0);
        if (!best || cost < best.cost) best = {cost, cx, cy, box, end, ring};
      }
    }
    const hollow = m.o.sure ? "" : " hollow", tip = m.o.list.map(o => told(e, o)).join("\n");
    const kinds = [...new Set(m.o.list.flatMap(o => kindsOf(o, e.year)))], style = `--c: var(--c-${kinds[0]})`, R = hollow ? m.r * .9 : m.r;
    const dot = el("g", {class: "mark" + hollow + (m.at === on ? " on" : ""), style, "data-at": m.at}); dot.append(el("circle", {class: "hit", cx: m.x, cy: m.y, r: r * 2.2}), el("circle", {class: "ring", cx: m.x, cy: m.y, r: m.r + 2 * px, "stroke-width": 2 * px}), el("circle", {cx: m.x, cy: m.y, r: R, "stroke-width": (hollow ? 1.8 : 1) * px}), el("title", {}, tip));
    // observers from two regions at one place: the right half takes the second color
    if (kinds[1]) dot.append(el("path", {class: "half", style: `--c: var(--c-${kinds[1]})`, d: `M${m.x},${m.y - R}A${R},${R} 0 0 1 ${m.x},${m.y + R}${hollow ? "" : "Z"}`, "stroke-width": (hollow ? 1.8 : 0) * px}));
    m.at === on ? dots.append(dot) : dots.prepend(dot);
    if (!best) return;  // no room at all: the marker, its title and the list still give the date
    taken.push(best.box);
    if (best.ring) { lines.append(el("line", {class: "leader", style, x1: m.x, y1: m.y, x2: best.end[0], y2: best.end[1], "stroke-width": .9 * px})); drawnLines.push([[m.x, m.y], best.end]); }
    const t = el("text", {class: "mdate" + (m.o.date ? "" : " loose"), x: best.cx, y: best.cy + size * .34, "text-anchor": "middle", "font-size": size, "stroke-width": 2.5 * px, "data-at": m.at}, m.o.label); t.append(el("title", {}, tip)); names.append(t);
  });
  s.append(lines, dots, names);
  return s;
}
function worldMap(e) {
  const fig = document.createElement("figure"), open = document.createElement("button"), cap = document.createElement("figcaption"), obs = observersOf(e);
  fig.className = "skymap worldmap";
  open.type = "button"; open.className = "enlarge"; open.title = "Enlarge the map"; open.setAttribute("aria-label", "Enlarge the world map of the observers");
  open.addEventListener("click", () => enlargeWorld(e, fig));
  open.addEventListener("pointerover", ev => hotPlace(ev.target.closest?.("[data-at]")?.dataset.at));
  open.addEventListener("pointerleave", () => hotPlace());
  const sure = obs.some(o => o.sure), hollow = obs.some(o => !o.sure), own = obs.some(o => o.date), loose = obs.some(o => !o.date);
  cap.textContent = "Who saw it, and when. " + (sure ? "Solid marker: a place that the text names. " : "")
    + (hollow ? "Hollow marker: the text we have gives no exact place, so the marker stands in for a region, at its capital or another usual place of the time, or at the observer's likely home. " : "")
    + (own ? "Upright date: the observer's own. " : "") + (loose ? "Slanted date: that of the event as a whole, since we have no separate one for this observer. " : "")
    + "Coastlines are those of today, from Natural Earth.";
  const here = new Set(obs.flatMap(o => o.list).flatMap(o => kindsOf(o, e.year))), key = document.createElement("div");
  key.className = "mapkey"; key.innerHTML = Object.keys(REGIONS).filter(k => here.has(k)).map(k => `<span>${region(k)}${REGIONS[k]}</span>`).join("");
  cap.prepend(key);
  fig.append(open, cap);
  return fig;
}
// The map in the panel is drawn for its width, and again when that changes.
let drawn = null;
function fitWorld() {
  if (!drawn) return;
  const open = drawn.fig.querySelector(".enlarge"), w = open.clientWidth;
  if (w && w !== drawn.w) { drawn.w = w; open.replaceChildren(drawWorld(drawn.e, WW / w * (w < 420 ? .82 : 1), drawn.on)); }
}
addEventListener("resize", () => { fitWorld(); fitCurve(); });
document.fonts?.ready.then(() => { if (drawn) { drawn.w = 0; fitWorld(); drawn.cw = 0; fitCurve(); } });

// Light curve: magnitude against time, bright at the top. Time runs as its square root, so that the first weeks get
// room (a curve of many years has an even scale); below the curve a strip shows sightings without a brightness. A star is an observer who has a marker on the
// world map, a dot any other.
const LC = {day: 0, end: 1, kind: 2, mag: 3, err: 4, limit: 5, who: 6, src: 7, at: 8, group: 9, label: 10};
const REFS = [["Venus", -4.5], ["Jupiter", -2.7], ["Sirius", -1.5], ["Vega", 0], ["the Pole Star", 2], ["limit of the naked eye", 6], ["Neptune", 7.8], ["Pluto", 14]];
const MONTH = "Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec".split(" ");
const starPath = (x, y, r) => { let d = ""; for (let k = 0; k < 16; k++) { const a = k * Math.PI / 8 - Math.PI / 2, q = k % 2 ? r * .42 : k % 4 ? r * .68 : r; d += (k ? "L" : "M") + (x + q * Math.cos(a)).toFixed(1) + "," + (y + q * Math.sin(a)).toFixed(1); } return d + "Z"; };
const magText = p => p[LC.mag] === null ? "" : (p[LC.limit] === 1 ? "not seen, so fainter than magnitude " : p[LC.limit] ? "estimated magnitude " : "magnitude ") + String(p[LC.mag]).replace("-", "\u2212") + (p[LC.err] ? " \u00b1 " + p[LC.err] : "");
const lcLast = lc => Math.max(...lc.pts.map(p => Math.max(p[LC.day], p[LC.end]))), lcRoot = lc => lc.pts.filter(p => p[LC.mag] !== null).length > 3 && (lc.steep || lcLast(lc) <= 1500);
const lcAt = p => p[LC.at] ? p[LC.at].join(",") : "";
function drawCurve(e, W) {
  const lc = e.lc, known = lc.pts.filter(p => p[LC.mag] !== null), rest = lc.pts.filter(p => p[LC.mag] === null);
  const last = lcLast(lc), L = known.length ? 34 : 14, R = 16, T = 12, PH = known.length ? Math.max(190, Math.min(270, W * .5)) : 0;
  const warp = lcRoot(lc) ? lc.steep ? Math.cbrt : Math.sqrt : v => v, x = d => L + 8 + (W - L - R - 8) * (last ? warp(d) / warp(last) : .4);
  // Sightings without a brightness go to the first row of the strip that is free.
  const ends = [], gap = known.length ? 13 : 20, rows = rest.map(p => { const a = x(p[LC.day]) - 8, b = x(Math.max(p[LC.day], p[LC.end])) + 8; let k = ends.findIndex(z => z < a); if (k < 0) k = ends.length; ends[k] = b; return k; });
  const S0 = T + PH, SH = rest.length ? ends.length * gap + 26 : 0, H = S0 + SH + 24;
  const s = el("svg", {viewBox: `0 0 ${W} ${H}`, tabindex: 0, role: "group", "aria-label": `${known.length ? "Light curve" : "Time that it was seen"}, ${lc.pts.length} points. The left and right arrow keys go through them.`});
  let y = () => 0;
  if (known.length) {
    let top = Math.min(...known.map(p => p[LC.mag] - p[LC.err])), low = Math.max(...known.map(p => p[LC.mag] + p[LC.err])); const few = Math.max(0, 3 - low + top) / 2; top -= few; low += few; const pad = Math.max(.35, (low - top) * .07); top -= pad; low += pad * 1.5;
    y = m => T + PH * (m - top) / (low - top);
    if (low > 6) s.append(el("rect", {class: "dim", x: L, y: Math.max(T, y(6)), width: W - L, height: S0 - Math.max(T, y(6))}));
    const step = low - top > 9 ? 2 : low - top > 3 ? 1 : .5;
    for (let m = Math.ceil(top / step) * step; m <= low - .1 * step; m += step) s.append(el("text", {class: "axis", x: L - 7, y: y(m) + 4, "text-anchor": "end"}, String(m).replace("-", "\u2212")));
    const crowded = (m, name) => known.some(p => x(p[LC.day]) > W - 24 - name.length * 6 && y(p[LC.mag]) > y(m) - 24 && y(p[LC.mag]) < y(m) + 9);
    REFS.filter(([, m]) => m > top && m < low).forEach(([name, m]) => { s.append(el("line", {class: "ref", x1: L, x2: W, y1: y(m), y2: y(m)}), el("text", crowded(m, name) ? {class: "refname", x: L + 8, y: y(m) - 4} : {class: "refname", x: W - 8, y: y(m) - 4, "text-anchor": "end"}, name)); });
    s.append(el("line", {class: "edge", x1: L, x2: L, y1: 0, y2: S0}));
    (lc.line || []).forEach(run => { const d = run.map(([t, m], k) => (k ? "L" : "M") + x(t).toFixed(1) + "," + y(m).toFixed(1)).join(""); s.append(el("path", {class: "glow", d}), el("path", {class: "guide", d})); });
  }
  if (rest.length && known.length) s.append(el("line", {class: "edge", x1: 0, x2: W, y1: S0, y2: S0}));
  if (rest.length) s.append(el("text", {class: "striphead", x: 10, y: S0 + 16}, known.length ? "Seen, with no brightness given" : "Seen"));
  // Months along the time axis, as many as there is room for; the first one and each January carry the year.
  s.append(el("line", {class: "edge", x1: 0, x2: W, y1: H - 24, y2: H - 24}));
  let free = -9, first = true; const years = lc.ticks.length > 1 && lc.ticks.every(t => t[1] === 0);
  lc.ticks.forEach(([d, m, yr]) => { const t = years ? String(yr) : MONTH[m] + (first || m === 0 ? " " + yr : ""), w = t.length * 6.4; if (x(d) - w / 2 < free || x(d) + w / 2 > W - 2 || x(d) - w / 2 < 2) return;
    s.append(el("line", {class: "edge", x1: x(d), x2: x(d), y1: H - 24, y2: H - 19}), el("text", {class: "axis", x: x(d), y: H - 7, "text-anchor": "middle"}, t)); free = x(d) + w / 2 + 9; first = false; });
  // Dots first, so that the stars lie on top.
  const spots = [], mags = known.map(p => p[LC.mag]), bright = Math.min(...mags), range = Math.max(...mags) - bright || 1;
  lc.pts.map((p, i) => [p, i]).sort((a, b) => !!a[0][LC.at] - !!b[0][LC.at]).forEach(([p, i]) => {
    const own = p[LC.at], g = el("g", {class: "pt" + (p[LC.limit] ? " limit" : ""), "data-i": i, "data-at": lcAt(p), style: `--c: var(--c-${p[LC.group]})`}), X = x(p[LC.day]);
    let Y, r;
    if (p[LC.mag] !== null) {
      Y = y(p[LC.mag]); r = own ? 9.5 - 4.5 * (p[LC.mag] - bright) / range : 3.2;
      if (p[LC.err]) g.append(el("line", {class: "err", x1: X, x2: X, y1: y(p[LC.mag] - p[LC.err]), y2: y(p[LC.mag] + p[LC.err])}));
      g.append(p[LC.limit] === 1 ? el("path", {class: "shape", d: `M${X - 6},${Y - 4}H${X + 6}L${X},${Y + 7}Z`}) : own ? el("path", {class: "shape", d: starPath(X, Y, r)}) : el("circle", {class: "shape", cx: X, cy: Y, r}));
    } else {
      Y = S0 + 28 + rows[rest.indexOf(p)] * gap; r = 5.5;
      if (p[LC.kind]) g.append(el("line", {class: "span" + (p[LC.kind] === 2 ? " loose" : ""), x1: X, x2: x(p[LC.end]), y1: Y, y2: Y}));
      g.append(p[LC.kind] === 2 ? el("circle", {class: "shape", cx: (X + x(p[LC.end])) / 2, cy: Y, r: 3.4}) : el("path", {class: "shape", d: starPath(X, Y, r)}));
    }
    const mid = p[LC.kind] === 2 ? (X + x(p[LC.end])) / 2 : X;
    g.append(el("circle", {class: "halo", cx: mid, cy: Y, r: r + 3.5})); s.append(g);
    spots[i] = {x: mid, y: Y, a: Math.min(X, mid), b: p[LC.kind] ? x(p[LC.end]) : mid, g};
  });
  return Object.assign(s, {spots, size: [W, H]});
}
function lightCurve(e) {
  const fig = document.createElement("figure"), lc = e.lc, plot = document.createElement("div"), tip = document.createElement("div"), cap = document.createElement("figcaption");
  const known = lc.pts.some(p => p[LC.mag] !== null), stars = lc.pts.some(p => p[LC.at]), dots = lc.pts.some(p => !p[LC.at]);
  fig.className = "skymap lcurve"; tip.className = "tip"; tip.hidden = true; tip.setAttribute("aria-live", "polite"); plot.className = "plot";
  cap.textContent = (known ? "How bright it was. " : "How long it was seen. ") + lc.note + (stars && dots ? " Stars mark observers on the world map above, dots all others." : "")
    + (lc.line ? " The line only guides the eye." : "") + (lc.pts.some(p => p[LC.limit] === 1) ? " An open arrowhead means that it was looked for and not seen." : "") + (lc.pts.some(p => p[LC.limit] === 2) ? " An open star or dot is an estimate." : "") + (lcRoot(lc) ? lcLast(lc) > 60 ? " The first weeks are drawn wider than the later months." : " The first days are drawn wider than the later ones." : "")
    + (stars ? " Point to a star to find its observer on the map and in the excerpts; select it to open the excerpt." : "");
  let cur = -1;
  const show = i => {
    if (i === cur) return; cur = i;
    const s = plot.firstChild; s.spots.forEach((q, k) => q.g.classList.toggle("cur", k === i));
    if (i < 0) { tip.hidden = true; hotPlace(); return; }
    const p = lc.pts[i], q = s.spots[i], b = document.createElement("b"), at = lcAt(p); hotPlace(at);
    b.textContent = lc.who[p[LC.who]]; const src = p[LC.src] < 0 ? "" : lc.src[p[LC.src]].map(s => s[0]).join("; "), n = document.createElement("i"); n.textContent = src;
    tip.replaceChildren(b, p[LC.label][0].toUpperCase() + p[LC.label].slice(1), ...(p[LC.mag] === null ? [] : [": " + magText(p)]), ...(src ? [document.createElement("br"), n] : []));
    tip.hidden = false;
    // Beside the point, on the side with more room, and inside the figure.
    const k = s.clientWidth / s.size[0], X = q.x * k, w = tip.offsetWidth, h = tip.offsetHeight;
    tip.style.left = Math.max(0, X > s.clientWidth / 2 ? X - w - 16 : Math.min(X + 16, s.clientWidth - w)) + "px"; tip.style.top = Math.max(0, Math.min(q.y * k - h / 2, s.clientHeight - h)) + "px";
  };
  const nearest = ev => { const s = plot.firstChild, b = s.getBoundingClientRect(), k = s.size[0] / b.width, X = (ev.clientX - b.left) * k, Y = (ev.clientY - b.top) * k;
    let best = -1, d = 24; s.spots.forEach((q, i) => { const z = Math.hypot(X < q.a ? q.a - X : X > q.b ? X - q.b : 0, Y - q.y); if (z < d) { d = z; best = i; } }); return best; };
  // Open the excerpt from the point's place; again for the next one from there.
  const open = i => { const at = i < 0 ? "" : lcAt(lc.pts[i]); if (!at) return;
    const own = [...detail.querySelectorAll(".recs .other")].filter(o => o.dataset.at === at), n = own.findIndex(o => o.getAttribute("aria-pressed") === "true");
    if (own.length) { own[(n + 1) % own.length].onclick(); plot.firstChild.focus({preventScroll: true}); hotPlace(at); } };
  plot.addEventListener("pointermove", ev => show(nearest(ev)));
  plot.addEventListener("pointerdown", ev => show(nearest(ev)));
  plot.addEventListener("pointerleave", ev => { if (ev.pointerType === "mouse") show(-1); });
  plot.addEventListener("click", ev => open(nearest(ev)));
  plot.addEventListener("focusout", () => show(-1));
  plot.addEventListener("keydown", ev => { const step = {ArrowRight: 1, ArrowLeft: -1}[ev.key];
    if (step) { ev.preventDefault(); show(Math.max(0, Math.min(lc.pts.length - 1, cur < 0 ? 0 : cur + step))); } else if (ev.key === "Enter") open(cur); else if (ev.key === "Escape") show(-1); });
  const more = document.createElement("details"), sum = document.createElement("summary"), box = document.createElement("div"), table = document.createElement("table");
  sum.textContent = `The ${lc.pts.length === 1 ? "observation" : lc.pts.length + " observations"} as a table`; box.className = "values";
  table.innerHTML = "<thead><tr><th>Date</th><th>Observer</th><th>Brightness</th><th>Source</th></tr></thead>"; const body = table.createTBody();
  lc.pts.forEach(p => { const r = body.insertRow(); [p[LC.label], lc.who[p[LC.who]], magText(p) || "not given"].forEach(t => { r.insertCell().textContent = t; });
    const c = r.insertCell(); if (p[LC.src] < 0) c.textContent = "see below"; else lc.src[p[LC.src]].forEach(([t, u], k) => { const a = document.createElement("a"); a.href = u; a.target = "_blank"; a.rel = "noopener"; a.textContent = t; c.append(k ? "; " : "", a); }); });
  box.append(table); more.append(sum, box); fig.append(plot, tip, cap, more);
  fig.redraw = w => { cur = -1; tip.hidden = true; plot.replaceChildren(drawCurve(e, w)); };
  return fig;
}
// The points of the chosen excerpt's place keep an outline, as its marker does.
const chosenPoints = () => drawn?.curve?.querySelectorAll(".pt").forEach(p => p.classList.toggle("on", !!drawn.on && p.dataset.at === drawn.on));
function fitCurve() {
  const w = drawn?.curve?.querySelector(".plot").clientWidth;
  if (w && w !== drawn.cw) { drawn.cw = w; drawn.curve.redraw(w); chosenPoints(); }
}

// A map across the whole window. Escape, the button or a click outside closes it.
const bigmap = document.getElementById("bigmap");
let redrawBig = null;
function enlarge(e, fig, cls, s) {
  const big = document.createElement("figure"), pan = document.createElement("div");
  big.className = cls; pan.className = "pan";
  pan.append(s); big.append(pan, fig.querySelector("figcaption").cloneNode(true));
  named(document.getElementById("bigmaptitle"), e);
  document.getElementById("bigmapbody").replaceChildren(big);
  document.documentElement.style.overflow = "hidden";
  bigmap.showModal();
  bigmap.scrollTop = 0;
  return pan;
}
// On a narrow screen the map scrolls sideways: start at the marked place, a fraction of the way across.
const panTo = (pan, part) => { pan.scrollLeft = part * pan.scrollWidth - pan.clientWidth / 2; };
function enlargeSky(e, fig) {
  const s = fig.querySelector("svg").cloneNode(true);
  s.querySelector("clipPath").id = "bigskyclip"; s.querySelector("g").setAttribute("clip-path", "url(#bigskyclip)");
  s.querySelectorAll(".star").forEach(c => c.setAttribute("r", c.getAttribute("r") * .6));
  panTo(enlarge(e, fig, "skymap", s), (mx(e.sky[0].ra) + 14) / (MW + 18));
}
// The world map is drawn anew for the larger size, with a list of the observers below it.
function enlargeWorld(e, fig) {
  const pan = enlarge(e, fig, "skymap worldmap", drawWorld(e, WW / 1000, drawn?.on)), obs = observersOf(e);
  let w = 0;
  redrawBig = () => { const n = pan.firstChild.getBoundingClientRect().width; if (n && n !== w) { w = n; pan.replaceChildren(drawWorld(e, WW / n * 1.2, drawn?.on)); } };
  redrawBig();
  const list = document.createElement("ul"); list.className = "observers";
  obs.flatMap(o => o.list).sort((a, b) => a.k - b.k).forEach(o => { const li = document.createElement("li"), i = document.createElement("i");
    li.innerHTML = kindsOf(o, e.year).map(region).join("");
    li.append(dateOf(e, o), ": ", o.who, ", "); i.append(PLACE_NOTE[o.k](o)); li.append(i); list.append(li); });
  pan.after(list);
  const xs = obs.map(o => (o.lon + 180) / WW).sort((a, b) => a - b);
  panTo(pan, xs[xs.length >> 1]);
}
addEventListener("resize", () => redrawBig?.());
bigmap.addEventListener("close", () => { redrawBig = null; document.documentElement.style.overflow = ""; });
bigmap.addEventListener("click", ev => {
  const b = bigmap.getBoundingClientRect(), outside = ev.clientY < b.top || ev.clientY > b.bottom;
  if (ev.target.closest(".close") || (ev.target === bigmap && outside)) bigmap.close();
});

const rows = document.getElementById("rows");
// Sorting the register: each column header is a button; a second press reverses the order.
// Ties keep the order by year.
const TORDER = Object.keys(TYPES);
const bare = s => s.replace(/^[^\p{L}\p{N}]+/u, "").toLocaleLowerCase();
const collate = new Intl.Collator().compare;
const keyed = f => { let keys; return (a, b) => { keys = keys || new Map(EVENTS.map(e => [e, f(e)])); return collate(keys.get(a), keys.get(b)); }; };
const SORTS = {
  year: (a, b) => a.year - b.year,
  type: (a, b) => TORDER.indexOf(a.type) - TORDER.indexOf(b.type),
  title: keyed(e => bare(full(e))),
  cultures: keyed(e => e.cultures.join(", ")),
  source: keyed(e => bare(e.source)),
};
let sortKey = "year", sortDir = 1;
document.querySelectorAll("thead th[data-k]").forEach(th => th.querySelector("button").addEventListener("click", () => {
  sortDir = sortKey === th.dataset.k ? -sortDir : 1; sortKey = th.dataset.k;
  document.querySelectorAll("thead th[data-k]").forEach(x => x.setAttribute("aria-sort", x === th ? (sortDir > 0 ? "ascending" : "descending") : "none"));
  drawRows(); document.querySelector(".tablewrap").scrollTop = 0;
}));
// The search box keeps the rows whose year, name, cultures, source or record holds every word
// typed, ignoring case and accents.
const fold = t => t.normalize("NFD").replace(/[\u0300-\u036f]/g, "").toLowerCase();
let HAY = null;
const hay = () => HAY = HAY || EVENTS.map(e => fold([e.year_label, e.when, e.title, e.name, e.type_label, e.cultures.join(" "), e.source, e.detail].join(" ")));
const search = document.getElementById("search"), found = document.getElementById("found");
let words = [];
const matches = i => words.every(w => hay()[i].includes(w));
search.addEventListener("input", () => { words = fold(search.value).split(/\s+/).filter(Boolean); drawRows(); document.querySelector(".tablewrap").scrollTop = 0; });
search.addEventListener("keydown", ev => { if (ev.key === "Escape" && search.value) { search.value = ""; search.dispatchEvent(new Event("input")); } });
// A search also finds the events that nobody recorded (remnants, returns of comets, storms); without one the register holds records only.
const GHOST = "Computed, not a record";
function rowOf(i) {
  const e = EVENTS[i], tr = document.createElement("tr");
  tr.classList.add("g-" + e.grade);
  if (e.status === "lead") tr.classList.add("rowlead");
  tr.innerHTML = `<td class="y">${e.year_label}</td><td class="i">${icon(e.type)}</td><td></td><td></td><td></td>`;
  named(tr.children[2], e);
  e.cultures.forEach(c => { const s = document.createElement("span"); s.className = "culture"; s.innerHTML = region(kindOf(c)); s.append(c); tr.children[3].append(s); });
  if (e.computed) { tr.classList.add("ghost"); tr.children[3].textContent = GHOST; }
  tr.children[4].append(cites(e));
  tr.addEventListener("click", () => { select(i, false); detail.scrollIntoView({block: "nearest"}); });
  return tr;
}
// The register holds thousands of rows, so only those near the view exist. A browser sizes the
// columns of a table from the widest cells of all its rows; to get the same widths, an unseen
// table (the probe) lays out just the rows with the longest text, and the register copies them.
const tablewrap = document.getElementById("tablewrap"), table = tablewrap.firstElementChild;
const [padTop, padBottom] = table.querySelectorAll("tbody.pad");
const probe = document.createElement("div"); probe.className = "probe"; probe.setAttribute("aria-hidden", "true"); probe.inert = true;
tablewrap.parentNode.append(probe);
// Text widths for that choice: the sum of the widths of its characters, each measured once per font.
const pen = document.createElement("canvas").getContext("2d");
const ruler = font => { const w = new Map(); pen.font = font; return s => { let n = 0; for (const c of s) { let x = w.get(c); if (x === undefined) { pen.font = font; w.set(c, x = pen.measureText(c).width); } n += x; } return n; }; };
const longest = (len, parts) => parts.reduce((n, w) => Math.max(n, len(w)), 0), BREAKS = /\s+|(?<=[-\u2010\u2013\u2014])/;
function measure() {
  const title = ruler(`18px ${css("--display")}`), body = ruler(`15px ${css("--body")}`), src = ruler(`italic 15px ${css("--body")}`);
  return EVENTS.map(e => { const t = full(e); return [e.year_label.length, title(t), longest(title, t.split(BREAKS)), e.computed ? body(GHOST) : e.cultures.reduce((n, c) => n + 34 + body(c), 0),
    longest(body, e.computed ? GHOST.split(" ") : e.cultures), src(e.source), longest(src, e.source.split(BREAKS))]; });
}
let wide = null;     // for each event, the seven widths above; the web fonts change them
let order = [];      // the events of the rows, in order
let heights = [];    // the height of each row: an estimate until it has been drawn, then as measured
let rowEls = new Map(), from = 0, to = 0, headH = 0;
function widest() {
  wide = wide || measure();
  const keep = new Set();
  wide[0].forEach((_, k) => {
    const top = [];  // the 12 rows with the greatest length k
    for (const i of order) {
      const n = wide[i][k];
      if (top.length === 12 && n <= wide[top[11]][k]) continue;
      let at = top.length; while (at && wide[top[at - 1]][k] < n) at--;
      top.splice(at, 0, i); if (top.length > 12) top.pop();
    }
    top.forEach(i => keep.add(i));
  });
  return keep;
}
function fitColumns() {
  const copy = document.createElement("table"), body = document.createElement("tbody"), head = table.tHead.cloneNode(true);
  head.querySelectorAll("th").forEach(th => th.removeAttribute("data-k"));
  widest().forEach(i => body.append(rowOf(i)));
  if (!order.length) body.append(noRow());
  copy.append(head, body); probe.style.width = tablewrap.clientWidth + "px"; probe.replaceChildren(copy);
  const w = [...head.rows[0].cells].map(c => c.getBoundingClientRect().width), all = copy.getBoundingClientRect().width;
  probe.replaceChildren();
  const cols = document.createElement("colgroup");
  w.forEach(x => { const c = document.createElement("col"); c.style.width = x + "px"; cols.append(c); });
  table.querySelector("colgroup")?.remove(); table.prepend(cols);
  table.style.tableLayout = "fixed"; table.style.width = all + "px";
  // Lines of text in the event, culture and source cells, at the line heights of their fonts, plus the padding.
  const lines = (n, col) => Math.max(1, Math.ceil(1.04 * n / (w[col] - 28)));
  heights = order.map(i => { const m = wide[i]; return 15 + Math.max(27 * lines(m[1], 2), 22.5 * lines(m[3], 3), 22.5 * lines(m[5], 4)); });
}
const noRow = () => { const tr = document.createElement("tr"); tr.className = "empty"; tr.innerHTML = '<td colspan="5">No record matches. Try fewer words, or another type, culture or trust level.</td>'; return tr; };
const setPad = (body, h) => { body.hidden = h <= 0; body.rows[0].cells[0].style.height = h + "px"; };
function placeRows() {
  if (!order.length) return;
  // The frame shrinks while it is empty, so count on at least its greatest height.
  const view = Math.max(tablewrap.clientHeight, Math.min(560, innerHeight * .7)), top = tablewrap.scrollTop;
  const sum = (a, b) => { let h = 0; for (let k = a; k < b; k++) h += heights[k]; return h; };
  // Rows from one view above to one view below; nothing to do while half a view is left on each side.
  const find = y => { let k = 0, h = headH; while (k < order.length && h + heights[k] <= y) h += heights[k++]; return k; };
  if (rowEls.size && (from === 0 || from <= find(top - view / 2)) && (to === order.length || to > find(top + view * 1.5))) return;
  const atEnd = top > 0 && top + tablewrap.clientHeight >= tablewrap.scrollHeight - 2;
  const a = find(top - view), b = Math.min(order.length, find(top + view * 2) + 1), first = find(top), before = sum(a, first);
  const next = new Map(); for (let k = a; k < b; k++) next.set(k, rowEls.get(k) || rowOf(order[k]));
  rowEls.forEach((tr, k) => { if (!next.has(k)) tr.remove(); });
  let at = rows.firstElementChild;
  next.forEach(tr => { if (tr === at) at = at.nextElementSibling; else rows.insertBefore(tr, at); });
  rowEls = next; from = a; to = b;
  // The last row drawn has no rule below it, so its height counts only at the true end.
  next.forEach((tr, k) => { if (k < b - 1 || b === order.length) heights[k] = tr.getBoundingClientRect().height; });
  const above = sum(0, a);
  setPad(padTop, above); setPad(padBottom, sum(b, order.length));
  // At the end of the register, stay at the end.
  if (atEnd && b === order.length) { tablewrap.scrollTop = tablewrap.scrollHeight; return; }
  // Rows just measured above the view may differ from the estimate: keep the view on the same row.
  const shift = sum(a, first) - before;
  if (Math.abs(shift) >= 1) tablewrap.scrollTop = top + shift;
}
function resetRows() {
  fitColumns();
  rows.replaceChildren(); rowEls = new Map(); from = to = 0;
  setPad(padTop, 0); setPad(padBottom, 0);
  if (!order.length) rows.append(noRow());
  headH = table.tHead.offsetHeight;
  placeRows();
}
function drawRows() {
  order = EVENTS.map((e, i) => i).filter(i => { const e = EVENTS[i]; return !((e.computed && !words.length) || !shows(e) || RANK[e.grade] > trust || !matches(i)); })
    .sort((p, q) => sortDir * (SORTS[sortKey](EVENTS[p], EVENTS[q]) || (sortKey === "year" ? 0 : sortDir * (EVENTS[p].year - EVENTS[q].year))));
  resetRows();
  const extra = order.filter(i => EVENTS[i].computed).length, shown = order.length - extra;
  const tally = (n, what) => `${n.toLocaleString("en")} ${what}${n === 1 ? "" : "s"}`;
  found.textContent = !words.length ? "" : (shown || !extra ? tally(shown, "record") + (extra ? " and " : "") : "") + (extra ? tally(extra, "unrecorded event") : "") + (order.length === 1 ? " matches" : " match");
}
tablewrap.addEventListener("scroll", placeRows, {passive: true});
// New widths, or the web fonts arriving, change the columns and the heights: lay out again at the same row.
function refit() {
  const share = tablewrap.scrollTop / Math.max(1, tablewrap.scrollHeight - tablewrap.clientHeight);
  resetRows();
  if (share) { tablewrap.scrollTop = share * (tablewrap.scrollHeight - tablewrap.clientHeight); placeRows(); }
}
const fb = document.getElementById("types");
[["", "All"], ...Object.entries(TYPES)].forEach(([t, label]) => {
  const n = EVENTS.filter(e => !e.computed && ofType(e, t ? new Set([t]) : null)).length;
  const b = document.createElement("button");
  b.type = "button"; b.innerHTML = (t ? icon(t) : "") + `${label} <span>${n.toLocaleString("en")}</span>`;
  b.setAttribute("aria-pressed", t ? "false" : "true");
  b.dataset.t = t;
  if (t) b.title = "Shift+click to select more than one type";
  b.addEventListener("mousedown", ev => { if (ev.shiftKey) ev.preventDefault(); });  // no text selection
  b.addEventListener("click", ev => {
    if (!t) return setTypes([]);
    if (!ev.shiftKey) return setTypes(filter?.size === 1 && filter.has(t) ? [] : [t]);
    const types = new Set(filter); types.delete(t) || types.add(t); setTypes(types);
  });
  fb.append(b);
});
let drawCent = () => {};  // set below, with the chart of records by century
// The choice of types drives the timeline, the register and the chart by century. No type, or every type, means no filter.
function setTypes(types) {
  const chosen = new Set(types);
  filter = chosen.size && chosen.size < Object.keys(TYPES).length ? chosen : null;
  fb.querySelectorAll("button").forEach(x => x.setAttribute("aria-pressed", x.dataset.t ? !!filter?.has(x.dataset.t) : !filter));
  markMatches();
  refresh();
  drawRows();
  drawCent();
}
// The cultures chosen in the lanes' lists drive the same three. The filter bar names each, and clears one or all.
function setCultures(chosen) {
  const set = new Set(chosen);
  cultures = set.size ? set : null;
  const row = document.getElementById("culturerow"), strip = row.querySelector(".strip");
  row.hidden = !cultures;
  const button = (html, label, then) => { const b = document.createElement("button"); b.type = "button"; b.innerHTML = html; if (label) { b.setAttribute("aria-label", label); b.setAttribute("aria-pressed", "true"); } b.addEventListener("click", then); return b; };
  // A region with all its cultures chosen is named once, in their place.
  const chip = (key, name, cs) => button(`${region(key)}${name} \u00d7`, `Stop showing ${name}`, () => setCultures([...cultures].filter(x => !cs.includes(x))));
  const whole = GROUPED.filter(allChosen), covered = new Set(whole.flatMap(g => g.cs));
  strip.replaceChildren(...cultures ? [button("All cultures", "", () => setCultures([])),
    // "(all)" tells the region of Europe from the records that name only "Europe".
    ...whole.map(g => chip(g.key, g.cs.length > 1 && g.cs.includes(g.name) ? `${g.name} (all)` : g.name, g.cs)),
    ...[...cultures].filter(c => !covered.has(c)).map(c => chip(kindOf(c), c, [c]))] : []);
  document.querySelectorAll(".lanes .lanelabel").forEach(d => d.classList.toggle("chosen", !!cultures && [...cultures].some(c => laneOf(c) === +d.dataset.li)));
  reach();
  relayOut();
  drawRows();
  drawCent();
}
// The same for a whole region.
function chooseRegion(g, shift) {
  const cs = recorded(g);
  if (!shift) return setCultures(allChosen(g) && cultures.size === cs.length ? [] : cs);
  const set = new Set(cultures), had = allChosen(g); cs.forEach(c => had ? set.delete(c) : set.add(c)); setCultures(set);
}
// As with the types: a click shows one culture, or all again if it was the only one; Shift+click adds or removes one.
function chooseCulture(c, shift) {
  if (!shift) return setCultures(cultures?.size === 1 && cultures.has(c) ? [] : [c]);
  const set = new Set(cultures); set.delete(c) || set.add(c); setCultures(set);
}
// The trust level hides every record graded below it, on the timeline, in the register and in the chart by century.
function setTrust(level) {
  trust = level;
  document.querySelectorAll("#trust button").forEach(b => b.setAttribute("aria-pressed", +b.dataset.g === level));
  chart.querySelectorAll(".ev[data-i]").forEach(g => { const e = EVENTS[+g.dataset.i]; g.classList.toggle("below", isBelow(e)); });
  chart.querySelectorAll(".join").forEach(j => j.classList.toggle("below", RANK[EVENTS[+j.dataset.i].grade] > level));
  reach();
  cultures ? relayOut() : refresh();
  drawRows();
  drawCent();
}
document.querySelectorAll("#trust button").forEach(b => b.addEventListener("click", () => setTrust(+b.dataset.g)));
drawRows();
{
  let w = tablewrap.clientWidth;
  new ResizeObserver(() => { if (tablewrap.clientWidth !== w) { w = tablewrap.clientWidth; refit(); } else placeRows(); }).observe(tablewrap);
  document.fonts.addEventListener("loadingdone", () => { wide = null; refit(); });
}
// The register's drawn scrollbar: the thumb follows the scroll position; dragging it scrolls,
// and a press on the channel pages up or down.
{
  const wrap = document.getElementById("tablewrap"), bar = document.getElementById("vbar"), thumb = bar.firstElementChild;
  let grab = null;
  const place = () => {
    const H = bar.clientHeight, ratio = wrap.clientHeight / wrap.scrollHeight;
    bar.hidden = ratio >= 1; if (ratio >= 1) return;
    const th = Math.max(40, H * ratio), room = H - th;
    thumb.style.height = th + "px";
    thumb.style.transform = `translateY(${room * wrap.scrollTop / (wrap.scrollHeight - wrap.clientHeight)}px)`;
  };
  const toScroll = dy => dy * (wrap.scrollHeight - wrap.clientHeight) / (bar.clientHeight - thumb.offsetHeight);
  thumb.addEventListener("pointerdown", ev => { ev.stopPropagation(); ev.preventDefault();
    grab = {y: ev.clientY, top: wrap.scrollTop}; bar.classList.add("drag"); thumb.setPointerCapture(ev.pointerId); });
  thumb.addEventListener("pointermove", ev => { if (grab) wrap.scrollTop = grab.top + toScroll(ev.clientY - grab.y); });
  const drop = () => { grab = null; bar.classList.remove("drag"); };
  thumb.addEventListener("pointerup", drop); thumb.addEventListener("pointercancel", drop);
  bar.addEventListener("mousedown", ev => ev.preventDefault());  // no text selection from a press on the bar
  bar.addEventListener("pointerdown", ev => { const r = thumb.getBoundingClientRect();
    wrap.scrollBy({top: (ev.clientY < r.top ? -1 : 1) * wrap.clientHeight * .9, behavior: "smooth"}); });
  wrap.addEventListener("scroll", place, {passive: true});
  new ResizeObserver(place).observe(wrap); new ResizeObserver(place).observe(wrap.firstElementChild);
  place();
}
const leadI = EVENTS.findIndex(e => e.status === "lead");
select(leadI < 0 ? 0 : leadI, true);
document.getElementById("plate").addEventListener("click", () => {
  const i = EVENTS.findIndex(e => !e.computed && e.year === 1604 && e.type === "supernova");
  if (i >= 0) { select(i, false); detail.scrollIntoView({block: "nearest", behavior: matchMedia("(prefers-reduced-motion: reduce)").matches ? "auto" : "smooth"}); }
});
document.getElementById("scroll").scrollLeft = Math.max(0, xOf(-250) - 40);
addEventListener("claude:export", e => e.detail.setRows("#rows", EVENTS.filter(v => !v.computed).map(v => ({Year: v.year_label, When: v.when, Type: v.type_label, Event: v.title, "Common name": v.name, "Recorded in": v.cultures.join("; "), Trust: v.grade, Detail: v.detail, Sources: v.cites.map(c => c.url ? `${c.text} <${c.url}>` : c.text).join("; ")}))));

// Records per century that the filters leave, stacked by region; centuries without any are left out. The stack order keeps neighbouring colors apart.
{
  const KINDS = ["japan", "china", "korea", "rome", "americas", "meso", "oceania"].map(k => [k, REGIONS[k]]);
  const cent = y => y < 0 ? -(Math.floor((-y - 1) / 100) + 1) : Math.floor((y - 1) / 100) + 1;
  const name = c => { const n = Math.abs(c), s = n % 100 > 10 && n % 100 < 14 ? "th" : ["th", "st", "nd", "rd"][n % 10] || "th"; return `${n}${s} century ${c < 0 ? "BCE" : "CE"}`; };
  const span = c => c < 0 ? `${-c * 100}–${-c * 100 - 99} BCE` : `${c * 100 - 99}–${c * 100} CE`;
  const count = () => {
    const by = new Map();
    EVENTS.forEach(e => {
      if (e.computed || isBelow(e) || !shows(e)) return;
      const c = cent(e.year);
      if (!by.has(c)) by.set(c, {c, n: Object.fromEntries(KINDS.map(([k]) => [k, 0])), events: 0, total: 0});
      const d = by.get(c); d.events++;
      new Set(e.cultures.map(kindOf)).forEach(k => { d.n[k]++; d.total++; });
    });
    return [...by.values()].sort((a, b) => a.c - b.c);
  };
  let data = [];
  document.getElementById("centkey").innerHTML = KINDS.slice().reverse().map(([k, l]) => `<li><span class="sw" style="background:var(--c-${k})"></span>${region(k)}${l}</li>`).join("");
  const tb = KINDS.slice().reverse();
  const fillTable = () => document.getElementById("centtable").innerHTML = `<table><thead><tr><th>Century</th>${tb.map(([, l]) => `<th>${l}</th>`).join("")}<th>Records</th></tr></thead><tbody>${data.map(d => `<tr><td>${name(d.c)}</td>${tb.map(([k]) => `<td>${d.n[k] || "–"}</td>`).join("")}<td>${d.events}</td></tr>`).join("")}</tbody></table>`;
  const svg = document.getElementById("cent"), tip = document.createElement("div");
  tip.className = "lanetip centtip"; tip.hidden = true; document.body.append(tip);
  let on = null;
  const draw = () => {
    svg.replaceChildren();
    const max = Math.max(1, ...data.map(d => d.total)), step = [1, 2, 5, 10, 20, 50, 100, 200, 500].find(s => max / s <= 8) || 1000, top = Math.ceil(max / step) * step;
    const W = svg.clientWidth, H = 340, L = 42, R = 6, T = 10, B = 54, ph = H - T - B, band = (W - L - R) / data.length, bw = Math.min(60, (band + Math.min(24, band * .66)) / 2);
    svg.setAttribute("viewBox", `0 0 ${W} ${H}`);
    if (!data.length) { svg.append(el("text", {x: W / 2, y: H / 2, "text-anchor": "middle"}, "No records match these filters.")); return; }
    const y = v => T + ph - v / top * ph, nth = Math.ceil(18 / band);  // on a narrow screen, label every nth century
    for (let v = 0; v <= top; v += step) {
      if (v) svg.append(el("line", {class: "grid", x1: L, x2: W - R, y1: y(v), y2: y(v)}));
      svg.append(el("text", {x: L - 8, y: y(v) + 4, "text-anchor": "end"}, v));
    }
    data.forEach((d, i) => {
      const cx = L + band * (i + .5), g = el("g", {class: "col"});
      g.append(el("rect", {class: "hit", x: L + band * i, y: T, width: band, height: ph}));
      // A column of a few records would be too thin to see: it gets 4 pixels, and no lines between its parts.
      const tall = d.total / top * ph, low = tall < 8, grow = Math.max(1, 4 / tall);
      let base = 0; const segs = KINDS.filter(([k]) => d.n[k]);
      segs.forEach(([k], j) => {
        const v = d.n[k], y0 = y(base * grow), y1 = y((base + v) * grow), last = j === segs.length - 1, h = y0 - y1, r = last ? Math.min(4, h, bw / 2) : 0;
        const x = cx - bw / 2;
        const path = `M${x},${y0}V${y1 + r}${r ? `Q${x},${y1} ${x + r},${y1}` : ""}H${x + bw - r}${r ? `Q${x + bw},${y1} ${x + bw},${y1 + r}` : ""}V${y0}Z`;
        const p = el("path", {class: "seg", d: path}); p.style.fill = `var(--c-${k})`; if (low) p.style.stroke = "none"; g.append(p); base += v;
      });
      svg.append(g);
      if (i % nth === 0) svg.append(el("text", {x: cx, y: T + ph + 18, "text-anchor": "middle"}, Math.abs(d.c)));
      g.addEventListener("mouseenter", ev => show(g, d)); g.addEventListener("mouseleave", hide);
      g.addEventListener("click", ev => { ev.stopPropagation(); on === g ? hide() : show(g, d); });
    });
    svg.append(el("line", {class: "base", x1: L, x2: W - R, y1: T + ph, y2: T + ph}));
    // Slashes across the axis where centuries are left out; there is no century 0.
    data.forEach((d, i) => {
      if (!i || d.c - data[i - 1].c === (d.c > 0 && data[i - 1].c < 0 ? 2 : 1)) return;
      const x = L + band * i, b = T + ph;
      svg.append(el("path", {class: "gap", d: `M${x - 4},${b + 5}l4,-10M${x},${b + 5}l4,-10`}));
    });
    const nB = data.filter(d => d.c < 0).length, mid = L + band * nB;
    [["BCE", L, mid], ["CE", mid, W - R]].forEach(([era, x0, x1]) => {
      if (x1 - x0 > 1) svg.append(el("text", {class: "era", x: (x0 + x1) / 2, y: H - 8, "text-anchor": "middle"}, x1 - x0 > 140 ? `Centuries ${era}` : era));
    });
    if (nB && nB < data.length) svg.append(el("line", {class: "grid", x1: mid, x2: mid, y1: T, y2: H - 22}));
  };
  const show = (g, d) => {
    if (on) on.classList.remove("on"); on = g; g.classList.add("on");
    tip.innerHTML = `<div class="tiphead">${name(d.c)}</div><ul style="columns:1">${KINDS.slice().reverse().filter(([k]) => d.n[k]).map(([k, l]) => `<li>${region(k)}<span>${l}</span><i>${d.n[k].toLocaleString("en")}</i></li>`).join("")}</ul><p>${d.events.toLocaleString("en")} ${d.events === 1 ? "record" : "records"}, ${span(d.c)}</p>`;
    tip.hidden = false;
    const r = g.getBoundingClientRect(), t = tip.getBoundingClientRect();
    const left = r.right + 12 + t.width < innerWidth - 8 ? r.right + 12 : r.left - t.width - 12;
    tip.style.left = Math.max(8, left) + "px";
    tip.style.top = Math.max(8, Math.min(innerHeight - t.height - 8, r.top + r.height / 2 - t.height / 2)) + "px";
  };
  const hide = () => { if (on) on.classList.remove("on"); on = null; tip.hidden = true; };
  addEventListener("scroll", hide, {passive: true}); document.addEventListener("click", hide);
  drawCent = () => { hide(); data = count(); fillTable(); draw(); };
  drawCent(); new ResizeObserver(() => { hide(); draw(); }).observe(svg);
}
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
    (r"Knox, An Historical Relation of the Island Ceylon \(1681\), part 2, chapter 7", "https://www.gutenberg.org/ebooks/14346"),
    (r"our calculation \(band_1864_hobart\.py\)", "https://github.com/guillochon/guest-stars/blob/main/research/band_1864_hobart.py"),
    (r"our calculation \(comet_1664_kandy\.py\)", "https://github.com/guillochon/guest-stars/blob/main/research/comet_1664_kandy.py"),
    (r"Carli, A voyage to Congo, in Churchill 1 \(1732\)", "https://archive.org/details/cihm_33297"),
    (r"White, Journal of a voyage to New South Wales \(1790\), 5 September 1788", "https://archive.org/details/b28408160"),
    (r"Hunter, An historical journal \(1793\), chapter 2", "https://archive.org/details/bim_eighteenth-century_an-historical-journal-of_hunter-john_1794"),
    (r"Annales maritimes et coloniales 61 \(1836\), p\. 671", "https://archive.org/details/annalesmaritimes61pariuoft"),
    (r"Bougainville, Voyage autour du monde 1 \(1772\), p\. 91", "https://archive.org/details/voyageautourdumo01boug_0"),
    (r"Bougainville, Voyage autour du monde 2 \(1772\), pp\. 106-107", "https://archive.org/details/voyageautourdumo02boug_0"),
    (r"Monthly Weather Review 25, May 1897", "https://archive.org/details/sim_monthly-weather-review_1897-05_25_5"),
    (r"Journal of Columbus \(Markham 1893\), pp\. 23-24", "https://archive.org/details/journalofchristo00colurich"),
    (r"Commentaries of Afonso Dalboquerque 4 \(Birch 1884\), pp\. \d+-\d+", "https://archive.org/details/commentariesgre00bircgoog"),
    (r"Alvares, Embassy to Abyssinia \(Stanley 1881\), pp\. 391-392", "https://archive.org/details/narrativeofportu00alvarich"),
    (r"Amherst & Thomson 1901, vol\. 1, pp\. [\d, -]+", "https://archive.org/details/discoverysolomo01thomgoog"),
    (r"Amherst & Thomson 1901, vol\. 2, p\. 196", "https://archive.org/details/discoverysolomo00thomgoog"),
    (r"our calculation \(star_at_noon_1568\.py\)", "https://github.com/guillochon/guest-stars/blob/main/research/star_at_noon_1568.py"),
    (r"Cieza de León, War of Chupas \(Markham 1918\), pp\. 109-110", "https://archive.org/details/warofchupas00ciezrich"),
    (r"Munk, Navigatio septentrionalis \(Gosch 1897\), pp\. 33, 38", "https://archive.org/details/bub_gb_P9WswGnCBYcC"),
    (r"Nautical Magazine 1854, p\. 668", "https://archive.org/details/the-nautical-magazine-1854"),
    (r"Barros, Da Asia 1\.5\.2, pp\. 302-303", "https://archive.org/details/A209001"),
    (r"Barros, Da Asia 2\.8\.2, pp\. 283-285", "https://archive.org/details/A209004"),
    (r"Castanheda 1833, vol\. 1, pp\. [\d-]+", "https://archive.org/details/historiadodesco09castgoog"),
    (r"Couto, Da Asia 4\.5\.5, pp\. 356-360", "https://archive.org/details/daasiadejoodeb41barr"),
    (r"Couto, Da Asia 5\.3\.7, pp\. 265-266", "https://archive.org/details/daasiadediogodec01cout"),
    (r"Couto, Da Asia 6\.10\.20, p\. 543", "https://archive.org/details/A209015"),
    (r"Couto, Da Asia 10\.2\.10, p\. 216", "https://archive.org/details/daasiadejoodeb10barr"),
    (r"Cartas de Affonso de Albuquerque 1 \(1884\), pp\. [\d-]+", "https://archive.org/details/cartasdeaffonso00albugoog"),
    (r"Correia, Lendas da India 4, p\. 197", "https://archive.org/details/p1lendasdaindiapub04corruoft"),
    (r"our calculation \(comets_portuguese_fleets\.py\)", "https://github.com/guillochon/guest-stars/blob/main/research/comets_portuguese_fleets.py"),
    (r"Las Casas, Historia de las Indias 2\.68, p\. 370", "https://archive.org/details/historiadelasind02casa"),
    (r"Harriot, A briefe and true report \(1588\)", "https://www.gutenberg.org/ebooks/4247"),
    (r"Trigault in Purchas, Hakluytus Posthumus 10, p\. 76", "https://archive.org/details/hakluytusposthum10purc"),
    (r"Faria e Sousa, Asia Portuguesa 3 \(1675\)", "https://archive.org/details/bub_gb_4OObbOjIgEgC"),
    (r"Calendar of State Papers, East Indies 1617-1621, no\. 584, p\. 244", "https://archive.org/details/calendarofstatep0000wnoe"),
    (r"Oviedo, Historia general 46\.14, p\. 205", "https://archive.org/details/gri_33125000607479"),
    (r"Archivo dos Açores 9, p\. 211", "https://archive.org/details/archivodosaore09pont/page/n211"),
    (r"Archivo dos Açores 5, pp\. 4\d\d-4\d\d", "https://archive.org/details/archivodosaore05pont"),
    (r"Resende, Miscellanea \(1902\), pp\. 232-233", "https://archive.org/details/chronicadeelreid00rese"),
    (r"Log of the Edward Quesnel, .*", "https://archive.org/details/edwardquesnelshi00edwa"),
    (r"Log of the Japan, .*", "https://archive.org/details/japanshipoflondo00japa"),
    (r"Log of the William Thompson, .*", "https://archive.org/details/logbookofwilliam1842will"),
    (r"Log of the Charles, .*", "https://archive.org/details/logbookofcharles1841char"),
    (r"Log of the Hibernia, .*", "https://archive.org/details/hiberniashipouto00hibe"),
    (r"Log of the Cortes, .*", "https://archive.org/details/cortesshipofnewb00cort"),
    (r"Log of the Elizabeth, .*", "https://archive.org/details/elizabethbarkoff00eliz"),
    (r"Log of the Bartholomew Gosnold, .*", "https://archive.org/details/bartholomewgosno00bart_0"),
    (r"Log of the Roman, .*", "https://archive.org/details/nbw-1378"),
    (r"Stafford, Memoir of the voyage of the Laurens.*", "https://archive.org/details/kwm-587"),
    (r"Log of USS Essex, 18 June 1882|Log of USS Essex, (30 September|16 October) 1882", "https://archive.org/details/mhm_maritimeheritagemn_1112"),
    (r"Log of USS Essex, .* 1886", "https://archive.org/details/mhm_maritimeheritagemn_21"),
    (r"Log of USS Essex, .* 1887", "https://archive.org/details/File22_201804"),
    (r"Log of USS Essex, .* 1895", "https://archive.org/details/36final"),
    (r"Log of USS Essex, .* 1900", "https://archive.org/details/46-final-ia"),
    (r"Log of USS Essex, 20 February 1882", "https://archive.org/details/mhm_maritimeheritagemn_89"),
    (r"Log of USS Essex, .* 1883", "https://archive.org/details/mhm_maritimeheritagemn_1516"),
    (r"Journal of the Bombay Branch of the Royal Asiatic Society, 1852.*", "https://archive.org/details/journalbombaybr01bombgoog"),
    (r"our calculation \(comets_whaling_logs\.py\)", "https://github.com/guillochon/guest-stars/blob/main/research/comets_whaling_logs.py"),
    (r"our calculation \(comets_uss_essex\.py\)", "https://github.com/guillochon/guest-stars/blob/main/research/comets_uss_essex.py"),
    (r"our calculation \(meteors_1845_tristan\.py\)", "https://github.com/guillochon/guest-stars/blob/main/research/meteors_1845_tristan.py"),
    (r"Kohlmeister and Kmoch 1814, p\. 79", "https://archive.org/details/journalofvoyagef00kohl"),
    (r"Swan 1826, vol\. 2, p\. 266", "https://archive.org/details/journalofvoyageu02swan"),
    (r"Hood 1843, p\. 17", "https://archive.org/details/australiaandeas00hoodgoog"),
    (r"Scoresby 1859, pp\. 298-299", "https://archive.org/details/journalavoyaget00smitgoog"),
    (r"Maurer, Aus dem Archiv der Deutschen Seewarte 24 \(1901\), no\. 3, p\. 33", "https://archive.org/details/aus-dem-archiv-der-deutschen-seewarte-xxii-xxv-1899-1902/page/n600"),
    (r"Annalen der Hydrographie 29 \(1901\), .*", "https://archive.org/details/annalen-der-hydrographie-und-maritimen-m/page/n103"),
    (r"Annalen der Hydrographie 24 \(1896\), .*", "https://archive.org/details/bub_gb_urwOAQAAIAAJ/page/n341"),
    (r"Annalen der Hydrographie 27 \(1899\), pp\. 520-521", "https://archive.org/details/bub_gb_6LQOAQAAIAAJ/page/n565"),
    (r"Annalen der Hydrographie 27 \(1899\), p\. 617", "https://archive.org/details/bub_gb_6LQOAQAAIAAJ/page/n686"),
    (r"Annalen der Hydrographie 5 \(1877\), .*", "https://archive.org/details/annalenderhydrog5187unse/page/n549"),
    (r"our calculation \(fireball_1896_east_africa\.py\)", "https://github.com/guillochon/guest-stars/blob/main/research/fireball_1896_east_africa.py"),
    (r"Journals of Thomas Addison, .*", "https://archive.org/details/publicationsnav04britgoog/page/n393"),
    (r"Ross 1819, .*", "https://archive.org/details/voyageofdiscover02ross/page/n470"),
    (r"Rich 1836, vol\. 1, .*", "https://archive.org/details/narrativeofresi01rich/page/n55"),
    (r"Parry, Journal of a Third Voyage .*", "https://archive.org/details/cihm_37427/page/n53"),
    (r"Webster 1834, vol\. 1, .*", "https://archive.org/details/narrativeavoyag00websgoog/page/n360"),
    (r"Henry, Notes of a Twelve Years.*", "https://archive.org/details/notesoftwelveyea00henrrich"),
    (r"Hooper 1853, p\. .*", "https://archive.org/details/bp_67192/page/n424"),
    (r"Jones 1856, p\. .*", "https://archive.org/details/b29353099_0003/page/n75"),
    (r"Nares & Feilden 1878, .*", "https://archive.org/details/b21356932/page/n113"),
    (r"our calculation \(showers_over_warships\.py\)", "https://github.com/guillochon/guest-stars/blob/main/research/showers_over_warships.py"),
    (r"our calculation \(geminids_1824_parry\.py\)", "https://github.com/guillochon/guest-stars/blob/main/research/geminids_1824_parry.py"),
    (r"Parkinson 1773, p\. 5", "https://archive.org/details/bim_eighteenth-century_a-journal-of-a-voyage-to_parkinson-sydney_1773_0/page/n53"),
    (r"Osborn 1859, pp\. 103-104", "https://archive.org/details/cu31924023219573/page/n118"),
    (r"British Association Report for 1848, pp?\. .+", "https://archive.org/details/reportofbritisha48brit/page/n48"),
    (r"British Association Report for 1850, pp?\. .+", "https://archive.org/details/reportofbritisha50brit/page/n160"),
    (r"British Association Report for 1861, pp?\. .+", "https://archive.org/details/reportofbritisha62brit/page/n101"),
    (r"British Association Report for 1865, pp?\. .+", "https://archive.org/details/reportofbritisha66brit/page/n194"),
    (r"British Association Report for 1866, pp?\. .+", "https://archive.org/details/reportofbritisha67brit/page/n212"),
    (r"British Association Report for 1867, pp?\. .+", "https://archive.org/details/reportofbritisha68brit/page/n469"),
    (r"British Association Report for 1869, pp?\. .+", "https://archive.org/details/reportofbritisha70brit/page/n406"),
    (r"British Association Report for 1870, pp?\. .+", "https://archive.org/details/reportofbritisha71brit/page/n218"),
    (r"British Association Report for 1873, pp?\. .+", "https://archive.org/details/reportofbritisha74brit/page/n473"),
    (r"Buist 1850, pp?\. .+", "https://archive.org/details/transactionsbom04socigoog/page/n339"),
    (r"Asiatic Journal 27 \(1829\), p\. 231", "https://archive.org/details/s2id11852920/page/n234"),
    (r"our calculation \(fireball_1849_deccan\.py\)", "https://github.com/guillochon/guest-stars/blob/main/research/fireball_1849_deccan.py"),
    (r"Asiatic Journal 12 \(1821\), p\. 48[78]", "https://archive.org/details/asiaticjournala29unkngoog/page/n495"),
    (r"Asiatic Journal 1 \(1816\), p\. 274", "https://archive.org/details/asiaticjournala20unkngoog/page/n282"),
    (r"Asiatic Journal 18 \(1824\), pp\. 144, 267", "https://archive.org/details/asiaticjournala53unkngoog/page/n152"),
    (r"Asiatic Journal 21 \(1826\), pp\. 522, 763", "https://archive.org/details/asiaticjournala35unkngoog/page/n762"),
    (r"Asiatic Journal 24 \(1827\), p\. 540", "https://archive.org/details/asiaticjournala06unkngoog/page/n546"),
    (r"Madras Journal of Literature and Science 13 \(1844\), pp?\. 16[45].*", "https://archive.org/details/madrasjournalofl1318madr/page/n465"),
    (r"Transactions of the Bombay Geographical Society 2 \(1839\), p\. 98", "https://archive.org/details/s4id11857580/page/n167"),
    (r"Transactions of the Bombay Geographical Society 14 \(1859\), p\. lxxi", "https://archive.org/details/transactionsbom00unkngoog/page/n77"),
    (r"Transactions of the Bombay Geographical Society 16 \(1863\), p\. xix", "https://archive.org/details/transactionsbom12socigoog/page/n22"),
    (r"Transactions of the Bombay Geographical Society 16 \(1863\), p\. 36", "https://archive.org/details/transactionsbom12socigoog/page/n109"),
    (r"our calculation \(comet_1820_canton\.py\)", "https://github.com/guillochon/guest-stars/blob/main/research/comet_1820_canton.py"),
    (r"Monthly Weather Review 26, December 1898, p\. 569", "https://archive.org/details/sim_monthly-weather-review_1898-12_26_12/page/n42"),
    (r"Monthly Weather Review 14, December 1886, p\. 356", "https://archive.org/details/sim_monthly-weather-review_1886-12_14_12/page/n23"),
    (r"Chinese Repository 16 \(1847\), p\. 18", "https://archive.org/details/chinesereposito06willgoog/page/n32"),
    (r"Chinese Repository 11 \(1842\), p\. 131", "https://archive.org/details/chinesereposito03unkngoog/page/n149"),
    (r"Chinese Repository 15 \(1846\), pp\. 477-479", "https://archive.org/details/chinesereposito13unkngoog/page/n495"),
    (r"Chinese Repository 15 \(1846\), p\. 280", "https://archive.org/details/chinesereposito13unkngoog/page/n298"),
    (r"Calcutta Journal of Natural History 4 \(1844\), pp\. 128-129", "https://archive.org/details/in.ernet.dli.2015.30766/page/n148"),
    (r"Missionary Herald 40 \(1844\), pp\. 44-45", "https://archive.org/details/missionaryherald0040unse_h6l3/page/n57"),
    (r"Missionary Herald 78 \(1882\), p\. 409", "https://archive.org/details/missionaryherald0078unse/page/n422"),
    (r"Andrews 1880, pp\. 109-110", "https://archive.org/details/daringvoyageacro00andr/page/n120"),
    (r"Helena Weekly Herald, 9 January 1873, p\. 5", "https://www.loc.gov/resource/sn84036143/1873-01-09/ed-1/?sp=5"),
    (r"New York Herald, 12 September 1859, p\. 1", "https://www.loc.gov/resource/sn83030313/1859-09-12/ed-1/?sp=1"),
    (r"Weekly National Intelligencer, 5 June 1852, p\. 1", "https://www.loc.gov/resource/sn83045784/1852-06-05/ed-1/?sp=1"),
    (r"Waterbury Evening Democrat, 13 April 1889, p\. 1", "https://www.loc.gov/resource/sn94053256/1889-04-13/ed-1/?sp=1"),
    (r"Freeland Tribune, 26 April 1894, p\. 2", "https://www.loc.gov/resource/sn87080287/1894-04-26/ed-1/?sp=2"),
    (r"Portland Daily Press, 26 February 1894, p\. 2", "https://www.loc.gov/resource/sn83016025/1894-02-26/ed-1/?sp=2"),
    (r"Prince George's Enquirer, 8 March 1895, p\. 4", "https://www.loc.gov/resource/sn89060124/1895-03-08/ed-1/?sp=4"),
    (r"Philipsburg Mail, 29 December 1899, p\. 3", "https://www.loc.gov/resource/sn83025320/1899-12-29/ed-1/?sp=3"),
    (r"Maysville Evening Bulletin, 26 December 1899, p\. 1", "https://www.loc.gov/resource/sn87060190/1899-12-26/ed-1/?sp=1"),
    (r"Missionary Herald 23 \(1827\), p\. 43", "https://archive.org/details/sim_missionary-herald_1827-02_23_2/page/n10"),
    (r"American Journal of Science 49 \(1845\), pp\. 407-408", "https://archive.org/details/americanjournalo491845newh/page/n424"),
    (r"Journal of the Asiatic Society of Bengal 30 \(1861\), pp\. 405, 410", "https://archive.org/details/journalofasiati3010asia_2/page/n107"),
    (r"Journal of the Asiatic Society of Bengal 14 \(1845\), pp\. xxiv-xxviii", "https://archive.org/details/journalofasiati1415asia_0/page/n113"),
    (r"Journal of the Asiatic Society of Bengal 14 \(1845\), pp\. 612-613", "https://archive.org/details/journalofasiati1416asia_3/page/n93"),
    (r"Journal of the Asiatic Society of Bengal 4 \(1835\), p\. 713", "https://archive.org/details/in.ernet.dli.2015.283311/page/n838"),
    (r"Journal of the Asiatic Society of Bengal 8 \(1839\), pp\. 495-496", "https://archive.org/details/journalofasiatic890asia/page/n58"),
    (r"Journal of the Asiatic Society of Bengal 12 \(1843\), pp\. 907-908", "https://archive.org/details/journalofasiati1214asia_1/page/n88"),
    (r"Journal of the Asiatic Society of Bengal 20 \(1851\), pp\. 279-280", "https://archive.org/details/journalofasiatic2046asia/page/n74"),
    (r"Journal of the Asiatic Society of Bengal 29 \(1860\), pp\. 414-415", "https://archive.org/details/journalofasiati2910asia_4/page/n121"),
    (r"Missionary Register 1844, pp\. 34, 72-73, 93", "https://archive.org/details/1844CMSMissionaryRegister/page/n51"),
    (r"Greely 1886, vol\. 2, pp\. 8-9, 410-418", "https://archive.org/details/threeyearsofarct02gree/page/n29"),
    (r"Greely 1886, vol\. 1, pp\. 183-184", "https://archive.org/details/threeyearsofarct01gree/page/n242"),
    (r"Davis 1876, Polaris, pp\. 296-299", "https://archive.org/details/narrnorthpolar00davirich/page/n343"),
    (r"Koldewey 1874, p\. 367", "https://archive.org/details/germanarcticexpe00kold/page/n432"),
    (r"Nordenskiöld 1881, vol\. 2, pp\. 36-41", "https://archive.org/details/voyageofvegaroun21881nord/page/n66"),
    (r"De Long 1884, vol\. 1, p\. 210", "https://archive.org/details/voyageofjeannett01delo/page/n233"),
    (r"Nansen 1897, vol\. 1, p\. 257", "https://archive.org/details/farthestnorthbei01nansuoft/page/n328"),
    (r"Nansen 1897, vol\. 2, p\. 444", "https://archive.org/details/farthestnorthbei02nans/page/n479"),
    (r"Cook 1900, pp\. 211-214, 262", "https://archive.org/details/throughfirstan00cook/page/n317"),
    (r"Bernacchi 1901, pp\. 92, 129-131", "https://archive.org/details/tosouthpolarregi00bern/page/n149"),
    (r"Ross 1835, p\. 624", "https://archive.org/details/narrativeofsecon00ross_1/page/n719"),
    (r"Arctic Miscellanies 1852, pp\. 115, 251", "https://archive.org/details/arcticmiscellani00unse/page/n272"),
    (r"Miertsching 1855, p\. 67", "https://archive.org/details/cihm_41176/page/n79"),
    (r"Armstrong 1857, p\. 492", "https://archive.org/details/cihm_50179/page/n537"),
    (r"Kane 1856, vol\. 1, p\. 428", "https://archive.org/details/arcticexploratio01kaneuoft/page/n457"),
    (r"McClintock 1859, pp\. 60-61, 198", "https://archive.org/details/voyageoffoxinarc00mcli_1/page/n249"),
    (r"Hall 1865, p\. 467", "https://archive.org/details/cihm_47213/page/n487"),
    (r"Nourse 1879, pp\. 83-84", "https://archive.org/details/narrativeofsecon00hall/page/n172"),
    (r"Peary 1898, vol\. 1, p\. 163", "https://archive.org/details/northwardovergre01pearuoft/page/n244"),
    (r"Murray et al\. 1980", "https://doi.org/10.1093/mnras/190.4.733"),
    (r"our calculation \(quadrantids_arctic\.py\)", "https://github.com/guillochon/guest-stars/blob/main/research/quadrantids_arctic.py"),
    (r"Denning 1888, pp\. 110-112", "https://doi.org/10.1093/mnras/48.3.110"),
    (r"Wilkes 1851, pp?\. .*", "https://archive.org/details/meteorologywilke00wilkrich"),
    (r"Wilkes 1845, vol\. 2, .*", "https://archive.org/details/narrativeofunite02wilkuoft"),
    (r"Clark 1847, p\. 217", "https://archive.org/details/lightsandshadow01clargoog"),
    (r"Wrangel 1840, pp\. .*", "https://archive.org/details/narrativeofexped00wran"),
    (r"Bougainville 1837, vol\. 1, p\. 542", "https://archive.org/details/bub_gb_ETo_AAAAcAAJ"),
    (r"Beechey 1831, vol\. 1, pp\. .*", "https://archive.org/details/narrativevoyage1beec"),
    (r"Jukes 1847, vol\. 1, p\. 35", "https://archive.org/details/Narrativesurvey00Juke"),
    (r"Tyerman & Bennet 1831, vol\. 1, .*", "https://archive.org/details/b29330798_0001"),
    (r"New-York Daily Tribune, 16 June 1845", "https://www.loc.gov/resource/sn83030213/1845-06-16/ed-1/?sp=2"),
    (r"our calculation \(showers_wilkes\.py\)", "https://github.com/guillochon/guest-stars/blob/main/research/showers_wilkes.py"),
    (r"Parry 1821, pp\. 118-119, 134-136", "https://archive.org/details/journalofvoyagef00inparr"),
    (r"Graham 1824, pp\. 305-311", "https://archive.org/details/journalofresiden01call"),
    (r"Meyen 1834, vol\. 1, pp\. 208-209", "https://archive.org/details/reiseumdieerdea00meyegoog"),
    (r"Ross 1847, vol\. 2, pp\. 51-52", "https://archive.org/details/india.history.resource.40148"),
    (r"Journal of a Cruise in the Frigate United States \(Anderson 1937\), .*", "https://archive.org/details/journalofcruiset01unse"),
    (r"Habersham 1857, pp\. 14-15", "https://archive.org/details/mylastcruiseorwh01habe"),
    (r"A\. H\. Markham 1878, pp\. 200-201", "https://archive.org/details/cihm_29588"),
    (r"Stavorinus 1798, pp\. 82-83", "https://archive.org/details/voyageparlecapde00stav"),
    (r"Barrow 1806, p\. 24", "https://archive.org/details/in.ernet.dli.2015.506611"),
    (r"Owen 1833, vol\. 1, pp\. 198-199", "https://archive.org/details/narrativeofvoyag00owen"),
    (r"Voyage of H\.M\.S\. Blonde 1826, p\. 214", "https://archive.org/details/voyagehmsblonde00bloxgoog"),
    (r"Allen & Thomson 1848, vol\. [12], pp?\. .*", "https://archive.org/details/narrativeexpediiialle"),
    (r"Colvocoresses 1852, p\. 62", "https://archive.org/details/fouryearsingover00colvrich"),
    (r"Mundy 1848, vol\. 1, p\. 338", "https://archive.org/details/narrativeevents01broogoog"),
    (r"Belcher 1848, vol\. 2, p\. 230", "https://archive.org/details/in.ernet.dli.2015.281801"),
    (r"The Madisonian, 17 July 1843, p\. 4", "https://www.loc.gov/resource/sn82015015/1843-07-17/ed-1/?sp=4"),
    (r"Tucker, MNRAS 6, 3-4", "https://adsabs.harvard.edu/full/1843MNRAS...6....3."),
    (r"Burdwood, MNRAS 6, 22", "https://adsabs.harvard.edu/full/1844MNRAS...6R..22."),
    (r"Cowper, MNRAS 5, 296", "https://adsabs.harvard.edu/full/1843MNRAS...5..295."),
    (r"Main 1847, pp\. 36-53", "https://adsabs.harvard.edu/full/1847MmRAS..16...23M"),
    (r"Bethune, MNRAS 7, 35", "https://adsabs.harvard.edu/full/1846MNRAS...7...35B"),
    (r"Simms, MNRAS 7, 20", "https://adsabs.harvard.edu/full/1845MNRAS...7...20S"),
    (r"Officers of HMS Siren, MNRAS 19, 66", "https://adsabs.harvard.edu/full/1858MNRAS..19...66B"),
    (r"Callow, Trivett and Clarke, MNRAS 20, 49-51", "https://adsabs.harvard.edu/full/1859MNRAS..20...49."),
    (r"Mansell, MNRAS 22, 15-16", "https://adsabs.harvard.edu/full/1861MNRAS..22...15M"),
    (r"Chimmo, MNRAS 28, 54", "https://adsabs.harvard.edu/full/1868MNRAS..28...54C"),
    (r"Stuart, MNRAS 28, 54-55", "https://adsabs.harvard.edu/full/1868MNRAS..28...54S"),
    (r"Knevitt, MNRAS 33, 411", "https://adsabs.harvard.edu/full/1873MNRAS..33..411K"),
    (r"Anderson, MNRAS 35, 60", "https://adsabs.harvard.edu/full/1874MNRAS..35...60A"),
    (r"Barker, MNRAS 42, 266", "https://adsabs.harvard.edu/full/1882MNRAS..42..266B"),
    (r"Parson, MNRAS 42, 421", "https://adsabs.harvard.edu/full/1882MNRAS..42..421P"),
    (r"Reed, MNRAS 43, 57", "https://adsabs.harvard.edu/full/1882MNRAS..43...57R"),
    (r"Parson, MNRAS 43, 87", "https://adsabs.harvard.edu/full/1883MNRAS..43...87P"),
    (r"Barker, MNRAS 43, 88-89", "https://adsabs.harvard.edu/full/1883MNRAS..43...88B"),
    (r"Parry, MNRAS 43, 58", "https://adsabs.harvard.edu/full/1882MNRAS..43...58P"),
    (r"Rosseter, MNRAS 44, 255", "https://adsabs.harvard.edu/full/1884MNRAS..44..255R"),
    (r"Nursing Row, MNRAS 44, 255", "https://adsabs.harvard.edu/full/1884MNRAS..44..255R"),
    (r"Morris, MNRAS 44, 256", "https://adsabs.harvard.edu/full/1884MNRAS..44..256M"),
    (r"Barker, MNRAS 44, 372", "https://adsabs.harvard.edu/full/1884MNRAS..44R.372B"),
    (r"Parson, MNRAS 44, 373", "https://adsabs.harvard.edu/full/1884MNRAS..44..373P"),
    (r"Thomson, MNRAS 44, 374", "https://adsabs.harvard.edu/full/1884MNRAS..44R.374T"),
    (r"Holdich, MNRAS 44, 464", "https://adsabs.harvard.edu/full/1884MNRAS..44..464H"),
    (r"Randall, MNRAS 47, 117", "https://adsabs.harvard.edu/full/1887MNRAS..47..117R"),
    (r"Browne, MNRAS 47, 117", "https://adsabs.harvard.edu/full/1887MNRAS..47R.117B"),
    (r"Molony, MNRAS 47, 432", "https://adsabs.harvard.edu/full/1887MNRAS..47..432M"),
    (r"Clarke, MNRAS 48, 311", "https://adsabs.harvard.edu/full/1888MNRAS..48..311C"),
    (r"Belding, MNRAS 48, 349", "https://adsabs.harvard.edu/full/1888MNRAS..48..349B"),
    (r"Dart, MNRAS 48, 398", "https://adsabs.harvard.edu/full/1888MNRAS..48..398D"),
    (r"Parson, MNRAS 52, 572", "https://adsabs.harvard.edu/full/1892MNRAS..52..572P"),
    (r"Lourison, MNRAS 52, 607", "https://adsabs.harvard.edu/full/1892MNRAS..52..607L"),
    (r"our calculation \(comets_sextant\.py\)", "https://github.com/guillochon/guest-stars/blob/main/research/comets_sextant.py"),
    (r"Curley, MNRAS 10, 122", "https://adsabs.harvard.edu/full/1850MNRAS..10..122J"),
    (r"Horner, MNRAS 10, 192", "https://adsabs.harvard.edu/full/1850MNRAS..10..192J"),
    (r"Edwards 1854, p\. 375", "https://archive.org/details/jstor-111252"),
    (r"Vogel 1854, pp\. 374-375", "https://archive.org/details/jstor-111251"),
    (r"Masters, MNRAS 27, 202-204", "https://adsabs.harvard.edu/full/1867MNRAS..27..202M"),
    (r"Duone, MNRAS 27, 200", "https://adsabs.harvard.edu/full/1867MNRAS..27..200D"),
    (r"Barker, MNRAS 40, 364-365", "https://adsabs.harvard.edu/full/1880MNRAS..40..364B"),
    (r"our calculation \(aquariids_1879\.py\)", "https://github.com/guillochon/guest-stars/blob/main/research/aquariids_1879.py"),
    (r"Nature 21 \(1880\), p\. 515", "https://archive.org/details/sim_nature-uk_1880-04-01_21_544"),
    (r"Meldrum, Nature 6 \(1872\), pp\. 28-29", "https://archive.org/details/sim_nature-uk_1872-05-09_6_132"),
    (r"Dix, Nature 5 \(1872\), 11 April", "https://archive.org/details/sim_nature-uk_1872-04-11_5_128"),
    (r"Jones, Nature 8 \(1873\), 11 September", "https://archive.org/details/sim_nature-uk_1873-09-11_8_202"),
    (r"Meldrum, MNRAS 33, 131-132", "https://adsabs.harvard.edu/full/1873MNRAS..33..131M"),
    (r"British Association Report for 1868, pp?\. .+", "https://archive.org/details/reportofbritisha69brit/page/n500"),
    (r"Nature 12 \(1875\), p\. 88", "https://archive.org/details/sim_nature-uk_1875-06-03_12_292/page/n7"),
    (r"our calculation \(occultation_1875_peshawur\.py\)", "https://github.com/guillochon/guest-stars/blob/main/research/occultation_1875_peshawur.py"),
    (r"Maclear, Nature 17 \(1877\), pp\. 11-12", "https://archive.org/details/sim_nature-uk_1877-11-01_17_418"),
    (r"Wright, Nature 3 \(1871\), 2 March", "https://archive.org/details/sim_nature-uk_1871-03-02_3_70"),
    (r"Hansa 1889, p\. 39", "https://archive.org/details/bub_gb_C5kZAAAAYAAJ/page/n45"),
    (r"Hansa 1893, p\. 128", "https://archive.org/details/bub_gb_65YZAAAAYAAJ/page/n139"),
    (r"Astronomical Register 20 \(1882\), p\. 196", "https://archive.org/details/astronomicalreg11unkngoog/page/n181"),
    (r"McEwen, Nature 27 \(1882\), p\. 52", "https://archive.org/details/sim_nature-uk_1882-11-16_27_681/page/n3"),
    (r"Mellish, Nature 26 \(1882\), 12 October", "https://archive.org/details/sim_nature-uk_1882-10-12_26_676"),
    (r"Jevons, Nature 23 \(1880\), pp\. 148-150", "https://archive.org/details/sim_nature-uk_1880-12-16_23_581"),
    (r"Petrie, Nature 33 \(1885\), 10 December", "https://archive.org/details/sim_nature-uk_1885-12-10_33_841"),
    (r"Meldrum, Nature 33 \(1886\), 21 January", "https://archive.org/details/sim_nature-uk_1886-01-21_33_847"),
    (r"Baker, Nature 38 \(1888\), p\. 203", "https://archive.org/details/sim_nature-uk_1888-06-28_38_974/page/n10"),
    (r"our calculation \(fireball_1888_prometheus\.py\)", "https://github.com/guillochon/guest-stars/blob/main/research/fireball_1888_prometheus.py"),
    (r"Russell in Symons 1888, pp\. 314-320", "https://archive.org/details/eruptionofkrakat00roya/page/314/mode/1up"),
    (r"Bishop, Nature 29 \(1884\), 10 April", "https://archive.org/details/sim_nature-uk_1884-04-10_29_754"),
    (r"Nature 30 \(1884\), 7 August", "https://archive.org/details/sim_nature-uk_1884-08-07_30_771"),
    (r"Jonquières, Comptes rendus 35 \(1852\), pp\. 367-368", "https://archive.org/details/comptes-rendus-hebdomadaires-academie-des-sciences_1852-09-13_35_11/page/n26"),
    (r"Comptes rendus 59 \(1864\), p\. 606", "https://archive.org/details/comptes-rendus-hebdomadaires-academie-des-sciences_1864-10-10_59_15"),
    (r"Guillemin, Comptes rendus 63 \(1866\), pp\. 961-962", "https://archive.org/details/comptes-rendus-hebdomadaires-academie-des-sciences_1866-12-03_63_23/page/n24"),
    (r"Comptes rendus 68 \(1869\), pp\. 67-68", "https://archive.org/details/comptes-rendus-hebdomadaires-academie-des-sciences_1869-01-04_68_1/page/n55"),
    (r"our calculation \(leonids_1866_azores\.py\)", "https://github.com/guillochon/guest-stars/blob/main/research/leonids_1866_azores.py"),
    (r"Russell, Nature 50 \(1894\), p\. 319", "https://archive.org/details/sim_nature-uk_1894-08-02_50_1292/page/n6"),
    (r"Harries, Nature 46 \(1892\), p\. 391", "https://archive.org/details/sim_nature-uk_1892-08-25_46_1191/page/n2"),
    (r"Borchgrevink, Nature 52 \(1895\), p\. 376", "https://archive.org/details/sim_nature-uk_1895-08-15_52_1346/page/n15"),
    (r"Nature 46 \(1892\), 18 August", "https://archive.org/details/sim_nature-uk_1892-08-18_46_1190"),
    (r"Mouchez, Comptes rendus 93 \(1881\), pp\. 173-174", "https://archive.org/details/comptes-rendus-hebdomadaires-academie-des-sciences_1881-07-25_93_4/page/n0"),
    (r"Nature 55 \(1896\), p\. 160", "https://archive.org/details/sim_nature-uk_1896-12-17_55_1416/page/n15"),
    (r"Claxton, Nature 56 \(1897\), 30 September", "https://archive.org/details/sim_nature-uk_1897-09-30_56_1457"),
    (r"Lephay, Comptes rendus 101 \(1885\), pp\. 1208-1209", "https://archive.org/details/comptes-rendus-hebdomadaires-academie-des-sciences_1885-12-07_101_23/page/n113"),
    (r"Russell, Journal and Proceedings of the Royal Society of New South Wales 31 \(1897\), pp\. 252-259", "https://archive.org/details/mobot31753002624127/page/252/mode/1up"),
    (r"Engler, Nature 26 \(1882\), 15 June", "https://archive.org/details/sim_nature-uk_1882-06-15_26_659/page/n15"),
    (r"Tromholt, Nature 31 \(1885\), 26 March", "https://archive.org/details/sim_nature-uk_1885-03-26_31_804/page/n2"),
    (r"Smith, Nature 31 \(1885\), 2 April", "https://archive.org/details/sim_nature-uk_1885-04-02_31_805/page/n5"),
    (r"Griffiths and Weight, Nature 33 \(1886\), 1 April", "https://archive.org/details/sim_nature-uk_1886-04-01_33_857/page/n11"),
    (r"Meldrum, Nature 7 \(1873\), 23 January", "https://archive.org/details/sim_nature-uk_1873-01-23_7_169/page/n15"),
    (r"Wright, Nature 7 \(1873\), 23 January", "https://archive.org/details/sim_nature-uk_1873-01-23_7_169/page/n4"),
    (r"Meyer, Nature 4 \(1871\), 1 June", "https://archive.org/details/sim_nature-uk_1871-06-01_4_83/page/n3"),
    (r"Meyer, Nature 9 \(1873\), 18 December", "https://archive.org/details/sim_nature-uk_1873-12-18_9_216/page/n10"),
    (r"Higginson and Manning, Nature 27 \(1882\), 9 November", "https://archive.org/details/sim_nature-uk_1882-11-09_27_680/page/n4"),
    (r"Nature 34 \(1886\), 20 May", "https://archive.org/details/sim_nature-uk_1886-05-20_34_864/page/n11"),
    (r"Nature 35 \(1886\), 2 December", "https://archive.org/details/sim_nature-uk_1886-12-02_35_892/page/n15"),
    (r"An Admirer, Knowledge 3 \(1883\), 26 January", "https://archive.org/details/sim_knowledge-a-monthly-record-of-science_1883-01-26_3_65/page/n12"),
    (r"Thomson, Knowledge 2 \(1882\), 8 December", "https://archive.org/details/sim_knowledge-a-monthly-record-of-science_1882-12-08_2_58/page/n12"),
    (r"Knowledge 3 \(1883\), 2 February", "https://archive.org/details/sim_knowledge-a-monthly-record-of-science_1883-02-02_3_66/page/n1"),
    (r"Abbott, Proceedings of the British Meteorological Society 2 \(1864\), pp\. 274-275", "https://archive.org/details/proceedingsbrit00unkngoog/page/n308"),
    (r"Denning, Knowledge 20 \(1897\), 1 November", "https://archive.org/details/sim_knowledge-a-monthly-record-of-science_1897-11-01_20/page/n0"),
    (r"Millard, Proceedings of the Meteorological Society 3 \(1867\), p\. 336", "https://archive.org/details/proceedingsbrit00socigoog/page/n401"),
    (r"Lesseps, Comptes rendus 83 \(1876\), p\. 28", "https://archive.org/details/comptes-rendus-hebdomadaires-academie-des-sciences_1876-07-03_83_1/page/n23"),
    (r"Dupouy 1883, p\. 344", "https://archive.org/details/revuemaritimeet07marigoog"),  # Un hivernage au fort de Kita en 1882
    (r"Monthly Weather Review 8, December 1880", "https://archive.org/details/sim_monthly-weather-review_1880-12_8"),
    (r"Monthly Weather Review 10, April 1882", "https://archive.org/details/sim_monthly-weather-review_1882-04_10"),
    (r"Monthly Weather Review 13, February 1885", "https://archive.org/details/sim_monthly-weather-review_1885-02_13_2"),
    (r"Monthly Weather Review 13, December 1885", "https://archive.org/details/sim_monthly-weather-review_1885-12_13_12"),
    (r"Monthly Weather Review 15, September 1887", "https://archive.org/details/sim_monthly-weather-review_1887-09_15_9"),
    (r"Nodal 1766, pp\. 7-8", "https://archive.org/details/A254218"),
    (r"Markham 1911, pp\. 206-207", "https://archive.org/details/earlyspanishvoya00markrich"),
    (r"our calculation \(comet_1708_venus\.py\)", "https://github.com/guillochon/guest-stars/blob/main/research/comet_1708_venus.py"),
    (r"our calculation \(comets_struyck_ships\.py\)", "https://github.com/guillochon/guest-stars/blob/main/research/comets_struyck_ships.py"),
    (r"our calculation \(comets_la_nux\.py\)", "https://github.com/guillochon/guest-stars/blob/main/research/comets_la_nux.py"),
    (r"Pagès, Voyages autour du monde 2 \(1782\), pp\. 46-47", "https://archive.org/details/voyagesautourdum01pag"),
    (r"Hamel, Verhaal van het vergaan van het jacht de Sperwer \(1920\)", "https://www.gutenberg.org/ebooks/11467"),
    (r"Le Gentil 1780, p\. 79", "https://archive.org/details/voyagedanslesme00galagoog"),
    (r"Sparrman 1785, p\. 4", "https://archive.org/details/voyagetocapeofgo00spar"),
    (r"Feuillée, Journal 1 \(1714\), pp\. 409-410", "https://archive.org/details/b30414623_0002"),
    (r"La Nux, notes on two comets \(Ms\. 2319\)", "https://archive.org/details/BSG_MS2319"),
    (r"Struyck, letter to Pingré \(Ms\. 2337\)", "https://archive.org/details/BSG_MS2337"),
    (r"our calculation \(comet_nodal_1618\.py\)", "https://github.com/guillochon/guest-stars/blob/main/research/comet_nodal_1618.py"),
    (r"our calculation \(ship_log_checks\.py\)", "https://github.com/guillochon/guest-stars/blob/main/research/ship_log_checks.py"),
    (r"Historical Account of All the Voyages 2 \(1774\), .*", "https://www.gutenberg.org/ebooks/78004"),
    (r"Paulding 1831, .*", "https://www.gutenberg.org/ebooks/71717"),
    (r"Campbell 1876, .*", "https://archive.org/details/mycircularnotes00campgoog"),
    (r"Anrep-Elmpt 1887, .*", "https://archive.org/details/11630329bsb"),
    (r"Armstrong 1904, .*", "https://archive.org/details/aroundworldwith00arms"),
    (r"Hooker & Ball 1878, .*", "https://www.gutenberg.org/ebooks/70700"),
    (r"Laplace 1835, vol\. 4, .*", "https://archive.org/details/mobot31753000148376"),
    (r"Bille 1852, .*", "https://archive.org/details/berichtberdiere00billgoog"),
    (r"Paulinus 1800, .*", "https://www.gutenberg.org/ebooks/76461"),
    (r"Annalen der Hydrographie 25 \(1897\), p\. 235", "https://archive.org/details/bub_gb_RL0OAQAAIAAJ/page/n257"),
    (r"Annalen der Hydrographie 25 \(1897\), .*", "https://archive.org/details/bub_gb_RL0OAQAAIAAJ"),
    (r"Wilkes 1845, vol\. 1, .*", "https://archive.org/details/NarrativeUnited00Wilk"),
    (r"Wilkes 1845, vol\. 4, .*", "https://archive.org/details/narrativeofunite04wilk"),
    (r"Sarmiento de Gamboa 1768, .*", "https://archive.org/details/viagealestrecho00sarmguat"),
    (r"Markham 1895, .*", "https://archive.org/details/narrativesvoyag00markgoog"),
    (r"Castro 1833, .*", "https://archive.org/details/roteiroemquesec00castgoog"),
    (r"Le Gentil 1781, pp\. 659-662", "https://archive.org/details/gri_33125012932931"),
    (r"Hawkesworth 1773, vol\. 1, 19 November 1766", "https://www.gutenberg.org/ebooks/14423"),
    (r"Forster 1777, vol\. 1, 16 August 1772", "https://archive.org/details/bim_eighteenth-century_a-voyage-round-the-world_forster-georg_1777_1"),
    (r"Forster 1777, vol\. 2, pp\. 440-441", "https://archive.org/details/b30413849_0002"),
    (r"Relación del último viage 1788, .*", "https://archive.org/details/A255088"),
    (r"Krusenstern 1813, vol\. 1, .*", "https://archive.org/details/bub_gb_QgTI9yOecisC"),
    (r"Lisiansky 1814, .*", "https://archive.org/details/india.history.resource.18198"),
    (r"Kotzebue 1821, vol\. 2, .*", "https://archive.org/details/voyageofdiscover00kotz"),
    (r"Tyerman & Bennet 1832, vol\. 1, .*", "https://archive.org/details/journalofvoyages01tyer"),
    (r"Barth 1857, vol\. 1, 8 October 1850", "https://www.gutenberg.org/ebooks/76316"),
    (r"Perry 1856, pp\. 271-272", "https://archive.org/details/dli.ministry.00356"),
    (r"Spalding 1855, .*", "https://www.gutenberg.org/ebooks/60403"),
    (r"Brassey 1878, .*", "https://archive.org/details/aroundworldinyac00bras"),
    (r"Horsey, in Bond 1856, .*", "https://archive.org/details/russiaatclosesi00horsgoog"),
    (r"Foxe 1635, in Christy 1894, vol\. 2, .*", "https://archive.org/details/voyagescaptainl02chrigoog"),
    (r"Bellingshausen 1945, vol\. 1, .*", "https://archive.org/details/in.ernet.dli.2015.96202"),
    (r"Hooker 1854, vol\. 2, .*", "https://www.gutenberg.org/ebooks/6477"),
    (r"Boller 1898, .*", "https://archive.org/details/gerlandsbeitrag01gerlgoog"),  # Das Südlicht, Gerland's Beiträge zur Geophysik 3
    (r"Davidson 1893, Nature 47, p\. 582", "https://doi.org/10.1038/047582b0"),
    (r"Taylor 2024, Observatory 144, p\. 92", "https://articles.adsabs.harvard.edu/pdf/2024Obs...144...92T"),
    (r"Du Petit-Thouars 1844, .*", "https://archive.org/details/du-petit-thouars-a.-a.-1844.-voyage-autour-du-monde-sur-la-fregate-la-venus-pend"),
    (r"our calculation \(comets_company_journals\.py\)", "https://github.com/guillochon/guest-stars/blob/main/research/comets_company_journals.py"),
    (r"our calculation \(comets_ship_logs\.py\)", "https://github.com/guillochon/guest-stars/blob/main/research/comets_ship_logs.py"),
    (r"CLIWOC 2\.1, .*", "https://doi.org/10.1594/PANGAEA.743343"),  # abstracts of ships' logbooks, 1750-1854
    (r"Pingré 1784, pp\. 64-65", "https://archive.org/details/comtographieou02ping"),
    (r"Le Gentil 1779, pp\. 36-37, 238", "https://archive.org/details/gri_33125012932865"),  # Voyage dans les mers de l'Inde 1
    (r"Le Gentil 1781, pp\. 660-662", "https://archive.org/details/gri_33125012932931"),  # the same, vol. 2
    (r"James 1823, .*", "https://www.gutenberg.org/ebooks/48481"),  # Long's expedition, part 4, meteorological register
    (r"Kotzebue 1830, vol\. 2, pp\. 250-251", "https://archive.org/details/newvoyageroundwo02kotz/page/n261"),
    (r"Kotzebue 1830, vol\. 2, .*", "https://www.gutenberg.org/ebooks/25815"),
    (r"Franklin 1828, .*", "https://www.gutenberg.org/ebooks/33467"),
    (r"King 1839, pp\. 315-316", "https://www.gutenberg.org/ebooks/38961"),
    (r"Ruschenberger 1838, .*", "https://archive.org/details/avoyageroundwor00ruscgoog"),
    (r"Ross 1847, vol\. 2, .*", "https://archive.org/details/voyageofdiscover02rossuoft"),
    (r"Stokes 1846, vol\. 2, .*", "https://www.gutenberg.org/ebooks/12146"),
    (r"Nautical Magazine 1836, .*", "https://archive.org/details/nautical-magazine-1836"),
    (r"Nautical Magazine (?P<y>18[3-7]\d)(?:, .*)?", "https://archive.org/details/the-nautical-magazine-{y}"),
    (r"Leichhardt 1847, .*", "https://www.gutenberg.org/ebooks/5005"),
    (r"Maury 1854, .*", "https://archive.org/details/explanationssail00maur"),  # Explanations and Sailing Directions, 6th ed.
    (r"Burton 1855, .*", "https://www.gutenberg.org/ebooks/4658"),
    (r"Scherzer 1861, vol\. 2, .*", "https://www.gutenberg.org/ebooks/38462"),
    (r"Wallace 1869, October 1858", "https://www.gutenberg.org/ebooks/2539"),
    (r"Log of the USS Jamestown, 1845", "https://www.naval-history.net/OW-US/Jamestown/USS_Jamestown-1844-1846.htm"),
    (r"Log of the USS Jamestown, 1858", "https://www.naval-history.net/OW-US/Jamestown/USS_Jamestown-1857-1860.htm"),
    (r"Log of the USS Jamestown, 1869", "https://www.naval-history.net/OW-US/Jamestown/USS_Jamestown-1869-1871.htm"),
    (r"Log of the USS Jamestown, 1881", "https://www.naval-history.net/OW-US/Jamestown/USS_Jamestown-1879-1881.htm"),
    (r"Log of the USS Jamestown, 1882", "https://www.naval-history.net/OW-US/Jamestown/USS_Jamestown-1882-1883.htm"),
    (r"Log of the USS Jamestown, 1886", "https://www.naval-history.net/OW-US/Jamestown/USS_Jamestown-1886-1888.htm"),
    (r"Log of the USS Jamestown, 1891", "https://www.naval-history.net/OW-US/Jamestown/USS_Jamestown-1891-1892.htm"),
    (r"Log of the USS Rodgers, 1881", "https://www.naval-history.net/OW-US/Rodgers/USS_Rodgers-1881.htm"),
    (r"Log of the USFC Albatross, 1884", "https://www.naval-history.net/OW-US/Albatross/USFCS_Albatross-1884-1885.htm"),
    (r"Log of the USFC Albatross, 1888", "https://www.naval-history.net/OW-US/Albatross/USFCS_Albatross-1888-1889.htm"),
    (r"Stuart 1865, .*", "https://www.gutenberg.org/ebooks/8911"),
    (r"Semmes 1869, .*", "https://www.gutenberg.org/ebooks/34827"),
    (r"our calculation \(sillok_repeats\.py\)", "https://github.com/guillochon/guest-stars/blob/main/research/sillok_repeats.py"),
    (r"our calculation \(comets_year_early\.py\)", "https://github.com/guillochon/guest-stars/blob/main/research/comets_year_early.py"),
    (r"Chronicle of Waldsassen", "https://archive.org/details/bub_gb_lrQg6DCV9S0C/page/n105"),  # Oefele, Rerum Boicarum scriptores 1 (1763), p. 82
    (r"Giovanni Villani, Cronica 9\.65", "https://archive.org/details/cronicav04villuoft/page/n64"),  # Florence 1823, vol. 4, p. 61
    (r"our calculation \(comets_voyages\.py\)", "https://github.com/guillochon/guest-stars/blob/main/research/comets_voyages.py"),
    (r"our calculation \(quito_1690s\.py\)", "https://github.com/guillochon/guest-stars/blob/main/research/quito_1690s.py"),
    (r"Ringrose, in Exquemelin 1699, p\. 85", "https://archive.org/details/bim_early-english-books-1641-1700_the-history-of-the-bucan_exquemelin-alexandre-ol_1699"),
    (r"Fryer 1698, pp\. 418-419", "https://archive.org/details/ldpd_6420749_000/page/n439"),
    (r"Kaempfer 1712, p\. 427", "https://archive.org/details/b30500606_0001"),
    (r"Zucchelli 1715, p\. 445", "https://archive.org/details/11062316bsb"),
    (r"Hacke 1699, Sharp's journal, p\. 13", "https://archive.org/details/bim_early-english-books-1641-1700_a-collection-of-original_hacke-william_1699/page/n80"),
    (r"Rodríguez 1684, p\. 335", "https://archive.org/details/A102134/page/n362"),
    (r"Matovelle, Imágenes y santuarios, pp\. 401-408", "https://www.oblatos.com/wp-content/uploads/2021/11/TOMO-V-Volumen-II-Santuarios.pdf"),
    (r"Medina, La imprenta en Lima 2, no\. 683", "https://archive.org/details/laimprentaenlima02medi"),
    (r"our calculation \(guest_stars_before_600\.py\)(?:[, ].*)?", "https://github.com/guillochon/guest-stars/blob/main/research/guest_stars_before_600.py"),
    (r"our calculation \(nova_magnitudes\.py\)(?:[, ].*)?", "https://github.com/guillochon/guest-stars/blob/main/research/nova_magnitudes.py"),
    (r"our calculation \(halley_837_1145\.py\)(?:[, ].*)?", "https://github.com/guillochon/guest-stars/blob/main/research/halley_837_1145.py"),
    (r"our calculation \(mercury_837\.py\)(?:[, ].*)?", "https://github.com/guillochon/guest-stars/blob/main/research/mercury_837.py"),
    (r"our calculation \(visibility_600_1250\.py\)(?:[, ].*)?", "https://github.com/guillochon/guest-stars/blob/main/research/visibility_600_1250.py"),
    (r"our calculation \(jupiter_1073\.py\)(?:[, ].*)?", "https://github.com/guillochon/guest-stars/blob/main/research/jupiter_1073.py"),
    (r"our calculation \(azimuth_1203_1217\.py\)(?:[, ].*)?", "https://github.com/guillochon/guest-stars/blob/main/research/azimuth_1203_1217.py"),
    (r"our calculation \(planets_1250_1600\.py\)(?:[, ].*)?", "https://github.com/guillochon/guest-stars/blob/main/research/planets_1250_1600.py"),
    (r"our calculation \(flyby_1461\.py\)(?:[, ].*)?", "https://github.com/guillochon/guest-stars/blob/main/research/flyby_1461.py"),
    (r"our calculation \(chi_ceti_1592\.py\)(?:[, ].*)?", "https://github.com/guillochon/guest-stars/blob/main/research/chi_ceti_1592.py"),
    (r"our calculation \(scheiner_1612\.py\)(?:[, ].*)?", "https://github.com/guillochon/guest-stars/blob/main/research/scheiner_1612.py"),
    (r"our calculation \(richer_1673\.py\)(?:[, ].*)?", "https://github.com/guillochon/guest-stars/blob/main/research/richer_1673.py"),
    (r"our calculation \(hevelius_1678\.py\)(?:[, ].*)?", "https://github.com/guillochon/guest-stars/blob/main/research/hevelius_1678.py"),
    (r"our calculation \(moon_1634\.py\)(?:[, ].*)?", "https://github.com/guillochon/guest-stars/blob/main/research/moon_1634.py"),
    (r"Chin & Huang 1994", "https://doi.org/10.1038/371398a0"),
    (r"Schaefer 1995 \(SN 185\)", "https://doi.org/10.1086/117650"),
    (r"Zuozhuan, Zhao 10", "https://archive.org/details/chineseclassics52legg/page/n226"),
    (r"Hou Hanshu 58", "https://zh.wikisource.org/wiki/後漢書/卷58"),
    (r"Wenxian tongkao 286", "https://zh.wikisource.org/wiki/文獻通考_(四庫全書本)/卷286"),
    (r"Seonjo sillok 27/8/2", "https://zh.wikisource.org/wiki/朝鮮王朝實錄/宣祖實錄/二十七年"),
    (r"Scheiner, Accuratior disquisitio \(1612\)", "https://archive.org/details/agh6462.0005.001.umich.edu"),
    (r"Richer, Observations \(1679\)", "https://archive.org/details/bub_gb_0kdu3lm1ZOQC"),
    (r"Hevelius, Machina coelestis 2 \(1679\)", "https://archive.org/details/Machinacoelesti2Heve"),
    (r"Himpel 1941", "https://ui.adsabs.harvard.edu/abs/1941AN....272...78H/abstract"),
    (r"Chytraeus, Vom newen stern \(1577\)", "https://archive.org/details/den-kbd-all-130018156246-001/page/n11/mode/1up"),
    (r"Misocacus, Prognosticum \(1574\)", "https://archive.org/details/dlibra.umcs.lublin.pl.ST201_26704/page/n15/mode/1up"),
    (r"Wurstisen, Baszler Chronick \(1580\)", "https://archive.org/details/bub_gb_djC-vm7e84EC/page/n671/mode/1up"),
    (r"Bielski, Kronika Polska \(1597\)", "https://archive.org/details/jbc.bj.uj.edu.pl.NDIGSTDR001816/page/n669/mode/1up"),
    (r"Palau, Discurso astronómico \(1604\)", "https://archive.org/details/discvrsoastronom00pala/page/n18/mode/1up"),
    (r"Capra, Consideratione astronomica \(1605\)", "https://archive.org/details/jbc.bj.uj.edu.pl.NDIGSTDR016894"),
    (r"Gualterotti, Discorso \(1605\)", "https://archive.org/details/bub_gb_EtZz35SPsroC"),
    (r"Piasecki, Chronica \(1649\)", "https://archive.org/details/bub_gb_A198upw4BkQC/page/n235/mode/1up"),
    (r"Hartwig 1885a", "https://adsabs.harvard.edu/full/1885AN....112..355H"),
    (r"Hartwig 1885b", "https://adsabs.harvard.edu/full/1885AN....113...21H"),
    (r"Konkoly 1885", "https://adsabs.harvard.edu/full/1885AN....112..286K"),
    (r"Wolf et al\. 1885", "https://adsabs.harvard.edu/full/1885AN....112..283V"),
    (r"Olsen 1885", "https://adsabs.harvard.edu/full/1885AN....112..299K"),
    (r"Barnard 1885", "https://adsabs.harvard.edu/full/1885SidM....4..240B"),
    (r"Glyn Jones 1976", "https://adsabs.harvard.edu/full/1976JHA.....7...27J"),
    (r"Cruls 1886", "https://adsabs.harvard.edu/full/1886IORP....1...18C"),
    (r"Common 1885", "https://adsabs.harvard.edu/full/1885AReg...23..242W"),
    (r"Metius, Institutiones astronomicae \(1606\)", "https://archive.org/details/bub_gb_xdz-tyswhqgC"),
    (r"Bartolini, Discorso astrologico \(1608\)", "https://archive.org/details/bub_gb_jRz2Wj4IEfQC/page/n9/mode/1up"),
    (r"Skautrup, Fra Ribe Amt 6.*", "https://tidsskrift.dk/fraribeamt/article/download/76762/110736/162262"),
    (r"Lilly, Merlini Anglici ephemeris 1673", "https://archive.org/details/bim_early-english-books-1641-1700_merlini-anglici-ephemeri_almanacs-lilly-william_1673/page/n17/mode/1up"),
    (r"Bureus, Anteckningar \(Samlaren 4\).*", "https://archive.org/details/Samlaren4"),
    (r"Curicke, Der Stadt Dantzig.*", "https://archive.org/details/10805961bsb/page/n486/mode/1up"),
    (r"Moller, Gründlicher Bericht \(1605\)", "https://books.google.com/books?id=L2FRAAAAcAAJ&pg=PP3"),
    (r"Röslin, Gründlicher Bericht und Bedencken \(1605\)", "https://books.google.com/books?id=BBhnq9g5qZMC&pg=PP17"),
    (r"Herold, Kurtze Beschreibung \(1605\)", "https://books.google.com/books?id=aXRgAAAAcAAJ&pg=PP6"),
    (r"Busch, Von dem Cometen \(1572\)", "https://books.google.com/books?id=PFtRAAAAcAAJ&pg=PP5"),
    (r"Busch, Die andere Beschreibung \(1573\)", "https://www.digitale-sammlungen.de/en/view/bsb00024590?page=33"),
    (r"Ursinus, Prognosticatio \(1574\)", "https://books.google.com/books?id=-aJRAAAAcAAJ&pg=PP18"),
    (r"Xu zizhi tongjian", "https://zh.wikisource.org/wiki/%E7%BA%8C%E8%B3%87%E6%B2%BB%E9%80%9A%E9%91%91"),
    (r"Bielz, Naturbegebenheiten in Siebenbürgen \(1862-63\)(?:[, ].*)?", "https://archive.org/details/verhandlung1315186264sieb"),
    (r"Réthly, Időjárási események to 1700.*", "https://real-eod.mtak.hu/20020/"),
    (r"Réthly, Időjárási események 1701-1800.*", "https://real-eod.mtak.hu/20021/"),
    (r"our calculation \(planets_1569_1822\.py\)(?:[, ].*)?", "https://github.com/guillochon/guest-stars/blob/main/research/planets_1569_1822.py"),
    (r"Purchas, Hakluytus Posthumus 8(?:[, ].*)?", "https://archive.org/details/hakluytusposthum08purc"),
    (r"Purchas, Hakluytus Posthumus 18(?:[, ].*)?", "https://archive.org/details/hakluytusposthum18purc"),
    (r"Figueroa in Purchas, Hakluytus Posthumus 9(?:[, ].*)?", "https://archive.org/details/hakluytusposthum09purc"),
    (r"Leupold, Chronik von Iglau \(1861\)(?:[, ].*)?", "https://archive.org/details/bub_gb_z6IDAAAAYAAJ"),
    (r"Van den Broecke, Voyages \(Rouen 1725\)(?:[, ].*)?", "https://archive.org/details/recueildesvoyage00renn_16"),
    (r"Fujian tongzhi, quoted in the Fuzhou fuzhi(?:[, ].*)?", "https://zh.wikipedia.org/wiki/%E7%A6%8F%E5%BB%BA%E9%80%9A%E5%BF%97"),
    (r"Schnurrer, Chronik der Seuchen 2(?:[, ].*)?", "https://archive.org/details/chronikderseuche02schn"),
    (r"Hind 1848(?:[, ].*)?", "https://doi.org/10.1002/asna.18480271510"),
    (r"Petersen 1848(?:[, ].*)?", "https://ui.adsabs.harvard.edu/abs/1848MNRAS...8..156C/abstract"),
    (r"Argelander 1849(?:[, ].*)?", "https://doi.org/10.1002/asna.18490282605"),
    (r"Schmidt 1877(?:[, ].*)?", "https://doi.org/10.1002/asna.18770890304"),
    (r"Baxendell 1867(?:[, ].*)?", "https://doi.org/10.1093/mnras/27.1.5"),
    (r"Portland Daily Press, 22 May 1866.*", "http://www.loc.gov/resource/sn83016025/1866-05-22/ed-1/?sp=2"),
    (r"Astronomische Nachrichten 129 \(1892\), cols\. 59-64(?:[, ].*)?", "https://scixplorer.org/abs/1892AN....129S..59C/abstract"),
    (r"Knott 1892(?:[, ].*)?", "https://doi.org/10.1093/mnras/52.5.367"),
    (r"Gore 1892(?:[, ].*)?", "https://scixplorer.org/abs/1892JBAA....2..278G/abstract"),
    (r"Pittsburg Dispatch, 6 February 1892.*", "http://www.loc.gov/resource/sn84024546/1892-02-06/ed-1/?sp=1"),
    (r"Weaver 1951(?:[, ].*)?", "https://doi.org/10.1086/145402"),
    (r"Hevelius 1677(?:[, ].*)?", "https://archive.org/details/jstor-101766"),
    (r"Krabbe, Cometa \(1605\)(?:[, ].*)?", "https://books.google.com/books?id=xRZYAAAAcAAJ&pg=PP11"),
    (r"Kepler, Opera omnia 2 \(1859\)(?:[, ].*)?", "https://archive.org/details/joanniskeplerias02kepl"),
    (r"de Thou, Histoire universelle 14 \(1734\)(?:[, ].*)?", "https://archive.org/details/histoireuniverse14thou"),
    (r"de Thou, Histoire universelle 6 \(1734\)(?:[, ].*)?", "https://archive.org/details/histoireuniverse06thou"),
    (r"Chronik der Stadt Schweinfurt \(1817\)(?:[, ].*)?", "https://archive.org/details/11755070bsb"),
    (r"Nyenstädt, Livländische Chronik \(1839\)(?:[, ].*)?", "https://archive.org/details/monumentalivoni00bunggoog"),
    (r"Haller & Müslin, Chronik(?:[, ].*)?", "https://archive.org/details/10453332bsb"),
    (r"Bünting, Chronologia catholica \(1608\)(?:[, ].*)?", "https://archive.org/details/chronologia-catholica-omnium-h-buntingo"),
    (r"Sauter 2018(?:[, ].*)?", "https://doi.org/10.26192/5f697128dccd2"),
    (r"Manucci, Storia do Mogor 3(?:[, ].*)?", "https://archive.org/details/storiadomogororm03manuuoft"),
    (r"Ananda Ranga Pillai, Private Diary 1(?:[, ].*)?", "https://archive.org/details/privatediaryofan01ananuoft"),
    (r"Chronijk van Hoorn(?:[, ].*)?", "https://archive.org/details/gri_33125010718365"),
    (r"Stephenson, Clark & Crawford 1977", "https://ui.adsabs.harvard.edu/abs/1977MNRAS.180..567S/abstract"),
    (r"Hakobyan, Minor chronicles \(1951-56\)(?:[, ].*)?", "https://archive.org/details/HakobyanManrZham01a"),
    (r"VOC archive (?P<inv>\d+), scan (?P<scan>\d+)", "https://www.openarchieven.nl/transcripties/toon/NL-HaNA_1.04.02_{inv}_{scan:04d}"),
    (r"our calculation \(comet_timor_1682\.py\)", "https://github.com/guillochon/guest-stars/blob/main/research/comet_timor_1682.py"),
    (r"our calculation \(comets_dutch_indies\.py\)", "https://github.com/guillochon/guest-stars/blob/main/research/comets_dutch_indies.py"),
    (r"our calculation \(comets_southern\.py\)", "https://github.com/guillochon/guest-stars/blob/main/research/comets_southern.py"),
    (r"Journal of the Cape 1\.11\.06\.18/(?P<inv>\d+), scan (?P<scan>\d+)", "https://www.nationaalarchief.nl/onderzoeken/archief/1.11.06.18/invnr/{inv}/file/NL-HaNA_1.11.06.18_{inv}_{scan:04d}"),
    (r"Noël 1710, pp\. (?P<p>\d+)-\d+", "https://books.google.com/books?id=35-M_9XlKcIC&pg=PA{p}"),
    (r"Cassini 1702, pp\. 125-126", "https://www.digitale-sammlungen.de/en/view/bsb10500319?page=293"),
    (r"Vieira, Cartas 3 \(1928\), letter 240", "https://archive.org/details/tomo-iii_202302"),
    (r"Sigüenza y Góngora, Libra astronomica 1690, preface", "https://archive.org/details/libraastronomica00sige"),
    (r"Dagh-register Batavia 1681(?:[, ].*)?", "https://archive.org/details/in.ernet.dli.2015.69796"),
    (r"Dagh-register Batavia 1680(?:[, ].*)?", "https://archive.org/details/in.ernet.dli.2015.69797"),
    (r"Leibbrandt, Precis of the Archives, Journal 1662-1670(?:[, ].*)?", "https://archive.org/details/precisofarchives00cape_6"),
    (r"Leibbrandt, Precis of the Archives, Riebeeck's Journal(?:[, ].*)?", "https://archive.org/details/precisofarchives05capeiala"),
    (r"Leibbrandt, Precis of the Archives, Letters despatched 1696-1708(?:[, ].*)?", "https://archive.org/details/precisofarchives03capeiala"),
    (r"Foster, English Factories 1661-64(?:[, ].*)?", "https://archive.org/details/dli.csl.6587"),
    (r"Annales Islandici \(1847\)(?:[, ].*)?", "https://archive.org/details/Islenzkirannalar000197461v0IsleReyk"),
    (r"our calculation \(planets_1340_1625\.py\)(?:[, ].*)?", "https://github.com/guillochon/guest-stars/blob/main/research/planets_1340_1625.py"),
    (r"our calculation \(comet_1680\.py\)(?:[, ].*)?", "https://github.com/guillochon/guest-stars/blob/main/research/comet_1680.py"),
    (r"our calculation \(altitude_1006\.py\)(?:[, ].*)?", "https://github.com/guillochon/guest-stars/blob/main/research/altitude_1006.py"),
    (r"Annales Beneventani \(MGH SS 3\)(?:[, ].*)?", "https://archive.org/details/gri_33125006186577"),
    (r"Annales Mosomagenses \(MGH SS 3\)(?:[, ].*)?", "https://archive.org/details/gri_33125006186577"),
    (r"Alpert of Metz \(MGH SS 4\)(?:[, ].*)?", "https://archive.org/details/gri_33125006186585"),
    (r"Annales Laubienses \(MGH SS 4\)(?:[, ].*)?", "https://archive.org/details/gri_33125006186585"),
    (r"John the Deacon of Venice \(MGH SS 7\)(?:[, ].*)?", "https://archive.org/details/gri_33125006186619"),
    (r"Annales S\. Benigni Divionensis \(MGH SS 5\)(?:[, ].*)?", "https://archive.org/details/gri_33125006186593"),
    (r"Annales Sangallenses maiores \(MGH SS 1\)(?:[, ].*)?", "https://archive.org/details/gri_33125006186502"),
    (r"Chronik der Stadt Bunzlau \(1884\)(?:[, ].*)?", "https://archive.org/details/dbc.wroc.pl.017834"),
    (r"Absalon Pederssøn, diary \(ed\. Nicolaysen 1860\)(?:[, ].*)?", "https://archive.org/details/libercapitulibe00pedegoog"),
    (r"John of Worcester, Chronicle \(ed\. Weaver 1908\)(?:[, ].*)?", "https://archive.org/details/thechronicleofjohnofwoweaver"),
    (r"Gervase of Canterbury, Works 1(?:[, ].*)?", "https://archive.org/details/thehistoricalworksofgerva1"),
    (r"Yang Yu, Shanju xinhua 1(?:[, ].*)?", "https://zh.wikisource.org/wiki/%E5%B1%B1%E5%B1%85%E6%96%B0%E8%A9%B1/%E5%8D%B7%E4%B8%80"),
    (r"Zheng Zhongkui, Er xin(?:[, ].*)?", "https://zh.wikisource.org/wiki/%E8%80%B3%E6%96%B0"),
    (r"Zhejiang tongzhi 109(?:[, ].*)?", "https://zh.wikisource.org/wiki/%E6%B5%99%E6%B1%9F%E9%80%9A%E5%BF%97_(%E5%9B%9B%E5%BA%AB%E5%85%A8%E6%9B%B8%E6%9C%AC)/%E5%8D%B7109"),
    (r"Xu Yingqiu, Yuzhitang tanhui(?:[, ].*)?", "https://zh.wikisource.org/wiki/%E7%8E%89%E8%8A%9D%E5%A0%82%E8%AB%87%E8%96%88_(%E5%9B%9B%E5%BA%AB%E5%85%A8%E6%9B%B8%E6%9C%AC)"),
    (r"Tian Yiheng, Liuqing rizha(?:[, ].*)?", "https://zh.wikipedia.org/wiki/%E7%94%B0%E8%89%BA%E8%98%85"),
    (r"Malati, Nayl al-amal 1(?:[, ].*)?", "https://github.com/OpenITI/0925AH/tree/master/data/0920IbnKhalilZaynDinMalati"),
    (r"Ibn Hajar, Inba' al-ghumr(?:[, ].*)?", "https://github.com/OpenITI/0875AH/tree/master/data/0852IbnHajarCasqalani"),
    (r"al-Khazraji, al-'Uqud al-lu'lu'iyya 2(?:[, ].*)?", "https://github.com/OpenITI/0825AH/tree/master/data/0812CaliKhazraji"),
    (r"Meskhian chronicle \(tr\. Brosset 1830\)(?:[, ].*)?", "https://archive.org/details/chroniquegorgie00unkngoog"),
    (r"Richard Cocks, Diary 2(?:[, ].*)?", "https://archive.org/details/diaryofrichardco02cock"),
    (r"Valentijn, Oud en nieuw Oost-Indien 1(?:[, ].*)?", "https://archive.org/details/oudennieuwoostin01vale"),
    (r"Valentijn, Oud en nieuw Oost-Indien 5(?:[, ].*)?", "https://archive.org/details/oudennieuwoostin05vale"),
    (r"Go-Nijo Moromichi ki, 1096(?:[, ].*)?", "https://dl.ndl.go.jp/pid/3450552/1/205"),
    (r"Peçevi, Tarih 1(?:[, ].*)?", "https://archive.org/details/tarihipeevi01peuoft"),
    (r"Cheitharon Kumpapa(?:[, ].*)?", "https://archive.org/details/cheitharol-kumbaba"),
    (r"Makassar Annals(?:[, ].*)?", "https://library.oapen.org/handle/20.500.12657/38171"),
    (r"Kim U-ong, Donggang jip 7(?:[, ].*)?", "https://db.itkc.or.kr/dir/node?dataId=ITKC_MO_0218A_0070_010_0030"),
    (r"Frey 1868(?:[, ].*)?", "https://www.zobodat.at/pdf/Verh-naturf-Ver-Bruenn_06_0087-0135.pdf"),
    (r"Haecht, Kroniek(?:[, ].*)?", "https://www.dbnl.org/tekst/haec002kron01_01/haec002kron01_01_0096.php"),
    (r"Wedel, Hausbuch(?:[, ].*)?", "https://archive.org/details/hausbuchdesherr00bohgoog"),
    (r"Farkas & Zsoldos 2007(?:[, ].*)?", "https://doi.org/10.1177/002182860703800405"),
    (r"Holinshed, Chronicles \(1587\)(?:[, ].*)?", "https://archive.org/details/10225169bsb"),
    (r"Jo Ik, Gongsan ilgi(?:[, ].*)?", "https://db.itkc.or.kr/dir/node?dataId=ITKC_MO_0734A_0110_010_0320"),
    (r"Cabrera de Córdoba, Relaciones(?:[, ].*)?", "https://archive.org/details/relacionesdelasc00cabr"),
    (r"Dačický, Paměti 1(?:[, ].*)?", "https://archive.org/details/pamtimikuledaic02rezegoog"),
    (r"Bielz 1862(?:[, ].*)?", "https://www.zobodat.at/pdf/VerhMittNaturwissHermannstadt_13_0129-0134.pdf"),
    (r"our calculation \(annal_planets\.py\)(?:[, ].*)?", "https://github.com/guillochon/guest-stars/blob/main/research/annal_planets.py"),
    (r"Yang Yi, Wuyi xinji 15(?:[, ].*)?", "https://zh.wikisource.org/wiki/%E6%AD%A6%E5%A4%B7%E6%96%B0%E9%9B%86_(%E5%9B%9B%E5%BA%AB%E5%85%A8%E6%9B%B8%E6%9C%AC)/%E5%8D%B715"),
    (r"Lidai mingchen zouyi 307(?:[, ].*)?", "https://zh.wikisource.org/wiki/%E6%AD%B7%E4%BB%A3%E5%90%8D%E8%87%A3%E5%A5%8F%E8%AD%B0_(%E5%9B%9B%E5%BA%AB%E5%85%A8%E6%9B%B8%E6%9C%AC)/%E5%8D%B7307"),
    (r"Wei Liaoweng, Heshan ji 17(?:[, ].*)?", "https://zh.wikisource.org/wiki/%E9%B6%B4%E5%B1%B1%E9%9B%86_(%E5%9B%9B%E5%BA%AB%E5%85%A8%E6%9B%B8%E6%9C%AC)/%E5%8D%B7017"),
    (r"Fang Hui, in Zuoshi jiancao(?:[, ].*)?", "https://zh.wikisource.org/wiki/%E5%B7%A6%E5%8F%B2%E8%AB%AB%E8%8D%89_(%E5%9B%9B%E5%BA%AB%E5%85%A8%E6%9B%B8%E6%9C%AC)"),
    (r"Heo Seong, Angnok jip(?:[, ].*)?", "https://db.itkc.or.kr/dir/node?dataId=ITKC_MO_0240A_0030_020_0010"),
    (r"Li Shimian, Gulian wenji 1(?:[, ].*)?", "https://zh.wikisource.org/wiki/%E5%8F%A4%E3%A2%98%E6%96%87%E9%9B%86_(%E5%9B%9B%E5%BA%AB%E5%85%A8%E6%9B%B8%E6%9C%AC)/%E5%8D%B701"),
    (r"Sibt ibn al-Jawzi, Mir'at al-zaman(?:[, ].*)?", "https://raw.githubusercontent.com/OpenITI/0675AH/master/data/0654SibtIbnJawzi/0654SibtIbnJawzi.MiratZaman/0654SibtIbnJawzi.MiratZaman.Sham19Y0023644-ara1.completed"),
    (r"Willis et al\. 2005(?:[, ].*)?", "https://doi.org/10.5194/angeo-23-945-2005"),
    (r"Michael the Syrian, Chronicle \(tr\. Chabot 1905\)(?:[, ].*)?", "https://archive.org/details/MichelLeSyrien3"),
    (r"Vardan, Historical Compilation \(tr\. Thomson 1989\)(?:[, ].*)?", "https://archive.org/details/ThomsonVardanAreweltsi"),
    (r"Paerle \(ed\. Ustryalov 1859\)(?:[, ].*)?", "https://archive.org/details/skazanijasovremennikovodimitriisamozvant62"),
    (r"Bussow, Moscow chronicle \(ed\. Ustryalov 1859\)(?:[, ].*)?", "https://archive.org/details/skazanijasovremennikovodimitriisamozvant62"),
    (r"Haton, Mémoires 2(?:[, ].*)?", "https://archive.org/details/mmoiresdeclaudeh02hato"),
    (r"Kraus, Tractat \(Deutsche Fundgruben 1, 1839\)(?:[, ].*)?", "https://archive.org/details/deutschefundgrub01kem"),
    (r"L'Estoile, Mémoires-journaux 8(?:[, ].*)?", "https://archive.org/details/lestoile-memoires-journaux-de-pierre-de-lestoile-v-8-1602-1607"),
    (r"Chotmaihet hon \(Prachum phongsawadan 8, no\. 1\)(?:[, ].*)?", "https://th.wikisource.org/wiki/%E0%B8%9B%E0%B8%A3%E0%B8%B0%E0%B8%8A%E0%B8%B8%E0%B8%A1%E0%B8%9E%E0%B8%87%E0%B8%A8%E0%B8%B2%E0%B8%A7%E0%B8%94%E0%B8%B2%E0%B8%A3/%E0%B8%A0%E0%B8%B2%E0%B8%84%E0%B8%97%E0%B8%B5%E0%B9%88_8/%E0%B9%80%E0%B8%A3%E0%B8%B7%E0%B9%88%E0%B8%AD%E0%B8%87%E0%B8%97%E0%B8%B5%E0%B9%88_1"),
    (r"Chotmaihet hon of Chamuen Kongsin \(Prachum phongsawadan 8, no\. 2\)(?:[, ].*)?", "https://th.wikisource.org/wiki/%E0%B8%9B%E0%B8%A3%E0%B8%B0%E0%B8%8A%E0%B8%B8%E0%B8%A1%E0%B8%9E%E0%B8%87%E0%B8%A8%E0%B8%B2%E0%B8%A7%E0%B8%94%E0%B8%B2%E0%B8%A3/%E0%B8%A0%E0%B8%B2%E0%B8%84%E0%B8%97%E0%B8%B5%E0%B9%88_8/%E0%B9%80%E0%B8%A3%E0%B8%B7%E0%B9%88%E0%B8%AD%E0%B8%87%E0%B8%97%E0%B8%B5%E0%B9%88_2"),
    (r"Prachum phongsawadan 65(?:[, ].*)?", "https://th.wikisource.org/wiki/%E0%B8%9B%E0%B8%A3%E0%B8%B0%E0%B8%8A%E0%B8%B8%E0%B8%A1%E0%B8%9E%E0%B8%87%E0%B8%A8%E0%B8%B2%E0%B8%A7%E0%B8%94%E0%B8%B2%E0%B8%A3/%E0%B8%A0%E0%B8%B2%E0%B8%84%E0%B8%97%E0%B8%B5%E0%B9%88_65/%E0%B8%9E%E0%B8%87%E0%B8%A8%E0%B8%B2%E0%B8%A7%E0%B8%94%E0%B8%B2%E0%B8%A3"),
    (r"Prachum phongsawadan 5, no\. 4(?:[, ].*)?", "https://th.wikisource.org/wiki/%E0%B8%9B%E0%B8%A3%E0%B8%B0%E0%B8%8A%E0%B8%B8%E0%B8%A1%E0%B8%9E%E0%B8%87%E0%B8%A8%E0%B8%B2%E0%B8%A7%E0%B8%94%E0%B8%B2%E0%B8%A3/%E0%B8%A0%E0%B8%B2%E0%B8%84%E0%B8%97%E0%B8%B5%E0%B9%88_5/%E0%B9%80%E0%B8%A3%E0%B8%B7%E0%B9%88%E0%B8%AD%E0%B8%87%E0%B8%97%E0%B8%B5%E0%B9%88_4"),
    (r"Prachum phongsawadan 1, no\. 4(?:[, ].*)?", "https://th.wikisource.org/wiki/%E0%B8%9B%E0%B8%A3%E0%B8%B0%E0%B8%8A%E0%B8%B8%E0%B8%A1%E0%B8%9E%E0%B8%87%E0%B8%A8%E0%B8%B2%E0%B8%A7%E0%B8%94%E0%B8%B2%E0%B8%A3/%E0%B8%A0%E0%B8%B2%E0%B8%84%E0%B8%97%E0%B8%B5%E0%B9%88_1/%E0%B9%80%E0%B8%A3%E0%B8%B7%E0%B9%88%E0%B8%AD%E0%B8%87%E0%B8%97%E0%B8%B5%E0%B9%88_4"),
    (r"Mission Pavie 2 \(1898\)(?:[, ].*)?", "https://archive.org/details/missionpavieind02paviuoft"),
    (r"Leclère 1914(?:[, ].*)?", "https://archive.org/details/in.ernet.dli.2015.280671"),
    (r"Sagang Sechen, Erdeni-yin tobci(?:[, ].*)?", "https://archive.org/details/geschichtederost00ssan"),
    (r"Raffles, History of Java 2(?:[, ].*)?", "https://archive.org/details/b22012382_0002"),
    (r"al-Nasiri, al-Istiqsa \(OpenITI\)(?:[, ].*)?", "https://raw.githubusercontent.com/OpenITI/1325AH/master/data/1315Salawi/1315Salawi.IstiqsaLiAhkbar/1315Salawi.IstiqsaLiAhkbar.JK001325-ara1.completed"),
    (r"Couto, Da Asia 12, pp\. 194-195(?:[, ].*)?", "https://archive.org/details/daasiadejoodeb1278barr"),
    (r"Swope 1936(?:[, ].*)?", "https://ui.adsabs.harvard.edu/abs/1936BHarO.902....5S/abstract"),
    (r"Swope 1940", "https://ui.adsabs.harvard.edu/abs/1940BHarO.913...11S/abstract"),
    (r"Woods 1926", "https://ui.adsabs.harvard.edu/abs/1926BHarO.835....3W/abstract"),
    (r"Pickering & Fleming 1896", "https://ui.adsabs.harvard.edu/abs/1896ApJ.....4..142P/abstract"),
    (r"Fleming 1912", "https://ui.adsabs.harvard.edu/abs/1912AnHar..56..165F/abstract"),
    (r"Thackeray 1974", "https://ui.adsabs.harvard.edu/abs/1974MNSSA..33..131T/abstract"),
    (r"Wolf 1925", "https://ui.adsabs.harvard.edu/abs/1925AN....226...75W/abstract"),
    (r"Baade 1938", "https://ui.adsabs.harvard.edu/abs/1938ApJ....88..285B/abstract"),
    (r"Baade 1936", "https://ui.adsabs.harvard.edu/abs/1936PASP...48..226B/abstract"),
    (r"Schwassmann 1902", "https://ui.adsabs.harvard.edu/abs/1902PAIKH...1...17S/abstract"),
    (r"Hoffleit 1939", "https://ui.adsabs.harvard.edu/abs/1939BHarO.910....1H/abstract"),
    (r"Hoffleit, Proc\. Am\. Phil\. Soc\. 81", "https://archive.org/details/sim_proceedings-of-the-american-philosophical-society_1939_81"),
    (r"Hatt et al\. 2018", "https://arxiv.org/abs/1806.02900"),
    (r"Marion et al\. 2016", "https://arxiv.org/abs/1507.07261"),
    (r"Chimalpahin, Relaciones \(Siméon 1889\)", "https://archive.org/details/annalesdedoming00simgoog"),
    (r"Qazi Ahmad Qumi, Khulasat al-tawarikh", "https://archive.org/details/KhulasaTut-Tawarikh-QaziAhmadMunshiQumiFarsi"),
    (r"Hasan Rumlu, Ahsan al-tawarikh", "https://archive.org/details/AhsanUt-Tawarikh-HasanBegRumluFarsi"),
    (r"Seddon 1934, p\. 196", "https://archive.org/details/in.ernet.dli.2015.279269"),
    (r"Seddon 1934, p\. 211", "https://archive.org/details/in.ernet.dli.2015.279269"),
    (r"Jalal Munajjim Yazdi, Tarikh-i Abbasi, p\. 122", "https://archive.org/details/TarikhEAbbasiYaRoznamaEMullaJalal-MullaJalaluddinMuhammadMunajjimYazdiFarsi"),
    (r"Cartas de Iapão 2 \(1598\), f\. 63", "https://archive.org/details/segunda-parte-das-cartas-de-iapao-que-escreuerao-os-padres-irmaos-da-companhia-d"),
    (r"Zhao Bian, Qingxian ji 6", "https://zh.wikisource.org/wiki/%E6%B8%85%E7%8D%BB%E9%9B%86_(%E8%B6%99%E6%8A%83%2C_%E5%9B%9B%E5%BA%AB%E5%85%A8%E6%9B%B8%E6%9C%AC)/%E5%8D%B706"),
    (r"Longping ji 15", "https://zh.wikisource.org/wiki/%E9%9A%86%E5%B9%B3%E9%9B%86/%E5%8D%B715"),
    (r"Yang Shiqi, Dongli xuji 54", "https://zh.wikisource.org/wiki/%E6%9D%B1%E9%87%8C%E7%BA%8C%E9%9B%86_(%E5%9B%9B%E5%BA%AB%E5%85%A8%E6%9B%B8%E6%9C%AC)/%E5%8D%B754"),
    (r"Aldana, review of McLeod 2016", "https://physicstoday.aip.org/reviews/astronomy-in-the-ancient-world-early-and-modern-views-on-celestial-events"),
    (r"our calculation \(sn1572_persia_mexico\.py\)", "https://github.com/guillochon/guest-stars/blob/main/research/sn1572_persia_mexico.py"),
    (r"Himpel 1942", "https://ui.adsabs.harvard.edu/abs/1942AN....272..271H/abstract"),
    (r"Lundmark 1939", "https://ui.adsabs.harvard.edu/abs/1939MeLuF.155....1L/abstract"),
    (r"Zinner 1939", "https://ui.adsabs.harvard.edu/abs/1939AN....268...43Z/abstract"),
    (r"GCVS, .+", "https://vizier.cfa.harvard.edu/viz-bin/VizieR?-source=B/gcvs"),
    (r"Tempel 1880", "https://doi.org/10.1002/asna.18800982111"),
    (r"Deichmüller 1898", "https://doi.org/10.1002/asna.18981461302"),
    (r"our calculation \(second_witnesses\.py\)", "https://github.com/guillochon/guest-stars/blob/main/research/second_witnesses.py"),
    (r"Park et al\. 2022", "https://doi.org/10.1002/asna.20220017"),
    (r"Martínez 1606.*", "https://archive.org/details/reportoriodelost00mart"),
    (r"Moreno Corral et al\. 2025", "https://scixplorer.org/abs/2025JAHH...28..137C/abstract"),
    (r"Galindo & Galindo 2009", "https://doi.org/10.1016/j.jastp.2009.05.010"),
    (r"Koninckx et al\. 1995", "https://scixplorer.org/abs/1995VA.....39..323K/abstract"),
    (r"Torquemada, Monarquía indiana, book 2.*", "https://archive.org/details/torquemada-monarquia-indiana-vol-1-bk-1-3-leon-portilla"),
    (r"Torquemada, Monarquía indiana.*", "https://archive.org/details/torquemada-monarquia-indiana-vol-2-bk-4-5-leon-portilla"),
    (r"Tello, Crónica miscelánea 2.*", "https://archive.org/details/librosegundodel00rojagoog"),
    (r"Grijalva 1624.*", "https://archive.org/details/croncadelaordend00grij"),
    (r"Arzáns, Historia de Potosí 1,.*", "https://archive.org/details/historiadelavill01arzn"),
    (r"Arzáns, Historia de Potosí 2,.*", "https://archive.org/details/historiadelavill02arzn"),
    (r"Arzáns, Historia de Potosí 3,.*", "https://archive.org/details/historiadelavill03arzn"),
    (r"Meléndez 1681.*", "https://archive.org/details/tesoros-verdaderos-de-las-indias-en-la-historia-de-la-gran-provincia-de-san-ivan"),
    (r"Esquivel y Navia, pp\. 164\-165", "https://archive.org/details/noticias-cronologicas-del-cuzco-gobierno-incasico-y-primer-siglo-de-la-conquista"),
    (r"Muñoz Camargo, Historia de Tlaxcala.*", "https://archive.org/details/munoz-camargo-diego-historia-de-tlaxcala"),
    (r"Alegre 1841.*", "https://archive.org/details/historiadelacomp01aleg"),
    (r"Colín & Pastells, Labor evangélica 2.*", "https://archive.org/details/laborevangelicam02coli"),
    (r"Herschel 1847, pp\. 34\-35.*", "https://archive.org/details/resultsofastron00hers"),
    (r"Acosta, Historia natural y moral.*", "https://archive.org/details/historianatural01acosrich"),
    (r"Yahya b\. al\-Qasim, Sirat Abi Tayr.*", "https://raw.githubusercontent.com/OpenITI/0700AH/master/data/0700YahyaIbnQasimIbnYahya/0700YahyaIbnQasimIbnYahya.SiratAbiTayr/0700YahyaIbnQasimIbnYahya.SiratAbiTayr.Zaydiyya0000299-ara1"),
    (r"al\-Jurmuzi, al\-Jawhara al\-munira 2.*", "https://raw.githubusercontent.com/OpenITI/1100AH/master/data/1077Jurmuzi/1077Jurmuzi.JawharaMunira/1077Jurmuzi.JawharaMunira.Zaydiyya0000388-ara1"),
    (r"Yahya b\. al\-Husayn, Bahjat al\-zaman.*", "https://raw.githubusercontent.com/OpenITI/1100AH/master/data/1100YahyaIbnQasim/1100YahyaIbnQasim.BahjatZaman/1100YahyaIbnQasim.BahjatZaman.Zaydiyya0000094-ara1.completed"),
    (r"Yusuf b\. Yahya al\-San'ani, Nasmat al\-sahar 3.*", "https://archive.org/details/nasmatalsahar3"),
    (r"al\-Dhahabi, continuation of al\-Ibar.*", "https://github.com/OpenITI/0750AH/tree/master/data/0748Dhahabi"),
    (r"al\-Maqrizi, al\-Suluk.*", "https://github.com/OpenITI/0850AH/tree/master/data/0845Maqrizi"),
    (r"Hong Hao, Songmo jiwen xu", "https://zh.wikisource.org/wiki/%E6%9D%BE%E6%BC%A0%E7%B4%80%E8%81%9E%E7%BA%8C"),
    (r"Songshi 432", "https://zh.wikisource.org/wiki/%E5%AE%8B%E5%8F%B2/%E5%8D%B7432"),
    (r"Xu zizhi tongjian changbian 192", "https://zh.wikisource.org/wiki/%E7%BA%8C%E8%B3%87%E6%B2%BB%E9%80%9A%E9%91%91%E9%95%B7%E7%B7%A8/%E5%8D%B7192"),
    (r"Xu zizhi tongjian changbian 217", "https://zh.wikisource.org/wiki/%E7%BA%8C%E8%B3%87%E6%B2%BB%E9%80%9A%E9%91%91%E9%95%B7%E7%B7%A8/%E5%8D%B7217"),
    (r"Xu zizhi tongjian changbian 468", "https://zh.wikisource.org/wiki/%E7%BA%8C%E8%B3%87%E6%B2%BB%E9%80%9A%E9%91%91%E9%95%B7%E7%B7%A8/%E5%8D%B7468"),
    (r"John Skylitzes, Synopsis \(tr\. Wortley 2010\)", "https://doi.org/10.1017/CBO9780511779657"),
    (r"Schreiner, Die byzantinischen Kleinchroniken 65\.23", "https://archive.org/details/kleinchroniken3"),
    (r"Schreiner, Die byzantinischen Kleinchroniken \d+\.\d+", "https://archive.org/details/kleinchroniken1"),
    (r"Ba Makhrama, Qiladat al-nahr", "https://github.com/OpenITI/0950AH/tree/master/data/0947BamakhramaHimyari/0947BamakhramaHimyari.QiladatNahr"),
    (r"Jalal Munajjim Yazdi, Tarikh-i Abbasi, p\. 269", "https://archive.org/details/TarikhEAbbasiYaRoznamaEMullaJalal-MullaJalaluddinMuhammadMunajjimYazdiFarsi"),
    (r"Ishaq al-Tabari, Tarikh San'a", "https://raw.githubusercontent.com/OpenITI/0450AH/master/data/0450IshaqTabari/0450IshaqTabari.TarikhSanca/0450IshaqTabari.TarikhSanca.Masaha004117-ara1"),
    (r"our calculation \(persia_1604\.py\)", "https://github.com/guillochon/guest-stars/blob/main/research/persia_1604.py"),
    (r"our calculation \(sanaa_1006\.py\)", "https://github.com/guillochon/guest-stars/blob/main/research/sanaa_1006.py"),
    (r"our calculation \(cross_1572\.py\)", "https://github.com/guillochon/guest-stars/blob/main/research/cross_1572.py"),
    (r"Sofia First Chronicle 6839", "https://archive.org/details/5_20241122_202411"),
    (r"Novgorod First Chronicle 1331", "https://archive.org/details/chronicleofnovgo00michrich"),
    (r"New Chronicler, ch\. \d+", "https://archive.org/details/14-1_20241124"),
    (r"Novgorod Fourth Chronicle 6890", "https://archive.org/details/4_20241122"),
    (r"Pskov chronicle", "https://archive.org/details/4_20241122"),
    (r"West Russian chronicles, PSRL 35", "https://archive.org/details/1980-.-35.-.-1980"),
    (r"Agraz 1671", "https://archive.org/details/bub_gb_g-wKeDmzh6MC"),
    (r"Palazzi 1688, col\. 659", "https://archive.org/details/bub_gb_UIuCm2WLGZEC"),
    (r"Wilkins 1794", "https://archive.org/details/jstor-106912"),
    (r"Maskelyne 1794", "https://archive.org/details/jstor-106913"),
    (r"Tycho Brahe, Opera omnia 7, p\. 236", "https://archive.org/details/operaomniaedidit07brahuoft"),
    (r"Nu'aym b\. Hammad, Kitab al-Fitan", "https://raw.githubusercontent.com/OpenITI/0250AH/master/data/0228IbnHammadKhuzaci/0228IbnHammadKhuzaci.Fitan/0228IbnHammadKhuzaci.Fitan.JK000025-ara1"),
    (r"Yazdi 2014", "https://doi.org/10.1177/002182861404500104"),
    (r"Goldschmidt 1856", "https://archive.org/details/cosmosrevueencyc08scie"),
    (r"du Hamel 1701, pp\. 393-395", "https://archive.org/details/historia00hamegoog"),
    (r"Ibn Asakir, Tarikh Dimashq", "https://github.com/OpenITI/0575AH/tree/master/data/0571IbnCasakir/0571IbnCasakir.TarikhDimashq"),
    (r"Stephen of Taron, Universal History, book 3", "https://archive.org/details/IA41550422_0048"),
    (r"Selaniki, Tarih, p\. 115", "https://archive.org/details/selaniki-mustafa-efendi-tarih-i-selaniki-1"),
    (r"our calculation \(daytime_planets\.py\)", "https://github.com/guillochon/guest-stars/blob/main/research/daytime_planets.py"),
    (r"Zhang Duanyi, Gui'er ji", "https://zh.wikisource.org/wiki/%E8%B2%B4%E8%80%B3%E9%9B%86"),
    (r"Shanxi tongzhi 163", "https://zh.wikisource.org/wiki/%E5%B1%B1%E8%A5%BF%E9%80%9A%E5%BF%97_(%E5%9B%9B%E5%BA%AB%E5%85%A8%E6%9B%B8%E6%9C%AC)/%E5%8D%B7163"),
    (r"Huguang tongzhi 1", "https://zh.wikisource.org/wiki/%E6%B9%96%E5%BB%A3%E9%80%9A%E5%BF%97_(%E5%9B%9B%E5%BA%AB%E5%85%A8%E6%9B%B8%E6%9C%AC)/%E5%8D%B7001"),
    (r"Pingré 1784, pp\. (?P<p>\d+)-\d+", "https://archive.org/details/comtographieou02ping/page/{p}"),
    (r"McIntyre 1949, p\. \d+", "https://assa.saao.ac.za/wp-content/uploads/sites/23/2015/01/Comets-in-old-Cape-Records.pdf"),
    (r"Pingré 1784, p\. (?P<p>\d+)", "https://archive.org/details/comtographieou02ping/page/{p}"),
    (r"Sangang shilüe 1", "https://zh.wikisource.org/wiki/%E4%B8%89%E5%B2%A1%E8%AD%98%E7%95%A5/%E5%8D%B701"),
    (r"Sangang shilüe 2", "https://zh.wikisource.org/wiki/%E4%B8%89%E5%B2%A1%E8%AD%98%E7%95%A5/%E5%8D%B702"),
    (r"Sangang shilüe 8", "https://zh.wikisource.org/wiki/%E4%B8%89%E5%B2%A1%E8%AD%98%E7%95%A5/%E5%8D%B708"),
    (r"Sangang shilüe 4", "https://zh.wikisource.org/wiki/%E4%B8%89%E5%B2%A1%E8%AD%98%E7%95%A5/%E5%8D%B704"),
    (r"Sangang shilüe 5", "https://zh.wikisource.org/wiki/%E4%B8%89%E5%B2%A1%E8%AD%98%E7%95%A5/%E5%8D%B705"),
    (r"Sangang shilüe 7", "https://zh.wikisource.org/wiki/%E4%B8%89%E5%B2%A1%E8%AD%98%E7%95%A5/%E5%8D%B707"),
    (r"Kyuyo 14", "https://zh.wikisource.org/wiki/%E7%90%83%E9%99%BD%E8%A8%98%E4%BA%8B/%E5%8D%B7%E4%B9%8B%E5%8D%81%E5%9B%9B"),
    (r"Kyuyo 20", "https://zh.wikisource.org/wiki/%E7%90%83%E9%99%BD%E8%A8%98%E4%BA%8B/%E5%8D%B7%E4%B9%8B%E4%BA%8C%E5%8D%81"),
    (r"Kyuyo 21", "https://zh.wikisource.org/wiki/%E7%90%83%E9%99%BD%E8%A8%98%E4%BA%8B/%E5%8D%B7%E4%B9%8B%E4%BA%8C%E5%8D%81%E4%B8%80"),
    (r"Gujin tushu jicheng, Zhifang dian 39", "https://zh.wikisource.org/wiki/%E6%AC%BD%E5%AE%9A%E5%8F%A4%E4%BB%8A%E5%9C%96%E6%9B%B8%E9%9B%86%E6%88%90/%E6%96%B9%E8%BC%BF%E5%BD%99%E7%B7%A8/%E8%81%B7%E6%96%B9%E5%85%B8/%E7%AC%AC0039%E5%8D%B7"),
    (r"Gujin tushu jicheng, Zhifang dian 92", "https://zh.wikisource.org/wiki/%E6%AC%BD%E5%AE%9A%E5%8F%A4%E4%BB%8A%E5%9C%96%E6%9B%B8%E9%9B%86%E6%88%90/%E6%96%B9%E8%BC%BF%E5%BD%99%E7%B7%A8/%E8%81%B7%E6%96%B9%E5%85%B8/%E7%AC%AC0092%E5%8D%B7"),
    (r"Gujin tushu jicheng, Zhifang dian 108", "https://zh.wikisource.org/wiki/%E6%AC%BD%E5%AE%9A%E5%8F%A4%E4%BB%8A%E5%9C%96%E6%9B%B8%E9%9B%86%E6%88%90/%E6%96%B9%E8%BC%BF%E5%BD%99%E7%B7%A8/%E8%81%B7%E6%96%B9%E5%85%B8/%E7%AC%AC0108%E5%8D%B7"),
    (r"Gujin tushu jicheng, Zhifang dian 272", "https://zh.wikisource.org/wiki/%E6%AC%BD%E5%AE%9A%E5%8F%A4%E4%BB%8A%E5%9C%96%E6%9B%B8%E9%9B%86%E6%88%90/%E6%96%B9%E8%BC%BF%E5%BD%99%E7%B7%A8/%E8%81%B7%E6%96%B9%E5%85%B8/%E7%AC%AC0272%E5%8D%B7"),
    (r"al\-Isami, Samt al\-nujum", "https://raw.githubusercontent.com/OpenITI/1125AH/master/data/1111CabdMalikCasimi/1111CabdMalikCasimi.SamtNujum/1111CabdMalikCasimi.SamtNujum.Shamela0006617-ara1.completed"),
    (r"Ibn Nazif, al\-Tarikh al\-Mansuri", "https://raw.githubusercontent.com/OpenITI/0650AH/master/data/0650IbnNazifHamawi/0650IbnNazifHamawi.TarikhMansuri/0650IbnNazifHamawi.TarikhMansuri.Shamela0006607-ara1.completed"),
    (r"al\-Malati, Nayl al\-amal", "https://raw.githubusercontent.com/OpenITI/0925AH/master/data/0920IbnKhalilZaynDinMalati/0920IbnKhalilZaynDinMalati.NaylAmal/0920IbnKhalilZaynDinMalati.NaylAmal.Sham19Y0017097-ara1.completed"),
    (r"Ibn al-Dayba, al-Fadl al-mazid(?:[, ].*)?", "https://archive.org/details/BBib-Alex-06163/page/n318"),
    (r"al\-Aydarus, al\-Nur al\-safir", "https://raw.githubusercontent.com/OpenITI/1050AH/master/data/1038CabdQadirCaydarus/1038CabdQadirCaydarus.TarikhNurSafir/1038CabdQadirCaydarus.TarikhNurSafir.JK000418-ara1"),
    (r"al\-San'ani, Tarikh al\-Yaman", "https://raw.githubusercontent.com/OpenITI/1150AH/master/data/1147CabdAllahSancani/1147CabdAllahSancani.TarikhYaman/1147CabdAllahSancani.TarikhYaman.JK001483-ara1"),
    (r"Yahya b\. al\-Husayn, Bahjat al\-zaman", "https://raw.githubusercontent.com/OpenITI/1100AH/master/data/1100YahyaIbnQasim/1100YahyaIbnQasim.BahjatZaman/1100YahyaIbnQasim.BahjatZaman.Zaydiyya0000094-ara1.completed"),
    (r"Katib Chelebi, Kashf al\-zunun", "https://raw.githubusercontent.com/OpenITI/1075AH/master/data/1067HajjiKhalifa/1067HajjiKhalifa.KashfZunun/1067HajjiKhalifa.KashfZunun.JK000468-ara1"),
    (r"al\-Yunini, Dhayl Mir'at al\-zaman", "https://raw.githubusercontent.com/OpenITI/0750AH/master/data/0726Yunini/0726Yunini.DhaylMiratZaman/0726Yunini.DhaylMiratZaman.Shamela0012722-ara1.completed"),
    (r"al\-Jurmuzi, al\-Nubdha al\-mushira", "https://raw.githubusercontent.com/OpenITI/1100AH/master/data/1077Jurmuzi/1077Jurmuzi.NubdhaMushira/1077Jurmuzi.NubdhaMushira.Zaydiyya0000093-ara1"),
    (r"al\-Khazraji, al\-Uqud al\-lu'lu'iyya", "https://raw.githubusercontent.com/OpenITI/0825AH/master/data/0812CaliKhazraji/0812CaliKhazraji.CuqudLuluiyya/0812CaliKhazraji.CuqudLuluiyya.Shamela0009233-ara1.completed"),
    (r"Stojanović 1927", "https://archive.org/details/stari-srpski-rodoslovi-i-letopisi"),
    (r"Arakel of Tabriz, tr\. Bournoutian 2010", "https://archive.org/details/arakel-of-tabriz-2010-bournoutian"),
    (r"Aristakes of Lastivert, History", "https://archive.org/details/AristakesLastivertsisHistory"),
    (r"Zakaria of Kanaker, tr\. Brosset 1876", "https://archive.org/details/collection-d-historiens-armeniens-1886-2-717"),
    (r"Zach 1803, pp\. 459\-466", "https://archive.org/details/bub_gb_Xp0AAAAAMAAJ"),
    (r"Chacornac 1855", "https://doi.org/10.1002/asna.18550402403"),
    (r"Chevalier \& Küstner 1911", "https://doi.org/10.1002/asna.19111890606"),
    (r"Hagen 1917", "https://scixplorer.org/abs/1917MNRAS..77..517H/abstract"),
    (r"al\-Ifrani, Nuzhat al\-hadi, tr\. Houdas 1889, p\. 263", "https://archive.org/details/dli.ministry.17967"),
    (r"Sule et al\. 2011", "https://doi.org/10.1002/asna.201011555"),
    (r"van Gent 2013", "https://arxiv.org/abs/1211.0467"),
    (r"our calculation from the orbit of C/1590 E1", "https://ssd-api.jpl.nasa.gov/sbdb.api?sstr=1590%20E1"),
    (r"our calculation from the orbit of C/1596 N1", "https://ssd-api.jpl.nasa.gov/sbdb.api?sstr=1596%20N1"),
    (r"Stone 1866", "https://doi.org/10.1093/mnras/27.2.57"),
    (r"Farquhar 1866", "https://doi.org/10.2475/ajs.s2-42.124.79"),
    (r"Walter 1867", "https://doi.org/10.1093/mnras/27.9.316"),
    (r"Lynn 1866", "https://scixplorer.org/abs/1866AReg....4..310L/abstract"),
    (r"Flammarion 1885", "https://scixplorer.org/abs/1885LAstr...4..408F/abstract"),
    (r"Kepler, Opera omnia 2, ed\. Frisch 1859", "https://archive.org/details/joanniskeplerias02kepl"),
    (r"Grigor of Akner, History", "https://archive.org/details/GrigorAknertsisHistoryOfTheNationOfArchersmongols"),
    (r"Mkhitar of Ayrivank, Chronicle", "https://archive.org/details/AyrivanetsiChronologicalHistoryPart3"),
    (r"Smbat Sparapet, Chronicle", "https://archive.org/details/SmbatSparapetsChronicle"),
    (r"de Graaf 1958, p\. 62", "https://library.oapen.org/handle/20.500.12657/32194"),
    (r"Basset 1881", "https://archive.org/details/in.ernet.dli.2015.317244"),
    (r"Bruce 1790, vol\. 2, pp\. 440\-444", "https://archive.org/details/in.ernet.dli.2015.24925"),
    (r"Bruce 1790, vol\. 3, pp\. 24\-25", "https://archive.org/details/b33519031_0003"),
    (r"Orchiston \& Orchiston 2021", "https://ui.adsabs.harvard.edu/abs/2021JAHH...24..389O"),
    (r"Elias of Nisibis, Chronography", "https://archive.org/details/CSCO63"),
    (r"Gebre Sellassie, Chronicle of Menelik II.*", "https://archive.org/details/chronique-du-regne-de-menelik-ii-roi-des-rois-dethiopie"),
    (r"Sammlung von Natur- und Medicin-Geschichten, July 1719", "https://archive.org/details/s1id13657520"),
    (r"Sammlung von Natur- und Medicin-Geschichten, September 1719", "https://archive.org/details/s1id13657520"),
    (r"Sammlung von Natur- und Medicin-Geschichten, December 1720", "https://archive.org/details/s1id13657530"),
    (r"Sammlung von Natur- und Medicin-Geschichten, May 1721", "https://archive.org/details/s1id13657540"),
    (r"Sammlung von Natur- und Medicin-Geschichten, December 1722", "https://archive.org/details/s1id13657550"),
    (r"our calculation \(reread_records\.py\)", "https://github.com/guillochon/guest-stars/blob/main/research/reread_records.py"),
    (r"Mingshi 28, fallen stones", "https://zh.wikisource.org/wiki/%E6%98%8E%E5%8F%B2/%E5%8D%B728"),
    (r"Wanli Chongqing fuzhi", "https://zh.wikisource.org/wiki/%E8%90%AC%E6%9B%86%E9%87%8D%E6%85%B6%E5%BA%9C%E5%BF%97"),
    (r"Zuiwei lu, treatise 1", "https://zh.wikisource.org/wiki/%E7%BD%AA%E6%83%9F%E9%8C%84_(%E5%9B%9B%E9%83%A8%E5%8F%A2%E5%88%8A%E6%9C%AC)/%E5%BF%97%E5%8D%B7%E4%B8%80"),
    (r"Wu zazu 1", "https://zh.wikisource.org/wiki/%E4%BA%94%E9%9B%9C%E4%BF%8E/%E5%8D%B701"),
    (r"Yueshi bian 1", "https://zh.wikisource.org/wiki/%E9%96%B1%E4%B8%96%E7%B7%A8"),
    (r"Chibei outan 23", "https://zh.wikisource.org/wiki/%E6%B1%A0%E5%8C%97%E5%81%B6%E8%AB%87/%E5%8D%B7%E4%BA%8C%E5%8D%81%E4%B8%89"),
    (r"Chibei outan 5", "https://zh.wikisource.org/wiki/%E6%B1%A0%E5%8C%97%E5%81%B6%E8%AB%87/%E5%8D%B7%E4%BA%94"),
    (r"Fujian tongzhi 65", "https://zh.wikisource.org/wiki/%E7%A6%8F%E5%BB%BA%E9%80%9A%E5%BF%97_(%E5%9B%9B%E5%BA%AB%E5%85%A8%E6%9B%B8%E6%9C%AC)/%E5%8D%B765"),
    (r"Kyuyo kiji 24", "https://zh.wikisource.org/wiki/%E7%90%83%E9%99%BD%E8%A8%98%E4%BA%8B/%E5%8D%B7%E4%B9%8B%E4%BA%8C%E5%8D%81%E5%9B%9B"),
    (r"Documentos de Ultramar 3 \(1887\)", "https://archive.org/details/colecciondocument03seririch"),
    (r"Feuillée, Journal 1 \(1714\)", "https://archive.org/details/b30414623_0002"),
    (r"Feuillée, Journal 3 \(1725\)", "https://archive.org/details/b30414623_0005"),
    (r"Neue Welt-Bott no\. \d+", "https://archive.org/details/allerhandsolehra00stck"),
    (r"Pingré 1784, pp\. 46-47", "https://archive.org/details/comtographieou02ping"),
    (r"Neuhäuser et al\. 2025", "https://arxiv.org/abs/2512.13277"),
    (r"Seungjeongwon ilgi, 1661", "https://zh.wikisource.org/wiki/%E6%89%BF%E6%94%BF%E9%99%A2%E6%97%A5%E8%A8%98/%E9%A1%AF%E5%AE%97/%E4%BA%8C%E5%B9%B4/%E5%8D%81%E6%9C%88"),
    (r"Seungjeongwon ilgi, 1664", "https://zh.wikisource.org/wiki/%E6%89%BF%E6%94%BF%E9%99%A2%E6%97%A5%E8%A8%98/%E9%A1%AF%E5%AE%97/%E4%BA%94%E5%B9%B4/%E4%B9%9D%E6%9C%88"),
    (r"Hyeonjong sillok 2", "https://zh.wikisource.org/wiki/%E6%9C%9D%E9%AE%AE%E7%8E%8B%E6%9C%9D%E5%AF%A6%E9%8C%84/%E9%A1%AF%E5%AE%97%E5%AF%A6%E9%8C%84/%E4%BA%8C%E5%B9%B4"),
    (r"Hyeonjong sillok 5", "https://zh.wikisource.org/wiki/%E6%9C%9D%E9%AE%AE%E7%8E%8B%E6%9C%9D%E5%AF%A6%E9%8C%84/%E9%A1%AF%E5%AE%97%E5%AF%A6%E9%8C%84/%E4%BA%94%E5%B9%B4"),
    (r"Hyojong sillok 3", "https://zh.wikisource.org/wiki/%E6%9C%9D%E9%AE%AE%E7%8E%8B%E6%9C%9D%E5%AF%A6%E9%8C%84/%E5%AD%9D%E5%AE%97%E5%AF%A6%E9%8C%84/%E4%B8%89%E5%B9%B4"),
    (r"Blair & Robertson 18, pp\. 226-227", "https://archive.org/details/afk2830.0001.018.umich.edu"),
    (r"Ritter et al\. 2021", "https://arxiv.org/abs/2105.12384"),
    (r"Shao et al\. 2025", "https://arxiv.org/abs/2509.15792"),
    (r"Hoffmann 2019", "https://arxiv.org/abs/1910.05508"),
    (r"Du Halde 1735\b.*", "https://archive.org/details/gri_descriptiong04duha"),
    (r"Schiaparelli 1874", "https://scixplorer.org/abs/1874MmSSI...3A...1./abstract"),
    (r"our calculation \(jesuit_star_1690\.py\)", "https://github.com/guillochon/guest-stars/blob/main/research/jesuit_star_1690.py"),
    (r"Bond 1850.*", "https://doi.org/10.1086/100067"),
    (r"Venkateswaran et al\. 2026.*", "https://ui.adsabs.harvard.edu/abs/2026JAHH...29..645V/abstract"),
    (r"Orchiston et al\. 2026.*", "https://ui.adsabs.harvard.edu/abs/2026JAHH...29..609O/abstract"),
    (r"Bortle, Bright-Comet Chronicles.*", "https://www.icq.eps.harvard.edu/bortle.html"),
    (r"Gill 1880.*", "https://doi.org/10.1093/mnras/40.5.300"),
    (r"Todd 1880.*", "https://doi.org/10.1093/mnras/40.5.298"),
    (r"Morris 1880.*", "https://doi.org/10.1093/mnras/40.5.295"),
    (r"Finlay 1887.*", "https://doi.org/10.1093/mnras/47.5.303"),
    (r"Todd 1887.*", "https://doi.org/10.1093/mnras/47.5.305"),
    (r"Sheehan et al\. 2025.*", "https://ui.adsabs.harvard.edu/abs/2025JAHH...28..612S/abstract"),
    (r"Dutch newspaper of 30 November 1652.*", "https://resolver.kb.nl/resolve?urn=ddd:010633831:mpeg21:a0004"),
    (r"Dutch newspaper of 17 March 1654.*", "https://resolver.kb.nl/resolve?urn=ddd:010680532:mpeg21:a0006"),
    (r"Dutch newspaper of 16 March 1660.*", "https://resolver.kb.nl/resolve?urn=ddd:010680263:mpeg21:a0001"),
    (r"Dutch newspaper of 23 March 1660.*", "https://resolver.kb.nl/resolve?urn=ddd:010900217:mpeg21:a0001"),
    (r"Dutch newspaper of 27 February 1670.*", "https://resolver.kb.nl/resolve?urn=ddd:010926928:mpeg21:a0003"),
    (r"Dutch newspaper of 3 October 1673.*", "https://resolver.kb.nl/resolve?urn=ddd:010680300:mpeg21:a0001"),
    (r"Dutch newspaper of 16 May 1678.*", "https://resolver.kb.nl/resolve?urn=MMNHA02:164957045:mpeg21:a00001"),
    (r"Dutch newspaper of 1 June 1684.*", "https://resolver.kb.nl/resolve?urn=ddd:011225068:mpeg21:a0003"),
    (r"Dutch newspaper of 30 November 1868.*", "https://resolver.kb.nl/resolve?urn=ddd:010926487:mpeg21:a0024"),
    (r"Dutch newspaper of 7 December 1868.*", "https://resolver.kb.nl/resolve?urn=ddd:010141225:mpeg21:a0003"),
    (r"Dutch newspaper of 13 February 1891.*", "https://resolver.kb.nl/resolve?urn=ddd:010145085:mpeg21:a0075"),
    (r"Dutch newspaper of 21 January 1676.*", "https://resolver.kb.nl/resolve?urn=ddd:010927706:mpeg21:a0002"),
    (r"Dutch newspaper of 4 February 1676.*", "https://resolver.kb.nl/resolve?urn=MMNHA02:164944178:mpeg21:a00001"),
    (r"Dutch newspaper of 12 November 1686.*", "https://resolver.kb.nl/resolve?urn=ddd:011225616:mpeg21:a0004"),
    (r"Tamon-in diary, vol. 2.*", "https://dl.ndl.go.jp/pid/1207457/1/157"),
    (r"Gyokuyo 3 \(1169\).*", "https://dl.ndl.go.jp/pid/1920187/1/45"),
    (r"Gyokuyo 36 \(1181\).*", "https://dl.ndl.go.jp/pid/1920201/1/262"),
    (r"Kikki, Yowa 1.*", "https://dl.ndl.go.jp/pid/1236604/1/129"),
    (r"Satsukaiki", "https://dl.ndl.go.jp/pid/991114/1/195"),
    (r"Nochikagami 7.*", "https://dl.ndl.go.jp/pid/991114"),
    (r"Nochikagami 8.*", "https://dl.ndl.go.jp/pid/991115"),
    (r"Zokushi gusho, vol. 3.*", "https://dl.ndl.go.jp/pid/991110/1/141"),
    (r"Zokushi gusho, vol. 2.*", "https://dl.ndl.go.jp/pid/991109/1/45"),
    (r"Diary of Jinson 7.*", "https://dl.ndl.go.jp/pid/1155236/1/214"),
    (r"Oeiki", "https://dl.ndl.go.jp/pid/991114/1/30"),
    (r"our calculation \(newspaper_stars\.py\)", "https://github.com/guillochon/guest-stars/blob/main/research/newspaper_stars.py"),
    (r"our calculation \(star_enters_moon\.py\)", "https://github.com/guillochon/guest-stars/blob/main/research/star_enters_moon.py"),
    (r"Dai Nihon shiryo 2-5(,|$).*", "https://dl.ndl.go.jp/pid/3450176/1/392"),
    (r"Dai Nihon shiryo 12-2$", "https://dl.ndl.go.jp/pid/782851"),
    (r"Koji ruien, Tenbu 1.*", "https://dl.ndl.go.jp/pid/897569"),
    (r"our calculation \(hexagram_1006\.py\)", "https://github.com/guillochon/guest-stars/blob/main/research/hexagram_1006.py"),
    (r"Goryeosa 92", "https://zh.wikisource.org/wiki/%E9%AB%98%E9%BA%97%E5%8F%B2/%E5%8D%B7%E4%B9%9D%E5%8D%81%E4%BA%8C"),
    (r"Goryeosa jeoryo 2", "https://zh.wikisource.org/wiki/%E9%AB%98%E9%BA%97%E5%8F%B2%E7%AF%80%E8%A6%81/%E5%8D%B7%E4%BA%8C"),
    (r"our calculation \(guest_moon_1356\.py\)", "https://github.com/guillochon/guest-stars/blob/main/research/guest_moon_1356.py"),
    (r"Dai Nihon shiryo 6-27(,|$).*", "https://dl.ndl.go.jp/pid/3450573"),
    (r"Dai Nihon shiryo 8-2(,|$).*", "https://dl.ndl.go.jp/pid/3450584"),
    (r"Dai Nihon shiryo 8-5(,|$).*", "https://dl.ndl.go.jp/pid/3450587"),
    (r"Dai Nihon shiryo 8-8(,|$).*", "https://dl.ndl.go.jp/pid/3450590"),
    (r"Dai Nihon shiryo 12-4(,|$).*", "https://dl.ndl.go.jp/pid/782853"),
    (r"Dai Nihon shiryo 12-5(,|$).*", "https://dl.ndl.go.jp/pid/782854"),
    (r"Dai Nihon shiryo 12-13(,|$).*", "https://dl.ndl.go.jp/pid/782862"),
    (r"Dai Nihon shiryo 12-29(,|$).*", "https://dl.ndl.go.jp/pid/3450649"),
    (r"Dai Nihon yashi.*", "https://dl.ndl.go.jp/pid/1173149"),
    (r"our calculation \(takasuke\.py\)", "https://github.com/guillochon/guest-stars/blob/main/research/takasuke.py"),
    (r"Diary of Mibu Takasuke", "https://dl.ndl.go.jp/pid/3450649"),
    (r"Diary of Gien", "https://dl.ndl.go.jp/pid/782862"),
    (r"Diary of the Yoshida family", "https://dl.ndl.go.jp/pid/3450573"),
    (r"Diary of Kanroji Chikanaga", "https://dl.ndl.go.jp/pid/3450590"),
    (r"Seonjo sujeong sillok 37/6", "https://zh.wikisource.org/wiki/%E6%9C%9D%E9%AE%AE%E7%8E%8B%E6%9C%9D%E5%AF%A6%E9%8C%84/%E5%AE%A3%E7%A5%96%E4%BF%AE%E6%AD%A3%E5%AF%A6%E9%8C%84/%E4%B8%89%E5%8D%81%E4%B8%83%E5%B9%B4"),
    (r"our calculation \(venus_1604\.py\)", "https://github.com/guillochon/guest-stars/blob/main/research/venus_1604.py"),
    (r"Yi I, Gyeongyeon ilgi", "https://zh.wikisource.org/wiki/%E6%A0%97%E8%B0%B7%E5%85%88%E7%94%9F%E5%85%A8%E6%9B%B8/%E5%8D%B7%E4%BA%8C%E5%8D%81%E4%B9%9D"),
    (r"Seonjo sujeong sillok 5/10", "https://zh.wikisource.org/wiki/%E6%9C%9D%E9%AE%AE%E7%8E%8B%E6%9C%9D%E5%AF%A6%E9%8C%84/%E5%AE%A3%E7%A5%96%E4%BF%AE%E6%AD%A3%E5%AF%A6%E9%8C%84/%E4%BA%94%E5%B9%B4"),
    (r"Ko Bong jip, appendix 1", "https://zh.wikisource.org/wiki/%E9%AB%98%E5%B3%AF%E9%9B%86/%E9%99%84%E9%8C%84%E5%8D%B7%E4%B8%80"),
    (r"Green & Stephenson 2003", "https://arxiv.org/abs/astro-ph/0301603"),
    (r"Seungjeongwon ilgi \(Yeongjo\) 35/.*", "https://zh.wikisource.org/wiki/%E6%89%BF%E6%94%BF%E9%99%A2%E6%97%A5%E8%A8%98/%E8%8B%B1%E7%A5%96/%E4%B8%89%E5%8D%81%E4%BA%94%E5%B9%B4/%E5%8D%81%E4%BA%8C%E6%9C%88"),
    (r"Seungjeongwon ilgi \(Sukjong\) 28/.*", "https://zh.wikisource.org/wiki/%E6%89%BF%E6%94%BF%E9%99%A2%E6%97%A5%E8%A8%98/%E8%82%85%E5%AE%97/%E4%BA%8C%E5%8D%81%E5%85%AB%E5%B9%B4/%E4%B8%89%E6%9C%88"),
    (r"Kyuyo 7.*", "https://zh.wikisource.org/wiki/%E7%90%83%E9%99%BD%E8%A8%98%E4%BA%8B/%E5%8D%B7%E4%B9%8B%E4%B8%83"),
    (r"Uno et al\. 2026.*", "https://arxiv.org/abs/2607.19705"),
    (r"Luo et al\. 2026 \(G7.*", "https://arxiv.org/abs/2605.03540"),
    (r"Joseon wangjo sillok \(Yeongjo\) 35/.*", "https://zh.wikisource.org/wiki/%E6%9C%9D%E9%AE%AE%E7%8E%8B%E6%9C%9D%E5%AF%A6%E9%8C%84/%E8%8B%B1%E7%A5%96%E5%AF%A6%E9%8C%84/%E4%B8%89%E5%8D%81%E4%BA%94%E5%B9%B4"),
    (r"Joseon wangjo sillok \(Sukjong\) 28/3/.*", "https://zh.wikisource.org/wiki/%E6%9C%9D%E9%AE%AE%E7%8E%8B%E6%9C%9D%E5%AF%A6%E9%8C%84/%E8%82%85%E5%AE%97%E5%AF%A6%E9%8C%84/%E4%BA%8C%E5%8D%81%E5%85%AB%E5%B9%B4"),
    (r"our calculation \(tianjun_1759\.py\).*", "https://github.com/guillochon/guest-stars/blob/main/research/tianjun_1759.py"),
    (r"Hoffmann, Vogt & Protte 2020", "https://doi.org/10.1002/asna.202013682"),
    (r"Yang & Hoffmann 2024", "https://doi.org/10.1088/1674-4527/ad89aa"),
    (r"Zhao, Strom & Jiang 2006", "https://doi.org/10.1088/1009-9271/6/5/17"),
    (r"Stephenson & Green 2009\b.*", "https://doi.org/10.1177/002182860904000104"),
    (r"Kronk 1999", "https://scixplorer.org/abs/1999ccc..book.....K/abstract"),
    (r"Ho 1962 nos?\.? [\d*, ]+", "https://doi.org/10.1016/0083-6656(62)90007-7"),
    (r"Celestino Solís & Reyes García 1992(, [\d\u2013-]+)?", "https://archive.org/details/analesdetecamach0000unse"),
    (r"Chimalpahin 1997(, [\d\u2013-]+)?", "https://archive.org/details/codexchimalpahin0001chim"),
    (r"Doukas, Historia \(Magoulias 1975, pp?\. [\d\u2013-]+\)", "https://archive.org/details/declinefallofbyz0000douk"),
    (r"Newton 1972(, pp?\. [\d\u2013, -]+)?", "https://archive.org/details/trent_0116301280545"),
    (r"Philippides 1980", "https://archive.org/details/fallofbyzantine00gerg"),
    (r"Schove 1984", "https://archive.org/details/chronologyofecli0000scho"),
    (r"Stephenson & Walker 1985", "https://archive.org/details/halleyscometinhi0000unse"),
    (r"Robbins & Westmoreland 1991", "https://doi.org/10.1016/0364-9229(91)90017-F"),
    (r"Triantafyllou et al\. 2023", "https://doi.org/10.1007/s11069-022-05736-7"),
    (r"Stephenson 2013(, pp?\. [\d\u2013, -]+)?", "https://doi.org/10.1353/ks.2013.0006"),
    (r"Stephenson 2014(, pp?\. [\d\u2013, -]+)?", "https://doi.org/10.1353/ks.2014.a594897"),
    (r"Ho 1964(,? (?:nos?\.|p\.) [\divx., ]+)?", "https://doi.org/10.2307/597100"),
    (r"Hasegawa 1980( nos?\.? [\d, ]+)?", "https://doi.org/10.1016/0083-6656(80)90005-7"),
    (r"Cook 1999\b.*", "https://doi.org/10.1177/002182869903000203"),
    (r"Dall'Olmo 1978\b.*", "https://doi.org/10.1177/002182867800900204"),
    (r"Imoto & Hasegawa 1958\b.*", "https://ui.adsabs.harvard.edu/abs/1958SCoA....2..131I"),
    (r"Rada & Stephenson 1992\b.*", "https://ui.adsabs.harvard.edu/abs/1992QJRAS..33....5R"),
    (r"Yau et al\. 1994\b.*", "https://doi.org/10.1111/j.1945-5100.1994.tb01101.x"),
    (r"Yeomans 1981\b.*", "https://doi.org/10.1016/0019-1035(81)90198-6"),
    (r"Jenniskens 1995\b.*", "https://ui.adsabs.harvard.edu/abs/1995A%26A...295..206J"),
    (r"Marvin 1992\b.*", "https://doi.org/10.1111/j.1945-5100.1992.tb01056.x"),
    (r"Marvin 2006\b.*", "https://doi.org/10.1144/GSL.SP.2006.256.01.02"),
    (r"Gounelle 2006\b.*", "https://doi.org/10.1144/GSL.SP.2006.256.01.03"),
    (r"Hattori et al\. 2019\b.*", "https://doi.org/10.1093/mnras/stz1401"),
    (r"Siscoe 1978\b.*", "https://doi.org/10.1029/EO059i012p00994"),
    (r"Halley 1716\b.*", "https://doi.org/10.1098/rstl.1714.0050"),
    (r"Kataoka & Iwahashi 2017\b.*", "https://doi.org/10.1002/2017SW001690"),
    (r"Hayakawa et al\. 2017 \(Zuqnin\)", "https://doi.org/10.1093/pasj/psw128"),
    (r"Hayakawa et al\. 2017 \(990s\)", "https://doi.org/10.1007/s11207-016-1039-2"),
    (r"Hayakawa et al\. 2017 no\. A\d+", "https://doi.org/10.1093/pasj/psx087"),
    (r"Hayakawa et al\. 2017\b.*", "https://doi.org/10.3847/2041-8213/aa9661"),
    (r"Green & Boardsen 2006\b.*", "https://doi.org/10.1016/j.asr.2005.08.054"),
    (r"Hayakawa et al\. 2016\b.*", "https://doi.org/10.1093/pasj/psw097"),
    (r"Vaquero et al\. 2008\b.*", "https://doi.org/10.1029/2007JA012943"),
    (r"Hayakawa et al\. 2018\b.*", "https://doi.org/10.3847/1538-4357/aaca40"),
    (r"Love 2018\b.*", "https://doi.org/10.1002/2017SW001795"),
    (r"Capron 1883\b.*", "https://doi.org/10.1080/14786448308627358"),
    (r"Stothers 1984b\b.*", "https://doi.org/10.1126/science.224.4654.1191"),
    (r"Stothers 1984\b.*", "https://doi.org/10.1038/307344a0"),
    (r"Sigl et al\. 2015\b.*", "https://doi.org/10.1038/nature14565"),
    (r"Preiser-Kapeller & Kislinger 2022\b.*", "https://doi.org/10.1553/medievalworlds_no17_2022s3"),
    (r"Thordarson & Self 2003\b.*", "https://doi.org/10.1029/2001JD002042"),
    (r"Symons 1888\b.*", "https://archive.org/details/eruptionofkrakat00roya"),
    (r"de Groot 1969\b.*", "https://ui.adsabs.harvard.edu/abs/1969BAN....20..225D"),
    (r"Shara et al\. 1985\b.*", "https://doi.org/10.1086/163296"),
    (r"Boulliau 1667\b.*", "https://archive.org/details/jstor-101207"),
    (r"Packer 1893\b.*", "https://ui.adsabs.harvard.edu/abs/1893JBAA....4...96P"),
    (r"Packer 1894\b.*", "https://ui.adsabs.harvard.edu/abs/1894JBAA....4..364P"),
    (r"Shackleton 1894\b.*", "https://ui.adsabs.harvard.edu/abs/1894JBAA....4..215S"),
    (r"Chandler 1893\b.*", "https://doi.org/10.1086/101922"),
    (r"Mukai et al\. 1990\b.*", "https://doi.org/10.1093/mnras/245.3.385"),
    (r"Harrington 2026\b.*", "https://doi.org/10.1177/00218286251388662"),
    (r"Carter 2025\b.*", "https://doi.org/10.1177/00218286241294046"),
    (r"our calculation \(kes75_1523\.py\)", "https://github.com/guillochon/guest-stars/blob/main/research/kes75_1523.py"),
    (r"Seungjeongwon ilgi\b.*", "https://en.wikipedia.org/wiki/Seungjeongwon_ilgi"),
    (r"Strom et al\. 2012\b.*", "https://arxiv.org/abs/1110.5970"),
    (r"Stephenson & Yau 1987\b.*", "https://adsabs.harvard.edu/full/1987QJRAS..28..431S"),
    (r"Stephenson 1971\b.*", "https://adsabs.harvard.edu/full/1971ApL.....9...81S"),
    (r"Wang et al\. 1986\b.*", "https://adsabs.harvard.edu/full/1986HiA.....7..583W"),
    (r"Reynolds et al\. 2018\b.*", "https://doi.org/10.3847/1538-4357/aab3d3"),
    (r"Stephenson 1976\b.*", "https://adsabs.harvard.edu/full/1976QJRAS..17..121S"),
    (r"Stephenson 1968\b.*", "https://adsabs.harvard.edu/full/1968MNRAS.141...69S"),
    (r"Hertzog 1986\b.*", "https://adsabs.harvard.edu/full/1986Obs...106...38H"),
    (r"Hagen 1903\b.*", "https://doi.org/10.1086/141026"),
    (r"our calculation \(yellow_star_396\.py\)", "https://github.com/guillochon/guest-stars/blob/main/research/yellow_star_396.py"),
    (r"Kepler 1604\b.*", "https://archive.org/details/joanniskeplerias02kepl"),
    (r"Farkas & Zsoldos 2007\b.*", "https://adsabs.harvard.edu/full/2007JHA....38..477F"),
    (r"Baade 1945\b.*", "https://doi.org/10.1086/144761"),
    (r"Baade 1943\b.*", "https://doi.org/10.1086/144505"),
    (r"Hinse et al\. 2023\b.*", "https://doi.org/10.3389/fspas.2023.1255481"),
    (r"Sparavigna 2017\b.*", "https://arxiv.org/abs/1712.04532"),
    (r"de Angelis & Broccio 2021\b.*", "https://doi.org/10.3390/universe7110430"),
    (r"Lynn 1884\b.*", "https://adsabs.harvard.edu/full/1884Obs.....7...75L"),
    (r"our calculation \(kepler_star_1602\.py\)", "https://github.com/guillochon/guest-stars/blob/main/research/kepler_star_1602.py"),
    (r"Botley 1969b", "https://ui.adsabs.harvard.edu/abs/1969JBAA...79..474B/abstract"),
    (r"Stratford 2019", "https://ui.adsabs.harvard.edu/abs/2019JBAA..129..368S/abstract"),
    (r"Stephenson & Green 2003\b.*", "https://ui.adsabs.harvard.edu/abs/2003JAHH....6...46S/abstract"),
    (r"Monck 1892", "https://ui.adsabs.harvard.edu/abs/1892JBAA....3...86M/abstract"),
    (r"Teames 2002", "https://ui.adsabs.harvard.edu/abs/2002JAVSO..31...54T/abstract"),
    (r"Schaefer 2013", "https://arxiv.org/abs/1306.6933"),
    (r"Kiminki et al\. 2016", "https://arxiv.org/abs/1609.00362"),
    (r"Tractus de ecclesia S\. Petri Aldenburgensi", "https://ui.adsabs.harvard.edu/abs/2003JAHH....6...46S/abstract"),
    (r"Montanari 1671", "https://archive.org/details/bim_eighteenth-century_philosophical-transacti_royal-society-great-bri_1732_1"),
    (r"Cassini 1671", "https://archive.org/details/bim_eighteenth-century_philosophical-transacti_royal-society-great-bri_1732_1"),
    (r"Pigott 1786", "https://archive.org/details/s3id13654410"),
    (r"our calculation \(montanari_argo\.py\)", "https://github.com/guillochon/guest-stars/blob/main/research/montanari_argo.py"),
    (r"Shylaja 2019", "https://www.currentscience.ac.in/Volumes/116/08/1430.pdf"),
    (r"Shylaja 2026", "https://doi.org/10.1007/s12036-026-10162-3"),
    (r"K\. 139, Tuol Neak Ta Nonol stela", "https://dharmalekha.info/texts/INSCIK00139"),
    (r"Jayadeva, Candraloka\b.*", "https://archive.org/details/dli.bengal.10689.3249"),
    (r"Appayya Dikshita, Kuvalayananda\b.*", "https://archive.org/details/kuvalayanandaappayyadikshitchandralokajayadevaed.wasudevlaxmanshastripaniskarnirnaya1918"),
    (r"Sarma, Descriptive Catalogue of Indian Astronomical Instruments\b.*", "https://srsarma.in/catalogue.php"),
    (r"Epigraphia Indica 7, no\. 14F", "https://whatisindia.com/inscriptions/epigraphica_indica/vol7_1902-03/hultzsch11.html"),
    (r"our calculation \(venur_1604\.py\)", "https://github.com/guillochon/guest-stars/blob/main/research/venur_1604.py"),
    (r"Hertzog 1984", "https://doi.org/10.1093/mnras/209.3.533"),
    (r"Angulo et al. 2026", "https://scixplorer.org/abs/2026AAS...24725606A/abstract"),
    (r"Schaefer et al. 2022 \(KT Eri\)", "https://arxiv.org/abs/2210.10448"),
    (r"Martins et al. 2025", "https://periodicos.ufes.br/astronomia/article/view/47464"),
    (r"Filipović et al. 2021", "https://arxiv.org/abs/2105.02119"),
    (r"Filipović et al. 2022", "https://arxiv.org/abs/2206.00392"),
    (r"Abt & Fountain 2018", "https://doi.org/10.1088/1674-4527/18/4/37"),
    (r"Lundmark 1921 \(AG Pegasi\)", "https://ui.adsabs.harvard.edu/abs/1921AN....213...93L/abstract"),
    (r"Kenyon et al. 1993", "https://doi.org/10.1086/116749"),
    (r"Skopal et al. 2017 \(AG Pegasi\)", "https://arxiv.org/abs/1705.00076"),
    (r"Leibowitz & Formiggini 2006", "https://arxiv.org/abs/astro-ph/0512284"),
    (r"Munari et al. 2015 \(BF Cygni\)", "https://www.astronomerstelegram.org/?read=7013"),
    (r"Skopal et al. 1997", "https://doi.org/10.1093/mnras/292.3.703"),
    (r"Salimbene, Cronica.*", "https://archive.org/details/monumentagermani32pert"),
    (r"Goldstein & Ho 1965", "https://doi.org/10.1086/109812"),
    (r"Jiang & Zhao 2007", "https://doi.org/10.1088/1009-9271/7/2/17"),
    (r"Xu zizhi tongjian changbian 86", "https://zh.wikisource.org/wiki/%E7%BA%8C%E8%B3%87%E6%B2%BB%E9%80%9A%E9%91%91%E9%95%B7%E7%B7%A8_%28%E5%9B%9B%E5%BA%AB%E5%85%A8%E6%9B%B8%E6%9C%AC%29/%E5%8D%B7086"),
    (r"Xu zizhi tongjian changbian 63", "https://zh.wikisource.org/wiki/%E7%BA%8C%E8%B3%87%E6%B2%BB%E9%80%9A%E9%91%91%E9%95%B7%E7%B7%A8/%E5%8D%B7063"),
    (r"Gyokuyo 3", "https://doi.org/10.1086/109812"),
    (r"Gujin tushu jicheng, Shuzheng dian 55", "https://zh.wikisource.org/wiki/%E6%AC%BD%E5%AE%9A%E5%8F%A4%E4%BB%8A%E5%9C%96%E6%9B%B8%E9%9B%86%E6%88%90/%E6%9B%86%E8%B1%A1%E5%BD%99%E7%B7%A8/%E5%BA%B6%E5%BE%B5%E5%85%B8/%E7%AC%AC055%E5%8D%B7"),
    (r"Gujin tushu jicheng, Shuzheng dian 56", "https://zh.wikisource.org/wiki/%E6%AC%BD%E5%AE%9A%E5%8F%A4%E4%BB%8A%E5%9C%96%E6%9B%B8%E9%9B%86%E6%88%90/%E6%9B%86%E8%B1%A1%E5%BD%99%E7%B7%A8/%E5%BA%B6%E5%BE%B5%E5%85%B8/%E7%AC%AC056%E5%8D%B7"),
    (r"Gujin tushu jicheng, Zhifang dian 174", "https://zh.wikisource.org/wiki/%E6%AC%BD%E5%AE%9A%E5%8F%A4%E4%BB%8A%E5%9C%96%E6%9B%B8%E9%9B%86%E6%88%90/%E6%96%B9%E8%BC%BF%E5%BD%99%E7%B7%A8/%E8%81%B7%E6%96%B9%E5%85%B8/%E7%AC%AC0174%E5%8D%B7"),
    (r"Gujin tushu jicheng, Zhifang dian 208", "https://zh.wikisource.org/wiki/%E6%AC%BD%E5%AE%9A%E5%8F%A4%E4%BB%8A%E5%9C%96%E6%9B%B8%E9%9B%86%E6%88%90/%E6%96%B9%E8%BC%BF%E5%BD%99%E7%B7%A8/%E8%81%B7%E6%96%B9%E5%85%B8/%E7%AC%AC0208%E5%8D%B7"),
    (r"Gujin tushu jicheng, Zhifang dian 330", "https://zh.wikisource.org/wiki/%E6%AC%BD%E5%AE%9A%E5%8F%A4%E4%BB%8A%E5%9C%96%E6%9B%B8%E9%9B%86%E6%88%90/%E6%96%B9%E8%BC%BF%E5%BD%99%E7%B7%A8/%E8%81%B7%E6%96%B9%E5%85%B8/%E7%AC%AC0330%E5%8D%B7"),
    (r"Gujin tushu jicheng, Zhifang dian 687", "https://zh.wikisource.org/wiki/%E6%AC%BD%E5%AE%9A%E5%8F%A4%E4%BB%8A%E5%9C%96%E6%9B%B8%E9%9B%86%E6%88%90/%E6%96%B9%E8%BC%BF%E5%BD%99%E7%B7%A8/%E8%81%B7%E6%96%B9%E5%85%B8/%E7%AC%AC0687%E5%8D%B7"),
    (r"our calculation \(gazetteer_stars\.py\)", "https://github.com/guillochon/guest-stars/blob/main/research/gazetteer_stars.py"),
    (r"Gouye 1692, p\. 105", "https://archive.org/details/ita-bnc-mag-00001653-001/page/n131"),
    (r"Noël 1710, p\. 49", "https://books.google.com/books?id=35-M_9XlKcIC&pg=PA49"),
    (r"our calculation \(noel_two_lists\.py\)", "https://github.com/guillochon/guest-stars/blob/main/research/noel_two_lists.py"),
    (r"Frew 2004\b.*", "https://ui.adsabs.harvard.edu/abs/2004JAD....10....6F"),
    (r"Smith & Frew 2011\b.*", "https://doi.org/10.1111/j.1365-2966.2011.18993.x"),
    (r"Duerbeck 1987\b.*", "https://doi.org/10.1007/BF00187826"),
    (r"de Vaucouleurs & Buta 1981\b.*", "https://doi.org/10.1086/130827"),
    (r"de Vaucouleurs, Hansson & Lyngå 1985\b.*", "https://doi.org/10.1086/131488"),
    (r"de Vaucouleurs & Corwin 1985\b.*", "https://doi.org/10.1086/163374"),
    (r"Goldstein 1965", "https://doi.org/10.1086/109679"),
    (r"Basurah 2006\b.*", "https://doi.org/10.1016/j.jastp.2006.02.005"),
    (r"Schove 1955", "https://doi.org/10.1029/JZ060i002p00127"),
    (r"Theophanes, Chronographia.*", "https://archive.org/details/bub_gb_QlPPAAAAMAAJ"),
    (r"Rodgers 1952", "https://ui.adsabs.harvard.edu/abs/1952JRASC..46..177R"),
    (r"Preiser-Kapeller 2022", "https://arxiv.org/abs/2206.10109"),
    (r"Barrett 1978.*", "https://ui.adsabs.harvard.edu/abs/1978JRASC..72...81B"),
    (r"Obsequens.*", "https://www.thelatinlibrary.com/obsequens.html"),
    (r"ADART -\d+(?!.*Oracc).*", "http://oracc.org/adsd"),
    (r"SAA 8 (no\. )?\d+(?!.*Oracc).*", "http://oracc.org/saao/saa08"),
    (r"SAA 10 (no\. )?\d+(?!.*Oracc).*", "http://oracc.org/saao/saa10"),
    (r"Hayakawa et al\. 2016", "https://doi.org/10.1186/s40623-016-0571-5"),
    (r"Hayakawa et al\. 2018b", "https://doi.org/10.1051/0004-6361/201832735"),
    (r"Hayakawa et al\. 2023", "https://doi.org/10.3847/1538-4357/acc6cc"),
    (r"Berrilli & Giovannelli 2022", "https://doi.org/10.1051/swsc/2021046"),
    (r"Carrasco et al\. 2018", "https://doi.org/10.5194/hgss-9-133-2018"),
    (r"Vaquero 2001", "https://ui.adsabs.harvard.edu/abs/2001Obs...121..386V"),
    (r"Vázquez et al\. 2006", "https://doi.org/10.1007/s11207-006-0194-2"),
    (r"Vaquero et al\. 2003", "https://doi.org/10.1016/S1364-6826(03)00075-0"),
    (r"Vaquero et al\. 2007", "https://doi.org/10.1186/BF03352061"),
    (r"Vaquero et al\. 2013", "https://doi.org/10.1016/S0016-7169(13)71464-8"),
    (r"Willis et al\. 2009", "https://doi.org/10.1111/j.1468-4004.2009.50520.x"),
    (r"Bertolin et al\. 2020", "https://doi.org/10.5194/angeo-38-1139-2020"),
    (r"Rico Sinobas 1855", "https://www.divulgameteo.es/fotos/meteoroteca/Auroras-Sinobas.pdf"),
    (r"Philosophical Transactions 35 \(1727\)", "https://doi.org/10.1098/rstl.1727.0041"),
    (r"Philosophical Transactions 41 \(1739\)", "https://doi.org/10.1098/rstl.1739.0094"),
    (r"Cook 1999.*", "https://doi.org/10.1177/002182869903000203"),
    (r"Neuhäuser & Kunitzsch 2014", "https://ui.adsabs.harvard.edu/abs/2014AN....335..968N"),
    (r"Basurah 2012", "https://arxiv.org/abs/1210.3941"),
    (r"Fischer et al\. 2025", "https://ui.adsabs.harvard.edu/abs/2025AN....34670024F"),
    (r"Link 1964", "https://kramerius.lib.cas.cz/view/uuid:1a9fb260-911d-475d-9bf9-d52276e74831"),
    (r"Seydl 1954(?:, nos?\. [\d-]+)?", "https://kramerius.lib.cas.cz/view/uuid:06858785-bff9-4083-956a-9b126bc7eb75"),
    (r"Winnecke 1878, pp?\. [\d-]+", "https://books.google.com/books?id=LpEYAQAAIAAJ&pg=PA283"),
    (r"Müller & Hartwig 1920, pp?\. [\d-]+", "https://babel.hathitrust.org/cgi/pt?id=pst.000004069959&seq=456"),
    (r"Struyck 1753, p\. 66", "https://babel.hathitrust.org/cgi/pt?id=mdp.39015006988854&seq=82"),
    (r"Mulerius 1618, p\. 24", "https://www.dbnl.org/tekst/mule001heme01_01/mule001heme01_01_0006.php"),
    (r"Vernet 1982, p\. \d+", "https://web.archive.org/web/20220419192716/https://www.institutoegipcio.es/wp-content/uploads/2020/12/Vol.-XXI-Revista-del-Instituto-Egipcio-de-Estudios-Islamicos-1981-1982.pdf"),
    (r"Vaquero & Gallego 2002", "https://doi.org/10.1023/A:1014994811867"),
    (r"Grekyan 2019", "https://tert.nla.am/archive/NLA%20AMSAGIR/Aramazd/2019(1)_ocr.pdf"),
    (r"Vaquero & Gallego 2001", "https://angeo.copernicus.org/articles/19/809/2001/"),
    (r"Rius 1998", "http://hdl.handle.net/2445/46945"),
    (r"Rawd al-qirtas.*", "https://ar.wikisource.org/wiki/الأنيس_المطرب_بروض_القرطاس"),
    (r"Samguk sagi.*", "https://zh.wikisource.org/wiki/三國史記"),
    (r"Shoku Nihongi.*", "https://zh.wikisource.org/wiki/續日本紀"),
    (r"Nihon koki.*", "https://zh.wikisource.org/wiki/日本後紀"),
    (r"Shoku Nihon koki.*", "https://zh.wikisource.org/wiki/續日本後紀"),
    (r"(Nihon )?Montoku (tenno )?jitsuroku.*", "https://zh.wikisource.org/wiki/日本文德天皇實錄"),
    (r"(Nihon )?Sandai jitsuroku.*", "https://zh.wikisource.org/wiki/日本三代實錄"),
    (r"Jun 2020(?:, pp?\. [\d-]+)?", "https://doi.org/10.36092/kjhs.2020.42.1.29"),
    (r"Samguk yusa 5", "https://zh.wikisource.org/wiki/三國遺事/卷第五"),
    (r"Yang, Park & Park 2005", "https://doi.org/10.1016/j.icarus.2004.10.007"),
    (r"Hayakawa et al\. 2017b.*", "https://doi.org/10.1093/pasj/psx087"),
    (r"Weiss 2003", "https://doi.org/10.1017/S1047759400013088"),
    (r"Marcellinus Comes.*", "https://archive.org/details/chronicaminorasa11momm"),
    (r"Hydatius.*", "https://archive.org/details/chronicaminorasa11momm"),
    (r"Seonjo sillok 34/2/29", "https://sillok.history.go.kr/id/kna_13402029_001"),
    (r"Seonjo sillok 34/11/21", "https://sillok.history.go.kr/id/kna_13411021_001"),
    (r"Sibt ibn al-Jawzi, Mir'at al-zaman 17\.311", "https://raw.githubusercontent.com/OpenITI/0675AH/master/data/0654SibtIbnJawzi/0654SibtIbnJawzi.MiratZaman/0654SibtIbnJawzi.MiratZaman.Sham19Y0023644-ara1.completed"),
    (r"Meigetsuki, Genkyu 1", "https://dl.ndl.go.jp/pid/991253/1/204"),
    (r"Jean de Venette, Chronicle 1348", "https://archive.org/details/chroniquelatined02guiluoft/page/n281"),
    (r"Jean de Venette, Chronicle 1363", "https://archive.org/details/chroniquelatined02guiluoft/page/n396"),
    (r"Agnellus, Liber pontificalis.*", "https://archive.org/details/scriptoresreruml00paul"),
    (r"Thomas Agnellus.*", "https://archive.org/details/ChroniconAnglicanum"),
    (r"(Consularia Constantinopolitana|Fasti Vindobonenses|Chronica Gallica|Gallic Chronicle|Excerpta Sangallensia|Agnellus|Anonymus Valesianus).*", "https://archive.org/details/chronicaminorasa09momm"),
    (r"Victor of Tunnuna.*", "https://archive.org/details/chronicaminorasa11momm"),
    (r"Historia Augusta.*", "https://penelope.uchicago.edu/Thayer/E/Roman/Texts/Historia_Augusta/home.html"),
    (r"Dio \d+.*", "https://penelope.uchicago.edu/Thayer/E/Roman/Texts/Cassius_Dio/home.html"),
    (r"Eusebius, Vita Constantini.*", "https://www.newadvent.org/fathers/2502.htm"),
    (r"(Chronicon Paschale|Great Chronographer).*", "https://archive.org/details/chronicon-p"),
    (r"Azuma kagami.*", "https://zh.wikisource.org/wiki/吾妻鏡"),
    (r"Yuasa 2012", "https://saigaku.repo.nii.ac.jp/records/379"),
    (r"Kataoka et al\. 2017\b.*", "https://doi.org/10.1002/2016SW001493"),
    (r"Greg 1860", "https://meteoritehistory.info/GREG/CAT1.HTM"),
    (r"Dall'Olmo 1978", "https://doi.org/10.1177/002182867800900204"),
    (r"Dai Viet su ky toan thu.*", "https://zh.wikisource.org/wiki/大越史記全書"),
    (r"Okazaki 2023", "https://www.sciengine.com/doi/pdf/E7822D776A8D440391168D2D91E83E4D"),
    (r"Kapoor 2016", "https://doi.org/10.3724/sp.j.1440-2807.2016.03.04"),
    (r"Kapoor 2015", "https://ui.adsabs.harvard.edu/abs/2015JAHH...18..249K"),
    (r"Kak 2003", "https://arxiv.org/abs/physics/0309113"),
    (r"Hamacher & Frew 2010", "https://arxiv.org/abs/1010.4610"),
    (r"Hamacher & Norris 2011", "https://arxiv.org/abs/1010.0801"),
    (r"Hamacher 2014", "https://arxiv.org/abs/1404.3253"),
    (r"Orchiston & Drummond 2019", "https://ui.adsabs.harvard.edu/abs/2019JAHH...22..521O"),
    (r"Al-Trabulsy 1993.*", "https://etheses.durham.ac.uk/id/eprint/5691"),
    (r"Tuzuk-i Jahangiri.*", "https://www.gutenberg.org/ebooks/53716"),
    (r"Holtstam & Hassani 2025", "https://doi.org/10.5194/hgss-16-23-2025"),
    (r"Kennedy 1980\b.*", "https://doi.org/10.1111/j.1600-0498.1980.tb00373.x"),
    (r"Inseki-japan n\.d\.", "https://inseki-japan.blogspot.com"),
    (r"Hattori et al\. 2022", "https://doi.org/10.3389/fspas.2022.832618"),
    (r"Hattori et al\. 2021", "https://doi.org/10.1093/pasj/psab079"),
    (r"Harrak 1999, pp?\. [\d-]+", "https://openlibrary.org/works/OL5055574W"),
    (r"Mango & Scott 1997, pp?\. [\d-]+", "https://openlibrary.org/works/OL3268828W"),
    (r"Seydl 1955, nos?\. [\d-]+", "https://cs.wikipedia.org/wiki/Otto_Seydl"),
    (r"Isobe et al\. 2019", "https://doi.org/10.3847/1538-4357/ab107e"),
    (r"Shima & Murayama 1992", "https://en.wikipedia.org/wiki/Ogi_(meteorite)"),
    (r"Jabarti, Aja'ib al-athar.*", "https://archive.org/details/3219Htm"),
    (r"Viet su luoc.*", "https://zh.wikisource.org/wiki/越史略"),
    (r"Roupas 2010", "https://www.astro.auth.gr/documents/diplomas/102010_Roupas-ByzantinePhenomena-gr.pdf"),
    (r"Pears 1903.*", "https://www.gutenberg.org/files/58119/58119-h/58119-h.htm"),
    (r"Vyssotsky 1949.*", "https://ui.adsabs.harvard.edu/abs/1949MeLuS.126....3V"),
    (r"Likhachev 1997.*", "http://lib.pushkinskijdom.ru/Default.aspx?tabid=4869"),
    (r"Michell & Forbes 1914.*", "https://archive.org/details/chronicleofnovgo00michrich"),
    (r"Silverman 1998", "https://spdf.gsfc.nasa.gov/pub/data/aaa_special-purpose-datasets/aaa_historical_aurora/cat_ancient_auroral_obs_666bce_1951/"),
    (r"Hayakawa et al\. 2019b", "https://doi.org/10.1007/s11207-019-1424-8"),
    (r"Halfond.*", "https://jemne.org/issues/15/halfond.php"),
    (r"Dall'Olmo 1979\b.*", "https://doi.org/10.1029/JA084iA04p01525"),
    (r"Hayakawa et al\. 2015\b.*", "https://arxiv.org/abs/1506.03715"),
    (r"Modi 1917\b.*", "https://archive.org/details/india.history.resource.110362"),
    (r"Silahdar, Tarih, vol\. 1\b.*", "https://hdl.handle.net/2027/pau.31198044240781"),
    (r"Silahdar, Tarih, vol\. 2\b.*", "https://hdl.handle.net/2027/pau.31198044240799"),
    (r"Condé, History of the Dominion of the Arabs in Spain.*", "https://archive.org/details/historydominion00condgoog"),
    (r"Manucci, Storia do Mogor.*vol\. 4.*", "https://archive.org/details/storiadomogororm04manu"),
    (r"McCarthy & Breen 1997b\b.*", "https://doi.org/10.1484/J.Peri.3.278"),
    (r"Bekli & Chadou 2020\b.*", "https://doi.org/10.1007/s11207-019-1567-7"),
    (r"Bekli & Chadou 2019\b.*", "https://doi.org/10.1016/j.asr.2019.05.024"),
    (r"Vaquero & Trigo 2005\b.*", "https://doi.org/10.1007/s11207-005-1583-7"),
    (r"Vaquero & Trigo 2006\b.*", "https://doi.org/10.1007/s11207-006-0024-6"),
    (r"Vaquero et al\. 2010\b.*", "https://doi.org/10.1016/j.asr.2010.02.009"),
    (r"Vázquez & Vaquero 2010\b.*", "https://doi.org/10.1007/s11207-010-9650-0"),
    (r"Dall'Olmo 1980", "https://doi.org/10.1177/002182868001100103"),
    (r"Tertullian, Ad Scapulam.*", "https://www.thelatinlibrary.com/tertullian/tertullian.scapulam.shtml"),
    (r"Paul the Deacon.*", "https://www.thelatinlibrary.com/pauldeacon.html"),
    (r"Aurelius Victor.*", "https://www.thelatinlibrary.com/victor.caes.html"),
    (r"Jacob of Edessa, Chronicle.*", "https://www.tertullian.org/fathers/james_of_edessa_chronicle_02_canon.htm"),
    (r"Joshua the Stylite.*", "https://tertullian.org/fathers/joshua_the_stylite_02_trans.htm"),
    (r"Chronicle of Edessa.*", "https://www.tertullian.org/fathers/chronicle_of_edessa.htm"),
    (r"Michael the Syrian.*", "https://archive.org/details/MichelLeSyrien2"),
    (r"Elias of Nisibis.*", "https://archive.org/details/LaChronographieDelieBarShinaya"),
    (r"Maden 2020", "https://doi.org/10.5194/angeo-38-889-2020"),
    (r"Broutian 1988", "https://arar.sci.am/Content/110234/file_0.pdf"),
    (r"Barsegian & Epremian 1989", "https://arar.sci.am/Content/110258/file_0.pdf"),
    (r"Neuhäuser & Neuhäuser 2015", "https://doi.org/10.1002/asna.201412160"),
    (r"Neuhäuser et al\. 2021", "https://doi.org/10.1016/j.icarus.2020.114278"),
    (r"Gregory of Tours, Historiae.*", "https://www.thelatinlibrary.com/gregorytours.html"),
    (r"Anglo-Saxon Chronicle.*", "https://www.gutenberg.org/ebooks/657"),
    (r"Annals of Ulster.*", "https://celt.ucc.ie/published/T100001A.html"),
    (r"Annals of Tigernach.*", "https://celt.ucc.ie/published/T100002A.html"),
    (r"Annals of Inisfallen.*", "https://celt.ucc.ie/published/T100004.html"),
    (r"Chronicon Scotorum.*", "https://celt.ucc.ie/published/T100016.html"),
    (r"Annals of the Four Masters.*", "https://celt.ucc.ie/published/T100005B.html"),
    (r"Annals of Loch Cé.*", "https://celt.ucc.ie/published/T100010A.html"),
    (r"Fragmentary Annals.*", "https://celt.ucc.ie/published/T100017.html"),
    (r"Fredegar.*", "https://www.thelatinlibrary.com/fredegarius.html"),
    (r"Bede.*", "https://www.thelatinlibrary.com/bede.html"),
    (r"(Royal Frankish Annals|Annales regni Francorum).*", "https://la.wikisource.org/wiki/Annales_regni_Francorum"),
    (r"(Annals of Xanten|Annales Xantenses).*", "https://la.wikisource.org/wiki/Annales_Xantenses"),
    (r"(Annals of Saint-Bertin|Annales Bertiniani).*", "https://la.wikisource.org/wiki/Annales_Bertiniani"),
    (r"McCarthy & Breen 1997(, pp?\. [\d\u2013, -]+)?", "https://doi.org/10.1016/S0083-6656(96)00052-9"),
    (r"Collins et al\. 1999", "https://doi.org/10.1086/316401"),
    (r"Usoskin et al\. 2013", "https://doi.org/10.1051/0004-6361/201321080"),
    (r"McDonough 2026", "https://doi.org/10.1080/25729861.2026.2651573"),
    (r"Sahagún, Florentine Codex 12.*", "https://enl.wired-humanities.org/FCBk12Ch01"),
    (r"Nihon shoki.*", "https://ja.wikisource.org/wiki/日本書紀"),
    (r"Chamberlain 1984", "https://ui.adsabs.harvard.edu/abs/1984JHAS...15....1C"),
    (r"Mooney 1898", "https://www.gutenberg.org/ebooks/46479"),
    (r"Mallery 1886", "https://www.gutenberg.org/ebooks/54643"),
    (r"Mallery 1893", "https://www.gutenberg.org/ebooks/54653"),
    (r"Russell 1908", "https://archive.org/details/annualreportofbu26smithso"),
    (r"Brandt & Williamson 1979", "https://ui.adsabs.harvard.edu/abs/1979JHAS...10....1B"),
    (r"Barentine 2006", "https://ui.adsabs.harvard.edu/abs/2006AAS...208.0201B"),
    (r"Khalisi 2020", "https://doi.org/10.48550/arXiv.2008.08982"),
    (r"Ramos-Lara et al\. 2021", "https://doi.org/10.1016/j.asr.2021.05.001"),
    (r"González-Esparza & Cuevas-Cardona 2018", "https://doi.org/10.1029/2017SW001789"),
    (r"Moreno Cárdenas et al\. 2016", "https://doi.org/10.1016/j.asr.2015.08.026"),
    (r"Silverman 2008", "https://doi.org/10.1016/j.jastp.2008.03.012"),
    (r"Lockhart 1993", "https://enl.wired-humanities.org/FCBk12Ch01"),
    (r"Garcilaso 16(09|17)", "https://archive.org/details/loscomentariosre03vega"),
    (r"HAO n\.d\.", "https://www2.hao.ucar.edu/education/prehistoric-southwest/supernova-pictograph"),
    (r"Yau, Yeomans & Weissman 1994", "https://doi.org/10.1093/mnras/266.2.305"),
    (r"Marsden 1973", "https://doi.org/10.1086/111470"),
    (r"Sanguozhi (?P<n>3[1-9])", "https://zh.wikisource.org/wiki/%E4%B8%89%E5%9C%8B%E5%BF%97/%E5%8D%B7{n}"),
    (r"Sanguozhi (?P<n>\d+)(, \d+)*", KANRIPO + "/KR2a0012/blob/master/KR2a0012_{n:03d}.txt"),
    (r"Sanguozhi", f"{KANRIPO}/KR2a0012"),
    (r"Jinshu (?P<n>\d+)(, \d+)*", KANRIPO + "/KR2a0015/blob/master/KR2a0015_{n:03d}.txt"),
    (r"Jinshu", f"{KANRIPO}/KR2a0015"),
    (r"Songshu (?P<n>\d+)(, \d+)*", KANRIPO + "/KR2a0016/blob/master/KR2a0016_{n:03d}.txt"),
    (r"Songshu", f"{KANRIPO}/KR2a0016"),
    (r"Nan Qishu (?P<n>\d+)(, \d+)*", KANRIPO + "/KR2a0017/blob/master/KR2a0017_{n:03d}.txt"),
    (r"Nan Qishu", f"{KANRIPO}/KR2a0017"),
    (r"Liangshu (?P<n>\d+)(, \d+)*", KANRIPO + "/KR2a0018/blob/master/KR2a0018_{n:03d}.txt"),
    (r"Liangshu", f"{KANRIPO}/KR2a0018"),
    (r"Chenshu (?P<n>\d+)(, \d+)*", KANRIPO + "/KR2a0019/blob/master/KR2a0019_{n:03d}.txt"),
    (r"Chenshu", f"{KANRIPO}/KR2a0019"),
    (r"Weishu (?P<n>\d+)(, \d+)*", KANRIPO + "/KR2a0020/blob/master/KR2a0020_{n:03d}.txt"),
    (r"Weishu", f"{KANRIPO}/KR2a0020"),
    (r"Bei Qishu (?P<n>\d+)(, \d+)*", KANRIPO + "/KR2a0021/blob/master/KR2a0021_{n:03d}.txt"),
    (r"Bei Qishu", f"{KANRIPO}/KR2a0021"),
    (r"Zhoushu (?P<n>\d+)(, \d+)*", KANRIPO + "/KR2a0022/blob/master/KR2a0022_{n:03d}.txt"),
    (r"Zhoushu", f"{KANRIPO}/KR2a0022"),
    (r"Suishu (?P<n>\d+)(, \d+)*", KANRIPO + "/KR2a0023/blob/master/KR2a0023_{n:03d}.txt"),
    (r"Suishu", f"{KANRIPO}/KR2a0023"),
    (r"Nanshi (?P<n>\d+)(, \d+)*", KANRIPO + "/KR2a0024/blob/master/KR2a0024_{n:03d}.txt"),
    (r"Nanshi", f"{KANRIPO}/KR2a0024"),
    (r"Beishi (?P<n>\d+)(, \d+)*", KANRIPO + "/KR2a0025/blob/master/KR2a0025_{n:03d}.txt"),
    (r"Beishi", f"{KANRIPO}/KR2a0025"),
    (r"Jiu Tangshu (?P<n>\d+)(, \d+)*", KANRIPO + "/KR2a0026/blob/master/KR2a0026_{n:03d}.txt"),
    (r"Jiu Tangshu", f"{KANRIPO}/KR2a0026"),
    (r"Xin Tangshu (?P<n>\d+)(, \d+)*", KANRIPO + "/KR2a0027/blob/master/KR2a0027_{n:03d}.txt"),
    (r"Xin Tangshu", f"{KANRIPO}/KR2a0027"),
    (r"Jiu Wudaishi 139", KANRIPO + "/KR2a0029/blob/master/KR2a0029_275.txt"),  # Kanripo numbers this file 275
    (r"Jiu Wudaishi (?P<n>\d+)(, \d+)*", KANRIPO + "/KR2a0029/blob/master/KR2a0029_{n:03d}.txt"),
    (r"Jiu Wudaishi", f"{KANRIPO}/KR2a0029"),
    (r"Xin Wudaishi (?P<n>\d+)(, \d+)*", KANRIPO + "/KR2a0030/blob/master/KR2a0030_{n:03d}.txt"),
    (r"Xin Wudaishi", f"{KANRIPO}/KR2a0030"),
    (r"Songshi (?P<n>\d+)(, \d+)*", KANRIPO + "/KR2a0032/blob/master/KR2a0032_{n:03d}.txt"),
    (r"Songshi", f"{KANRIPO}/KR2a0032"),
    (r"Liaoshi (?P<n>\d+)(, \d+)*", KANRIPO + "/KR2a0033/blob/master/KR2a0033_{n:03d}.txt"),
    (r"Liaoshi", f"{KANRIPO}/KR2a0033"),
    (r"Jinshi (?P<n>\d+)(, \d+)*", KANRIPO + "/KR2a0035/blob/master/KR2a0035_{n:03d}.txt"),
    (r"Jinshi", f"{KANRIPO}/KR2a0035"),
    (r"Yuanshi (?P<n>\d+)(, \d+)*", KANRIPO + "/KR2a0036/blob/master/KR2a0036_{n:03d}.txt"),
    (r"Yuanshi", f"{KANRIPO}/KR2a0036"),
    (r"Mingshi (?P<n>\d+)(, \d+)*", KANRIPO + "/KR2a0038/blob/master/KR2a0038_{n:03d}.txt"),
    (r"Mingshi", f"{KANRIPO}/KR2a0038"),
    (r"Qingshi gao (?P<n>\d+)(, \d+)*", "https://zh.wikisource.org/wiki/%E6%B8%85%E5%8F%B2%E7%A8%BF/%E5%8D%B7{n}"),
    (r"Qingshi gao", "https://zh.wikisource.org/wiki/%E6%B8%85%E5%8F%B2%E7%A8%BF"),
    (r"Goryeosa( \d+)?(, \d+)*", "https://db.history.go.kr/goryeo/"),
    (r"\w+ (?:sillok|ilgi) [^,;]+, (?P<id>[kw][a-z]a_\d+_\d+)", "https://sillok.history.go.kr/id/{id}"),
    (r"(Joseon wangjo sillok|\w+ sillok).*", "https://sillok.history.go.kr/"),
    (r"Ramsey 2006 no\. \w+", "https://doi.org/10.1353/syl.2006.0005"),
    (r"Ramsey 2006 app\. \d+a", "https://doi.org/10.1353/syl.2006.0006"),
    (r"Ramsey 2006 app\. 2", "https://doi.org/10.1353/syl.2006.0008"),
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
    # Links found on 2026-12-21 for sources that had none: open texts first, then DOIs, catalogs, Wikipedia.
    ("'Abd al-Latif al-Baghdadi", 'https://en.wikipedia.org/wiki/Abd_al-Latif_al-Baghdadi'),  # 4: Wikipedia on the author
    ("Abu'l Fazl, Akbarnama", 'https://archive.org/details/in.ernet.dli.2015.55648'),  # 1: Beveridge tr., vol. 1
    ("ADART -118A rev\\. 10' \\(Oracc\\)", 'https://oracc.museum.upenn.edu/adsd/adart3/X301181'),  # 1: Oracc ADSD, diary -118A
    ("ADART -136B obv\\. 4'-5' \\(Oracc\\)", 'https://oracc.museum.upenn.edu/adsd/adart3/X301362'),  # 1: Oracc ADSD, diary -136B
    ("ADART -144 obv\\. 33'-34' \\(Oracc\\)", 'https://oracc.museum.upenn.edu/adsd/adart3/X301440'),  # 1: Oracc ADSD, diary -144
    ('ADART -322D obv\\. 3 \\(Oracc\\)', 'https://oracc.museum.upenn.edu/adsd/adart1/X103224'),  # 1: Oracc ADSD, diary -322D
    ('ADART -381C obv\\. 2 \\(Oracc\\)', 'https://oracc.museum.upenn.edu/adsd/adart1/X103813'),  # 1: Oracc ADSD, diary -381C
    ("ADART -567 rev\\. 10' \\(Oracc\\)", 'https://oracc.museum.upenn.edu/adsd/adart1/X105670'),  # 1: Oracc ADSD, diary -567
    ('Agapius', 'https://www.tertullian.org/fathers/agapius_history_02_part2.htm'),  # 1: Vasiliev's PO text, English tr. (tertullian.org)
    ('Al-Kurdī al-Makkī, al-Tārīkh al-qawīm( \\d+)?', 'https://ar.wikipedia.org/wiki/محمد_طاهر_الكردي'),  # 4: Arabic Wikipedia on the author
    ('al-Maqrizi, al-Suluk, AH \\d+', 'https://archive.org/details/AAlexandrina-009087'),  # 1: al-Suluk, Cairo ed. (Ziyada/Ashur)
    ("al-Razi, Tarikh Madinat San'a", 'https://archive.org/details/history00103'),  # 1: Arabic ed. of Tarikh Madinat San'a
    ('al-Tabari', 'https://en.wikipedia.org/wiki/History_of_the_Prophets_and_Kings'),  # 4: Wikipedia on the Tarikh
    ('Albertino Mussato', 'https://archive.org/details/bub_gb_Di8jEeG3KpUC'),  # 1: Historia augusta etc., Venice 1636
    ('Anna Comnena, Alexiad', 'https://sourcebooks.fordham.edu/basis/AnnaComnena-Alexiad.asp'),  # 1: Dawes tr. 1928, Fordham Sourcebook
    ('Annales Casinenses', 'https://www.dmgh.de/mgh_ss_19/index.htm#page/303/mode/1up'),  # 1: MGH SS 19, p. 303
    ('Annales Dorenses', 'https://www.dmgh.de/mgh_ss_27/'),  # 1: MGH SS 27
    ('Annales Fuldenses( \\d+)?', 'https://www.dmgh.de/mgh_ss_rer_germ_7/'),  # 1: MGH SS rer. Germ. 7 (Kurze 1891)
    ('Annales Ianuenses', 'https://www.dmgh.de/mgh_ss_18/'),  # 1: MGH SS 18
    ('Annales Parmenses minores', 'https://www.dmgh.de/mgh_ss_18/'),  # 1: MGH SS 18
    ('Annales S\\. Dionysii Remenses', 'https://www.dmgh.de/mgh_ss_13/'),  # 1: MGH SS 13
    ('Annales S\\. Pantaleonis Colonienses', 'https://www.dmgh.de/mgh_ss_rer_germ_18/'),  # 1: MGH SS rer. Germ. 18 (Chronica regia Coloniensis)
    ('Annals of Boyle', 'https://en.wikipedia.org/wiki/Annals_of_Boyle'),  # 4: Wikipedia
    ('Annals of Waverley', 'https://archive.org/details/annalesmonastici02luar'),  # 1: Luard, Annales monastici vol. 2 (Rolls Series)
    ('Antoninus of Florence', 'https://en.wikipedia.org/wiki/Antoninus_of_Florence'),  # 4: Wikipedia on the author
    ('Aretius', 'https://en.wikipedia.org/wiki/Benedictus_Aretius'),  # 4: Wikipedia on the author
    ('Balderic', 'https://www.dmgh.de/mgh_ss_7/'),  # 1: MGH SS 7 (Gesta episcoporum Cameracensium)
    ('Beckwith 1937', 'https://openlibrary.org/works/OL6914762W'),  # 3: Mandan-Hidatsa Myths and Ceremonies, Open Library record
    ('Beveridge 1939, Akbarnama vol\\. 3, p\\. .*', 'https://archive.org/details/in.ernet.dli.2015.189291'),  # 1: Beveridge tr., vol. 3
    ('Bonincontri, Annales', 'https://en.wikipedia.org/wiki/Lorenzo_Bonincontri'),  # 4: Wikipedia on the author
    ('Buko nenpyo', 'https://ja.wikipedia.org/wiki/武江年表'),  # 4: Japanese Wikipedia
    ('Bzovius( \\d+)?', 'https://en.wikipedia.org/wiki/Abraham_Bzovius'),  # 4: Wikipedia on the author
    ('Cardan, De rerum varietate', 'https://archive.org/details/bub_gb_nznSgGjLE6QC'),  # 1: Basel 1557 ed.
    ('Cassius Dio 74', 'https://penelope.uchicago.edu/Thayer/E/Roman/Texts/Cassius_Dio/74*.html'),  # 1: Cary tr., LacusCurtius
    ('Cedrenus', 'https://archive.org/details/bub_gb_WM0GAAAAQAAJ'),  # 1: CSHB ed. (Bekker 1838)
    ('Chimalpahin 2006, 228-229', 'https://openlibrary.org/works/OL1737593W'),  # 3: Annals of His Time (2006), Open Library record
    ('Chronica Sancti Benedicti', 'https://www.dmgh.de/mgh_ss_3/'),  # 1: MGH SS 3
    ('Chronicle of Melrose( \\d+)?', 'https://archive.org/details/chronicdemailros00melruoft'),  # 1: Stevenson ed. 1835
    ('Chronicle of Zuqnin', 'https://en.wikipedia.org/wiki/Chronicle_of_Zuqnin'),  # 4: Wikipedia
    ('Chronicon Bremense', 'https://de.wikipedia.org/wiki/Rynesberch-Chronik'),  # 4: German Wikipedia on the Bremen chronicle (Rinesberch-Schene)
    ('Chronicon Parmense', 'https://en.wikipedia.org/wiki/Rerum_italicarum_scriptores'),  # 4: Wikipedia on RIS, where it is edited (RIS 9.9)
    ('Chronicon Taurinense', 'https://archive.org/details/comtographieou01ping'),  # 4: work not identified; Pingré vol. 1, which cites it
    ('Claudian, De bello Getico', 'https://penelope.uchicago.edu/Thayer/E/Roman/Texts/Claudian/De_Bello_Gothico*.html'),  # 1: Platnauer tr., LacusCurtius
    ('Codex Telleriano-Remensis( \\d+[rv])?', 'https://archive.org/details/codextellerianor00unse'),  # 1: Hamy 1899 facsimile
    ('continuator of Aimoin', 'https://en.wikipedia.org/wiki/Aimoin'),  # 4: Wikipedia on Aimoin
    ('Cotterill 1954', 'https://openlibrary.org/works/OL10976446W'),  # 3: The Southern Indians, Open Library record
    ('Crusius, Annales Suevici( [\\d.]+)?', 'https://archive.org/details/bub_gb_FztaRZ7zCNMC'),  # 1: Frankfurt 1595 ed.
    ('Da Jin guozhi (?P<n>\\d+)', 'https://github.com/kanripo/KR2d0010/blob/master/KR2d0010_{n:03d}.txt'),  # 1: Siku text, Kanripo
    ('Dangtu xianzhi', 'https://en.wikipedia.org/wiki/Difangzhi'),  # 4: Wikipedia on local gazetteers
    ('Diarium Romanum', 'https://openlibrary.org/works/OL38836639W'),  # 3: Il diario romano di Antonio di Pietro dello Schiavo (RIS 24.5), Open Library
    ('Dongtinghu zhi', 'https://en.wikipedia.org/wiki/Difangzhi'),  # 4: Wikipedia on local gazetteers
    ('Dvina chronicle( \\d+)?', 'https://psrl.csu.ru/toms/Tom_33.shtml'),  # 1: PSRL vol. 33
    ('Ekkehard, Chronicon universale', 'https://www.dmgh.de/mgh_ss_6/'),  # 1: MGH SS 6
    ('Eulogium historiarum', 'https://archive.org/details/eulogiumhistoria03hayd'),  # 1: Haydon ed., Rolls Series vol. 3
    ('Fabricius', 'https://de.wikipedia.org/wiki/Paul_Fabricius'),  # 4: German Wikipedia on Paul Fabricius (identification probable)
    ('Florence of Worcester, Chronicon', 'https://archive.org/details/chronicleofflore00flor'),  # 1: Forester tr. 1854
    ('Fujian tongzhi', 'https://en.wikipedia.org/wiki/Difangzhi'),  # 4: Wikipedia on local gazetteers
    ('Gaguin', 'https://archive.org/details/CompendiumGaguin1497'),  # 1: Compendium de origine et gestis Francorum, 1497
    ('Genesius, Basileiai( \\d+)?', 'https://en.wikipedia.org/wiki/Joseph_Genesios'),  # 4: Wikipedia on the author
    ('Gervase of Canterbury, Chronica', 'https://archive.org/details/thehistoricalworksofgerva1'),  # 1: Stubbs ed., Rolls Series vol. 1
    ('Ghewond, History( \\d+)?', 'https://en.wikipedia.org/wiki/Ghevond'),  # 4: Wikipedia on the author
    ('(Giovanni )?Villani, Cronica', 'https://it.wikisource.org/wiki/Nuova_Cronica'),  # 1: Nuova Cronica, Italian Wikisource
    ('Glycas, Annales', 'https://archive.org/details/michaelisglycae01glycgoog'),  # 1: CSHB ed. (Bekker 1836)
    ('Gregg 1844', 'https://archive.org/details/commerceprairie03greggoog'),  # 1: Commerce of the Prairies, 1844
    ('Gustyn chronicle( \\d+)?', 'https://archive.org/details/bub_gb_DAUJAAAAQAAJ/page/n360'),  # PSRL vol. 2, 1843
    ('Hayabiki nenreki taisei', 'https://ui.adsabs.harvard.edu/abs/1958SCoA....2..131I'),  # 4: work not found online; Imoto & Hasegawa 1958, which cites it
    ('Helinand of Froidmont, Chronicon', 'https://en.wikipedia.org/wiki/Helinand_of_Froidmont'),  # 4: Wikipedia on the author
    ('Herlicius', 'https://de.wikipedia.org/wiki/David_Herlitz'),  # 4: German Wikipedia on the author
    ('High Hawk count', 'https://en.wikipedia.org/wiki/Winter_count'),  # 4: Wikipedia on winter counts (count printed in Curtis 1908, vol. 3)
    ('History of the Patriarchs of Alexandria', 'https://en.wikipedia.org/wiki/History_of_the_Patriarchs_of_Alexandria'),  # 4: Wikipedia
    ('Hosshoji sessho ki', 'https://ui.adsabs.harvard.edu/abs/1958SCoA....2..131I'),  # 4: work not found online; Imoto & Hasegawa 1958, which cites it
    ('Huguang tongzhi', 'https://github.com/kanripo/KR2k0046'),  # 1: Siku ed., Kanripo
    ('Hypatian chronicle( \\d+)?', 'https://psrl.csu.ru/toms/Tom_02.shtml'),  # 1: PSRL vol. 2
    ("Ibn al-'Imad, Shadharat al-dhahab", 'https://en.wikipedia.org/wiki/Ibn_al-Imad'),  # 4: Wikipedia on the author
    ('Ibn al-Jawzi', 'https://en.wikipedia.org/wiki/Ibn_al-Jawzi'),  # 4: Wikipedia on the author
    ('Ibn Hayyan, al-Muqtabis( [IVX]+)?', 'https://en.wikipedia.org/wiki/Ibn_Hayyan'),  # 4: Wikipedia on the author
    ('Ibn Qadi Shuhba, Tarikh', 'https://ar.wikipedia.org/wiki/ابن_قاضي_شهبة'),  # 4: Arabic Wikipedia on the author
    ('Isidore, Historia Gothorum( \\d+)?', 'https://www.thelatinlibrary.com/isidore/historia.shtml'),  # 1: Latin Library
    ('Jiangxi tongzhi', 'https://github.com/kanripo/KR2k0043'),  # 1: Siku ed., Kanripo
    ('Jinan fuzhi', 'https://en.wikipedia.org/wiki/Difangzhi'),  # 4: Wikipedia on local gazetteers
    ('Joachim Heller', 'https://de.wikipedia.org/wiki/Joachim_Heller'),  # 4: German Wikipedia on the author
    ('John Malalas', 'https://archive.org/details/ioannismalalaec00malagoog'),  # 1: CSHB ed. (Dindorf 1831)
    ('Junabadi, Tanbihat al-munajjimin', 'https://doi.org/10.1111/j.1600-0498.1980.tb00373.x'),  # 4: not found online; Kennedy 1980, cited with it
    ('Keckermann', 'https://en.wikipedia.org/wiki/Bartholomäus_Keckermann'),  # 4: Wikipedia on the author
    ('Kritoboulos( \\d+)?', 'https://en.wikipedia.org/wiki/Michael_Critobulus'),  # 4: Wikipedia on the author
    ('Lavater', 'https://en.wikipedia.org/wiki/Ludwig_Lavater'),  # 4: Wikipedia on the author
    ('Link 1962', 'https://kramerius.lib.cas.cz/view/uuid:ec3f35f8-0adf-42ed-9398-d054faf75dc0'),  # 1: page images at the Czech Academy's library
    ('Lowe 1870', 'https://archive.org/details/naturalphenomen00lowegoog'),  # 1: Natural Phenomena and Chronology of the Seasons
    ('Lupus Protospatarius', 'https://www.dmgh.de/mgh_ss_5/'),  # 1: MGH SS 5
    ('Magdeburg Chronicle', 'https://de.wikipedia.org/wiki/Magdeburger_Schöppenchronik'),  # 4: German Wikipedia
    ('Manilius 1\\.[\\d\\-]+', 'https://www.thelatinlibrary.com/manilius1.html'),  # 1: Latin Library, book 1
    ('Matthew of Westminster', 'https://archive.org/details/floreshistoriar00luargoog'),  # 1: Luard ed. of Flores historiarum
    ('Matthew Paris, Historia Anglorum', 'https://archive.org/details/matthaeiparisien0000sirf'),  # 1: Madden ed., Rolls Series
    ('Meiji Kaei nenkan roku', 'https://dl.ndl.go.jp/pid/772613/1/19'),  # 1: NDL scan, the page of August 1862
    ('Meyer, Annales Flandriae( \\d+)?', 'https://archive.org/details/rerumflandricaru00meye'),  # 1: Meyer, Rerum Flandricarum
    ('Miller 1955', 'https://en.wikipedia.org/wiki/SN_1054'),  # 4: paper not online; Wikipedia on SN 1054
    ('Ming zhaodai dianze', 'https://archive.org/details/02079773.cn'),  # 1: edition of 1600, first of 28 volumes (02079773 to 02079800)
    ('Morrill 1864(, p\\. \\d+)?', 'https://en.wikipedia.org/wiki/James_Morrill'),  # 4: Wikipedia on the author
    ('Nan Tangshu (?P<n>\\d+)', 'https://github.com/kanripo/KR2i0018/blob/master/KR2i0018_{n:03d}.txt'),  # 1: Lu You's Nan Tangshu, Kanripo
    ('Nicephorus Callistus, HE', 'https://archive.org/details/bub_gb_m45aepFl9ggC'),  # 1: Latin tr., Basel 1562
    ('Nihon kiryaku', 'https://en.wikipedia.org/wiki/Nihon_Kiryaku'),  # 4: Wikipedia
    ('Nikon chronicle( \\d+)?', 'https://psrl.csu.ru/toms/Tom_09.shtml'),  # 1: PSRL vol. 9
    ('Novgorod Fourth Chronicle( \\d+)?', 'https://psrl.csu.ru/toms/Tom_04.shtml'),  # 1: PSRL vol. 4
    ('Olmsted 1834', 'https://archive.org/details/sim_american-journal-of-science_1834-01_25'),  # 1: Am. J. Sci. 25 (1834), p. 354
    ('Pang 1993', 'https://en.wikipedia.org/wiki/Kuwae'),  # 4: abstract not online; Wikipedia on Kuwae
    ('Philostorgius( [\\d.]+)?', 'https://www.tertullian.org/fathers/philostorgius.htm'),  # 1: Walford tr., tertullian.org
    ('Platina, Lives of the Popes', 'https://archive.org/details/thelivesofthepop01platuoft'),  # 1: Benham tr., vol. 1
    ('Pontano( \\d+)?', 'https://en.wikipedia.org/wiki/Giovanni_Pontano'),  # 4: Wikipedia on the author
    ('Praetorius', 'https://archive.org/details/bub_gb_1KrLtzKy6aYC'),  # 1: Praetorius, De cometis, 1578
    ('Pskov chronicle( \\d+)?', 'https://psrl.csu.ru/toms/Tom_05.shtml'),  # 1: PSRL vol. 5
    ('Qing shilu( \\d+)?', 'https://zh.wikisource.org/wiki/清實錄'),  # 1: Chinese Wikisource
    ('Radbod of Utrecht, note in the Xanten codex \\(MGH SS 2, p\\. 218\\)', 'https://www.dmgh.de/mgh_ss_2/index.htm#page/218/mode/1up'),  # 1: MGH SS 2, p. 218
    ('Renshou xianzhi', 'https://en.wikipedia.org/wiki/Difangzhi'),  # 4: Wikipedia on local gazetteers
    ('Rius 1998 no\\. \\d+', 'http://hdl.handle.net/2445/46945'),  # 2: Rius 1998, Barcelona repository
    ('Rockenbach 1602', 'https://archive.org/details/comtographieou01ping'),  # 4: not found online; Pingré vol. 1, which cites it
    ('Romuald of Salerno', 'https://www.dmgh.de/mgh_ss_19/'),  # 1: MGH SS 19
    ('SAA 10 111 \\(Oracc\\)', 'https://oracc.museum.upenn.edu/saao/saa10/P237234'),  # 1: Oracc SAAo
    ('SAA 8 334 \\(Oracc\\)', 'https://oracc.museum.upenn.edu/saao/saa08/P236979'),  # 1: Oracc SAAo
    ('SAA 8 432 \\(Oracc\\)', 'https://oracc.museum.upenn.edu/saao/saa08/P237943'),  # 1: Oracc SAAo
    ('Sankeki( \\d+)?', 'https://doi.org/10.3389/fspas.2022.832618'),  # 4: not found online; Hattori et al. 2022, cited with it
    ('Schurmann 1846(, p\\. \\d+)?', 'https://archive.org/details/nativetribessou00taplgoog'),  # 1: reprinted in Woods 1879, Native Tribes of South Australia
    ('Seydl 1955', 'https://cs.wikipedia.org/wiki/Otto_Seydl'),  # 4: Czech Wikipedia on the author
    ('Shiji 27', 'https://github.com/kanripo/KR2a0001/blob/master/KR2a0001_300.txt#L3887'),  # 1: Tianguan shu, Kanripo
    ('Shiji 38', 'https://github.com/kanripo/KR2a0001/blob/master/KR2a0001_400.txt#L6506'),  # 1: Song Weizi shijia, Kanripo
    ("Sibt ibn al-Jawzi, Mir'at al-zaman", 'https://en.wikipedia.org/wiki/Sibt_ibn_al-Jawzi'),  # 4: Wikipedia on the author
    ('Sigebert of Gembloux, Chronica', 'https://www.dmgh.de/mgh_ss_6/'),  # 1: MGH SS 6
    ('Simeon chronicle( \\d+)?', 'https://psrl.csu.ru/toms/Tom_18.shtml'),  # 1: PSRL vol. 18
    ('Smith 1960', 'https://en.wikipedia.org/wiki/Winter_count'),  # 4: work not identified; Wikipedia on winter counts
    ('Sophia Second Chronicle( \\d+)?', 'https://psrl.csu.ru/toms/Tom_06.shtml'),  # 1: PSRL vol. 6
    ('Stanbridge 1858(, p\\. \\d+)?', 'https://archive.org/details/bub_gb_Vl5OAAAAYAAJ'),  # 1: Trans. Philos. Inst. Victoria 2 (1858)
    ('Stumpf|Sturm', 'https://en.wikipedia.org/wiki/Johannes_Stumpf'),  # 4: Wikipedia on the author
    ('Sveyro', 'https://archive.org/details/bub_gb_3OTjAniAteQC'),  # 1: Sueyro, Anales de Flandes, 1624
    ('Taiping yulan (?P<n>\\d+)', 'https://github.com/kanripo/KR3k0012/blob/master/KR3k0012_{n:03d}.txt'),  # 1: Kanripo
    ('Tang huiyao (?P<n>\\d+)', 'https://github.com/kanripo/KR2m0002/blob/master/KR2m0002_{n:03d}.txt'),  # 1: Kanripo
    ('Tena 2011(, [\\d\\-]+)?', 'https://openlibrary.org/works/OL22747813W'),  # 3: Anales de Cuauhtitlan (Tena 2011), Open Library record
    ('Theophylact Simocatta, Histories', 'https://archive.org/details/theophylactisim00goog'),  # 1: de Boor ed. 1887
    ('Tianwen kaogulu', 'https://ui.adsabs.harvard.edu/abs/1958SCoA....2..131I'),  # 4: work not found online; Imoto & Hasegawa 1958, which cites it
    ('Tongjian gangmu 24', 'https://github.com/kanripo/KR2o0020/blob/master/KR2o0020_035.txt'),  # 1: Yupi Tongjian gangmu, Kanripo (file 035 = juan 24)
    ('Tongjian gangmu 31', 'https://github.com/kanripo/KR2o0020/blob/master/KR2o0020_043.txt'),  # 1: Yupi Tongjian gangmu, Kanripo (file 043 = juan 31)
    ('Trithemius, Chronicon Hirsaugiense', 'https://en.wikipedia.org/wiki/Johannes_Trithemius'),  # 4: Wikipedia on the author
    ('Widukind, Res gestae Saxonicae', 'https://www.dmgh.de/mgh_ss_rer_germ_60/'),  # 1: MGH SS rer. Germ. 60
    ('Wolf, Lectiones memorabiles( \\d+)?', 'https://archive.org/details/iohanvvolfiiicle00wolf_0'),  # 1: Lauingen 1600 ed.
    ('Xi Wei shu( \\d+)?', 'https://zh.wikipedia.org/wiki/西魏書'),  # 4: Chinese Wikipedia
    ('Yahya of Antioch, continuation of Eutychius', 'https://archive.org/details/patrologiaorient18pariuoft'),  # 1: Kratchkovsky & Vasiliev, PO 18
    ('Yau, Weissman & Yeomans 1994', 'https://doi.org/10.1111/j.1945-5100.1994.tb01101.x'),  # 2: Meteoritics 29, 864
    ('Zapata y Mendoza 1995(, [\\d\\-]+)?', 'https://openlibrary.org/works/OL2437110W'),  # 3: Historia cronológica de Tlaxcala (1995), Open Library record
    ('Zonaras', 'https://archive.org/details/ioannoutouzonara03zonauoft'),  # 1: Dindorf ed., vol. 3
    ("'Arif Qandahari, Tarikh-i Akbar Shahi", 'https://archive.org/details/dli.ernet.244042'),  # 1: Tarikh-i Akbari, Rampur 1962 Persian text (DLI scan)
    ("Abu'l Fazl, Akbarnama \\(Beveridge 1897-1939, vol\\. 3\\)", 'https://archive.org/details/in.ernet.dli.2015.55650'),  # 1: Beveridge translation vol. 3 (DLI scan)
    ("ADART -(122A|137A|162|82A) (obv|rev)\\. [\\d\\-']+ \\(Oracc\\)", 'http://oracc.org/adsd/adart3'),  # 1: ADSD/ADART vol. 3 (-164 to -61) on Oracc
    ("ADART -(332A|384) (obv|rev)\\. [\\d\\-']+ \\(Oracc\\)", 'http://oracc.org/adsd/adart1'),  # 1: ADSD/ADART vol. 1 (-651 to -261) on Oracc
    ('Aimoin', 'https://en.wikipedia.org/wiki/Aimoin'),  # 4: Wikipedia; no edition located
    ('al-Makin, Chronicle', 'https://archive.org/details/bub_gb_gXT4YnwbyZEC'),  # 1: Erpenius 1625, Historia Saracenica
    ("al-Maqrizi, Itti'az al-hunafa, AH \\d+", 'https://shamela.ws/book/176'),  # 1: Itti'az al-hunafa, Cairo 1967-73 ed., Shamela full text
    ("al-Sa'di, Tarikh al-Sudan", 'https://archive.org/details/tarikhessoudanpa00sadauoft'),  # 1: Houdas 1900 French translation
    ('al-Tabari, Tarikh', 'https://shamela.ws/book/9783'),  # 1: Tarikh al-rusul wa'l-muluk, Shamela full text
    ('Ali Shah al-Bukhari, Ashjar wa athmar', 'https://www.fihrist.org.uk/catalog/manuscript_1887'),  # 3: Fihrist catalogue, Cambridge UL manuscript
    ('Annales Beneventani', 'https://www.dmgh.de/mgh_ss_3/index.htm'),  # 1: MGH SS 3 (dMGH)
    ('Annales Colmarienses maiores', 'https://www.dmgh.de/mgh_ss_17/index.htm'),  # 1: MGH SS 17 (dMGH)
    ('Annales Egmundani', 'https://www.dmgh.de/mgh_ss_16/index.htm'),  # 1: MGH SS 16 (dMGH)
    ('Annales Genuenses', 'https://archive.org/details/RerumItalicarumScriptores17'),  # 1: Giorgio Stella, Annales Genuenses, Muratori RIS 17 (1730)
    ('Annales Magdeburgenses', 'https://www.dmgh.de/mgh_ss_16/index.htm'),  # 1: MGH SS 16 (dMGH)
    ('Annales Quedlinburgenses( \\d+)?', 'https://www.dmgh.de/mgh_ss_rer_germ_72/index.htm'),  # 1: MGH SS rer. Germ. 72, Giese 2004 (dMGH)
    ('Annales S\\. Disibodi', 'https://www.dmgh.de/mgh_ss_17/index.htm'),  # 1: MGH SS 17 (dMGH)
    ('Annales Stederburgenses', 'https://www.dmgh.de/mgh_ss_16/index.htm'),  # 1: MGH SS 16 (dMGH)
    ('Annals of Burton', 'https://archive.org/details/annalesmonastici01luar'),  # 1: Luard, Annales monastici vol. 1 (Rolls Series 36)
    ('Anonymus Leobiensis', 'https://en.wikipedia.org/wiki/Anonymus_Leobiensis'),  # 4: Wikipedia; Zahn 1865 ed. not found online
    ('Antonio di Pietro, Diario romano', 'https://archive.org/details/RerumItalicarumScriptores24'),  # 1: Diarium Romanum, Muratori RIS 24 (1738)
    ('Attaleiates, History', 'https://archive.org/details/michaelisattali01bekkgoog'),  # 1: Bekker 1853, CSHB
    ("(Baoding fuzhi|Haining xianzhi|Huimin xianzhi \\d+|Jianning fuzhi|Jingjiang xianzhi|Lu'an fuzhi|Nanchang fuzhi|Qiongzhou fuzhi|Shanghai xianzhi|Yanshan xianzhi|Yunnan tongzhi \\d+|Zezhou zhi)", 'https://en.wikipedia.org/wiki/Gazetteer#China'),  # 4: Wikipedia on Chinese local gazetteers; no edition located
    ('Balfour, Annales of Scotland, p\\. (?P<p>\\d+)', 'https://archive.org/details/historicalworkso01balf/page/{p}'),  # 1: Historical works of Sir James Balfour 1 (Edinburgh 1824)
    ('Benedict of Soracte', 'https://www.dmgh.de/mgh_ss_3/index.htm'),  # 1: MGH SS 3 (dMGH)
    ('Boece, Scotorum historia \\d+', 'https://archive.org/details/scotorumhistoria00boec'),  # 1: Paris 1526 edition
    ('Botley 1964', 'https://ui.adsabs.harvard.edu/abs/1964JBAA...74..281B'),  # 2: JBAA 74, 281-297
    ('Bull Plume count', 'https://en.wikipedia.org/wiki/Winter_count'),  # 4: Wikipedia on winter counts
    ('Caesarius of Heisterbach', 'https://archive.org/details/dialogusmiraculo01caes'),  # 1: Strange 1851, Dialogus miraculorum vol. 1
    ('Cardan, De subtilitate \\d+', 'https://archive.org/details/bub_gb_Tmf3wRsurVsC'),  # 1: Cardano, De subtilitate, 1550
    ('Cavallo 1784', 'https://doi.org/10.1098/rstl.1784.0010'),  # 2: Phil. Trans. 74, 108-111
    ('(Cedrenus, Historiarum compendium|Scylitzes)', 'https://archive.org/details/GeorgiusCedrenusCompendiumHistoriarumTomusAlterGRLT'),  # 1: Bekker 1839, CSHB Cedrenus vol. 2 (with Scylitzes)
    ('Chimalpahin 2006, [\\d–-]+', 'https://sup.org/books/history/annals-his-time'),  # 3: Stanford UP page, Annals of His Time
    ('Chronicle of Admont', 'https://www.dmgh.de/mgh_ss_9/index.htm'),  # 1: Continuatio Admuntensis, MGH SS 9 (dMGH)
    ('Chronicle of Novalesa', 'https://www.dmgh.de/mgh_ss_7/index.htm'),  # 1: Chronicon Novaliciense, MGH SS 7 (dMGH)
    ('Chronicon Belgicum', 'https://archive.org/details/bub_gb__kdDAAAAcAAJ'),  # 1: Pistorius 1607, Chronicon magnum Belgicum
    ('Chronicon Cavense', 'https://archive.org/details/RerumItalicarumScriptores7'),  # 1: Muratori RIS 7 (1725)
    ('Chronicon pontificum et imperatorum Basileense', 'https://doi.org/10.1177/002182867800900204'),  # 4: no edition located; Dall'Olmo 1978, which quotes it
    ('Chytraeus', 'https://en.wikipedia.org/wiki/David_Chytraeus'),  # 4: Wikipedia
    ('Claudian, De bello Gothico [\\d–-]+', 'https://penelope.uchicago.edu/Thayer/E/Roman/Texts/Claudian/De_Bello_Gothico*.html'),  # 1: Loeb 1922 on LacusCurtius
    ('Codinus, Patria', 'https://archive.org/details/scriptoresorigi01preggoog'),  # 1: Preger, Scriptores originum Constantinopolitanarum vol. 2 (1907)
    ('continuator of Guillaume de Nangis', 'https://archive.org/details/chroniquelatined02guiluoft'),  # 1: Geraud 1843, vol. 2
    ('Couplet', 'https://archive.org/details/confuciussinarum00conf'),  # 1: Confucius Sinarum philosophus 1687, with Tabula chronologica
    ('Curr 1886, p\\. \\d+', 'https://archive.org/details/australianracei01currgoog'),  # 1: The Australian Race vol. 1
    ('Dai Nam thuc luc', 'https://en.wikipedia.org/wiki/%C4%90%E1%BA%A1i_Nam_th%E1%BB%B1c_l%E1%BB%A5c'),  # 4: Wikipedia
    ('de Thou, Historiae sui temporis', 'https://archive.org/details/bub_gb_Aywr7IrhgrcC'),  # 1: London 1733 ed., tomus primus
    ('Dietrich of Nieheim', 'https://en.wikipedia.org/wiki/Dietrich_of_Nieheim'),  # 4: Wikipedia
    ('Dubravius, Historia Boiemica \\d+', 'https://archive.org/details/bub_gb_30x_f2JeiLkC'),  # 1: Basel 1575 edition
    ('Eckstorm( 1621)?', 'https://de.wikipedia.org/wiki/Heinrich_Eckstorm'),  # 4: German Wikipedia; 1621 Historia eclipsium not found online
    ('Elliot & Dowson 1869, vol\\. 2, pp?\\. [\\d–-]+( n\\.)?', 'https://archive.org/details/india.history.resource.629'),  # 1: History of India vol. 2
    ('Elliot & Dowson 1872, vol\\. 4, pp?\\. [\\d–-]+( n\\.)?', 'https://archive.org/details/india.history.resource.374'),  # 1: History of India vol. 4
    ('Elliot & Dowson 1875, vol\\. 6, pp?\\. [\\d–-]+( n\\.)?', 'https://archive.org/details/india.history.resource.372'),  # 1: History of India vol. 6
    ('Elliot & Dowson 1877, vol\\. 8, pp?\\. [\\d–-]+( n\\.)?', 'https://archive.org/details/india.history.resource.310'),  # 1: History of India vol. 8
    ('Eutropius 10\\.[\\d.]+', 'https://www.thelatinlibrary.com/eutropius/eutropius10.shtml'),  # 1: Latin Library, book 10
    ('Farrington 1900', 'https://doi.org/10.2307/533884'),  # 2: The Worship and Folk-Lore of Meteorites, J. Am. Folklore 13
    ('Flores historiarum', 'https://archive.org/details/floreshistoriaru0002henr'),  # 1: Luard 1890, vol. 2 (Rolls Series 95)
    ('Fulcher of Chartres, Historia Hierosolymitana', 'https://archive.org/details/historiahierosol00foucuoft'),  # 1: Hagenmeyer 1913
    ('Gaimar, Estoire des Engleis', 'https://archive.org/details/lestoriedesengle0001thom'),  # 1: Hardy & Martin 1888, vol. 1 (Rolls Series 91)
    ('Geoffrey of Monmouth, Historia regum Britanniae \\d+', 'https://www.gutenberg.org/ebooks/37848'),  # 1: Giles, Old English Chronicles (Bohn), British History
    ('Gesta episcoporum Cameracensium', 'https://www.dmgh.de/mgh_ss_7/index.htm'),  # 1: MGH SS 7 (dMGH)
    ('Ghirardacci', 'https://archive.org/details/bub_gb_SAkw1zVi55gC'),  # 1: Della historia di Bologna, parte seconda, 1669
    ('Glass Palace Chronicle \\(Hmannan Yazawin\\)', 'https://archive.org/details/in.ernet.dli.2015.99723'),  # 1: Pe Maung Tin & Luce 1923 translation
    ('Godellus, Chronicon', 'https://www.dmgh.de/mgh_ss_26/index.htm'),  # 1: Chronicon Willelmi Godelli, MGH SS 26 (dMGH)
    ('Grigor the Priest, Continuation of Matthew of Edessa', 'https://archive.org/details/RecueilDesHistoriensDesCroisadesDocumentsArmeniensTomePremier'),  # 1: RHC Documents armeniens vol. 1
    ('Hayakawa et al\\. 2019', 'https://doi.org/10.3847/2041-8213/ab42e4'),  # 2: ApJL 884, L18 (Assyrian aurorae)
    ('Hellmann 1921', 'https://archive.org/details/DieMeteorologieInDenDeutschenFlugschriftenUndFlugblaettern'),  # 1: Abh. Preuss. Akad. 1921
    ('Hermannus Contractus', 'https://www.dmgh.de/mgh_ss_5/index.htm'),  # 1: MGH SS 5 (dMGH)
    ('Hirshfeld 2015', 'https://www.harvardmagazine.com/2015/08/william-cranch-bond'),  # 1: Harvard Magazine article on W. C. Bond
    ('Honcho nendaiki \\d+', 'https://ndlsearch.ndl.go.jp/search?cs=bib&keyword=%E6%9C%AC%E6%9C%9D%E5%B9%B4%E4%BB%A3%E8%A8%98'),  # 3: NDL Search catalogue results
    ('Houdas 1900, p\\. (?P<p>\\d+)', 'https://archive.org/details/tarikhessoudanpa00sadauoft/page/{p}'),  # 1: Tarikh es-Soudan, Houdas 1900 translation
    ("Ibn 'Idhari, al-Bayan al-mughrib", 'https://shamela.ws/book/11782'),  # 1: Colin & Levi-Provencal ed., Shamela full text
    ('Ibn al-Athir, al-Kamil( \\d+\\.\\d+)?', 'https://shamela.ws/book/21712'),  # 1: Tadmuri ed., Shamela full text (volume numbers differ from Beirut ed.)
    ('Ibn al-Jawzi, al-Muntazam( \\d+\\.\\d+)?', 'https://shamela.ws/book/12406'),  # 1: Beirut 1992 ed., Shamela full text
    ("Ibn Iyas, Bada'i' al-zuhur", 'https://shamela.ws/book/30059'),  # 1: Mustafa ed., Shamela full text
    ('Ibn Taghribirdi, al-Nujum al-zahira( \\d+\\.\\d+)?', 'https://shamela.ws/book/11988'),  # 1: Cairo ed., Shamela full text
    ('Jeremiah 1870', 'https://doi.org/10.1038/003174a0'),  # 2: Nature 3, 174 (Early Mention of the Aurora Borealis); 003046c0 also possible
    ('John de Taxter, Chronica', 'https://archive.org/details/florentiiwigorni02flor'),  # 1: Thorpe 1849, Florence of Worcester vol. 2 with Bury continuation
    ('John of Reading, Chronica', 'https://archive.org/details/chronicajohannis00taituoft'),  # 1: Tait 1914
    ('(Kalhana, Rajatarangini|Stein 1900, vol\\. 2, p\\. \\d+ \\([IVX]+\\.\\d+\\))', 'https://archive.org/details/dli.pahar.1528'),  # 1: Stein 1900 translation vol. 2
    ('Kirwitzer 1620', 'https://books.google.com/books?id=bS4jKDX9mcQC'),
    ('Köhler 2002', 'https://doi.org/10.1130/0-8137-2356-6.1'),  # 2: Geological Society of America Special Paper 356
    ('Leo Grammaticus, Chronographia', 'https://archive.org/details/leonisgrammatic00bekkgoog'),  # 1: Bekker 1842, CSHB
    ('Littara', 'https://it.wikipedia.org/wiki/Vincenzo_Littara'),  # 4: Italian Wikipedia
    ('Lycosthenes( 1557)?', 'https://archive.org/details/BIUSante_01429'),  # 1: Prodigiorum ac ostentorum chronicon, Basel 1557
    ('Malalas, Chronographia( \\d+)?', 'https://archive.org/details/ioannismalalaec00dindgoog'),  # 1: Dindorf 1831, CSHB
    ('Matteo Palmieri, Liber de temporibus', 'https://archive.org/details/p1rerumitalicaru26card'),  # RIS, new edition 26.1
    ('Matthew Paris', 'https://archive.org/details/matthiparisien01pari'),  # 1: Luard, Chronica majora vol. 1 (Rolls Series 57)
    ('Maurolico', 'https://en.wikipedia.org/wiki/Francesco_Maurolico'),  # 4: Wikipedia
    ('Meteoritical Bulletin Database \\(Jalandhar\\)', 'https://www.lpi.usra.edu/meteor/metbull.php?code=12069'),  # 1: MetBull entry for Jalandhar
    ('MGH Poetae \\d+', 'https://www.dmgh.de/mgh_poetae_3/index.htm'),  # 1: MGH Poetae 3 (dMGH)
    ('Ming shi gao \\d+', 'https://zh.wikisource.org/wiki/%E6%98%8E%E5%8F%B2%E7%A8%BF'),  # 1: Wikisource
    ('Mizaud', 'https://archive.org/details/bub_gb_Dxtkp31Rgs8C'),  # Cometographia, 1549
    ("Mu'tamad Khan, Iqbalnama-i Jahangiri", 'https://archive.org/details/india.history.resource.372'),  # 1: extracts in Elliot & Dowson vol. 6
    ('Nicephorus Gregoras, Byzantine History', 'https://archive.org/details/nicephorigregor00bekkgoog'),  # 1: Schopen 1829, CSHB vol. 1
    ('Nihon ryoiki', 'https://en.wikipedia.org/wiki/Nihon_Ry%C5%8Diki'),  # 4: Wikipedia
    ('Nizam ud-Din Ahmad, Tabaqat-i Akbari', 'https://archive.org/details/in.ernet.dli.2015.2530'),  # 1: De translation (Bibliotheca Indica), 1936 vol.
    ('Novgorod Second Chronicle \\d+', 'https://psrl.csu.ru/toms/Tom_30.shtml'),  # 1: PSRL 30
    ('Olson et al\\. 2010', 'https://en.wikipedia.org/wiki/1860_Great_Meteor'),  # 4: Wikipedia; the S&T July 2010 article is not online free
    ('Paulus Diaconus \\d+\\.\\d+', 'https://www.dmgh.de/mgh_auct_ant_2/index.htm'),  # 1: Historia Romana, MGH AA 2 (dMGH)
    ('Philostorgius, HE', 'https://www.tertullian.org/fathers/philostorgius.htm'),  # 1: Walford translation
    ('Plutarch, Caes\\. (?P<c>\\d+)\\.\\d+', 'https://penelope.uchicago.edu/Thayer/E/Roman/Texts/Plutarch/Lives/Caesar*.html#{c}'),  # 1: Loeb on LacusCurtius
    ('Pontanus( \\d+)?', 'https://en.wikipedia.org/wiki/Johannes_Isacius_Pontanus'),  # 4: Wikipedia; Historia Gelrica 1639 not found online
    ('Procopius, Wars [12]\\.\\d+', 'https://www.gutenberg.org/ebooks/16764'),  # 1: Dewing translation, Books I-II
    ('Procopius, Wars [34]\\.\\d+', 'https://www.gutenberg.org/ebooks/16765'),  # 1: Dewing translation, Books III-IV
    ('Pskov First Chronicle \\d+', 'https://psrl.csu.ru/toms/Tom_05.shtml'),  # 1: PSRL 5
    ('Ralph de Diceto, Ymagines historiarum', 'https://archive.org/details/radulfidedicetod01dice'),  # 1: Stubbs 1876, vol. 1 (Rolls Series 68)
    ('Reyes García 2001, [\\d–-]+', 'https://search.worldcat.org/search?q=Anales+de+Juan+Bautista+Reyes+Garc%C3%ADa'),  # 3: WorldCat search, Anales de Juan Bautista (CIESAS 2001)
    ('Robert of Torigni', 'https://www.dmgh.de/mgh_ss_6/index.htm'),  # 1: MGH SS 6 (dMGH)
    ('Roger of Hoveden', 'https://archive.org/details/chronicamagistri01roge'),  # 1: Stubbs 1868, vol. 1 (Rolls Series 51)
    ('Romuald of Salerno, Chronicon', 'https://www.dmgh.de/mgh_ss_19/index.htm'),  # 1: MGH SS 19 (dMGH)
    ('SAA 8 \\d+ \\(Oracc\\)', 'http://oracc.org/saao/saa08'),  # 1: SAA 8 on Oracc
    ('Santucci', 'https://en.wikipedia.org/wiki/Antonio_Santucci'),  # 4: Wikipedia
    ('Taiseiki', 'https://ui.adsabs.harvard.edu/abs/1958SCoA....2..131I'),  # 4: no edition identified; Imoto & Hasegawa 1958, which quotes it
    ('Sicard of Cremona, Chronicon', 'https://www.dmgh.de/mgh_ss_31/index.htm'),  # 1: MGH SS 31 (dMGH)
    ('Sigeberti auctarium Mortui Maris', 'https://www.dmgh.de/mgh_ss_6/index.htm'),  # 1: MGH SS 6 (dMGH)
    ('Simeon of Durham', 'https://archive.org/details/symeonismonachiopera2'),  # 1: Arnold 1885, vol. 2, Historia regum
    ('Smyth 1878, p\\. (?P<p>\\d+)', 'https://archive.org/details/aboriginesofvict01smyt/page/{p}'),  # 1: Aborigines of Victoria vol. 1
    ('Sozomen, HE', 'https://www.newadvent.org/fathers/2602.htm'),  # 1: NPNF2 vol. 2 on New Advent
    ('Suka, Rajatarangini', 'https://archive.org/details/in.ernet.dli.2015.530049'),  # 1: Dutt 1898, Kings of Kashmira vol. 3
    ('Sviatskij 1934', 'https://ru.wikipedia.org/wiki/%D0%A1%D0%B2%D1%8F%D1%82%D1%81%D0%BA%D0%B8%D0%B9,_%D0%94%D0%B0%D0%BD%D0%B8%D0%B8%D0%BB_%D0%9E%D1%81%D0%B8%D0%BF%D0%BE%D0%B2%D0%B8%D1%87'),  # 4: Russian Wikipedia on the author
    ('Tankersley 2025', 'https://en.wikipedia.org/wiki/Great_Comet_of_1811'),  # 4: Wikipedia; 2025 paper not identified
    ('Tena 2012, [\\d–-]+', 'https://search.worldcat.org/search?q=Tres+cr%C3%B3nicas+mexicanas+Tena'),  # 3: WorldCat search, Tres cronicas mexicanas (Conaculta 2012)
    ('Thietmar, Chronicon', 'https://www.dmgh.de/mgh_ss_rer_germ_n_s_9/index.htm'),  # 1: MGH SS rer. Germ. N.S. 9 (dMGH)
    ('Tokugawa jikki', 'https://ja.wikipedia.org/wiki/%E5%BE%B3%E5%B7%9D%E5%AE%9F%E7%B4%80'),  # 4: Japanese Wikipedia
    ('Townsend 2010, [\\d–-]+', 'https://sup.org/books/history/here-year'),  # 3: Stanford UP page, Here in This Year
    ('Tver chronicle \\d+', 'https://psrl.csu.ru/toms/Tom_15.shtml'),  # 1: PSRL 15
    ('Voskresensk chronicle \\d+', 'https://psrl.csu.ru/toms/Tom_08.shtml'),  # 1: PSRL 8
    ('Wikipedia, Ogi \\(meteorite\\)', 'https://en.wikipedia.org/wiki/Ogi_(meteorite)'),  # 4: Wikipedia
    ('Wood n\\.d\\.', 'https://nahuatl.wired-humanities.org/content/citlalin-popoca'),  # 1: Online Nahuatl Dictionary entry citlalin popoca
    ('Xu Tangshu \\d+', 'https://zh.wikipedia.org/wiki/%E7%BA%8C%E5%94%90%E6%9B%B8'),  # 4: Chinese Wikipedia
    ('Zonaras, Epitome', 'https://archive.org/details/ioannoutouzonara03zonauoft'),  # 1: Dindorf 1868-75, vol. 3
    ('A\\. de Tummulillis, Notabilia temporum', 'https://archive.org/details/notabiliatemporu00tumm'),  # 1: Corvisieri ed. 1890 (FSI 7)
    ('Acropolites, Annales', 'https://archive.org/details/bub_gb_DbVYt63HgnYC'),  # 1: Bonn CSHB ed. 1836
    ("ADART -122D rev\\. 4' \\(Oracc\\)", 'https://oracc.museum.upenn.edu/adsd/adart3/X301224'),  # 1: Oracc ADSD diary -122D
    ("ADART -140A rev\\. 12' \\(Oracc\\)", 'https://oracc.museum.upenn.edu/adsd/adart3/X301401'),  # 1: Oracc ADSD diary -140A
    ("ADART -266A rev\\. 9' \\(Oracc\\)", 'https://oracc.museum.upenn.edu/adsd/adart1/X102661'),  # 1: Oracc ADSD diary -266A
    ('ADART -342A obv\\. 5 \\(Oracc\\)', 'https://oracc.museum.upenn.edu/adsd/adart1/X103421'),  # 1: Oracc ADSD diary -342A
    ('ADART -391 obv\\. 4 \\(Oracc\\)', 'https://oracc.museum.upenn.edu/adsd/adart1/X103910'),  # 1: Oracc ADSD diary -391
    ('Ademar of Chabannes, Chronicon', 'https://www.dmgh.de/mgh_ss_4/index.htm'),  # 1: MGH SS 4 (Pertz 1841)
    ('al-Azdi, Tarikh al-Mawsil', 'https://archive.org/details/AAlexandrina-146505'),  # 1: Cairo ed. 1967 (Bibliotheca Alexandrina scan)
    ('al-Maqrizi', 'https://en.wikipedia.org/wiki/Al-Maqrizi'),  # 4: Wikipedia on the author
    ("al-Mas'udi, al-Tanbih", 'https://archive.org/details/dli.ernet.325390'),  # 1: de Goeje ed. 1894 (BGA 8)
    ('al-Samarqandi', 'https://en.wikipedia.org/wiki/Abd-al-Razzaq_Samarqandi'),  # 4: Wikipedia on Abd al-Razzaq Samarqandi
    ("al-Ya'qubi, Tarikh", 'https://en.wikipedia.org/wiki/Al-Yaqubi'),  # 4: Wikipedia on the author
    ('Alsted', 'https://archive.org/details/thesauruschronol00alst'),  # 1: Thesaurus chronologiae 1624
    ('Annales Burburgenses', 'https://www.dmgh.de/mgh_ss_16/index.htm'),  # 1: MGH SS 16
    ('Annales de Dunstaplia', 'https://archive.org/details/annalesmonastici03luar'),  # 1: Luard, Annales monastici 3 (RS 36) 1866
    ('Annales Erphesfurdenses', 'https://www.dmgh.de/mgh_ss_rer_germ_42/index.htm'),  # 1: MGH SS rer. Germ. 42 (Monumenta Erphesfurtensia)
    ('Annales Gradicenses', 'https://www.dmgh.de/mgh_ss_17/index.htm'),  # 1: MGH SS 17
    ('Annales Mediolanenses', 'https://archive.org/details/RerumItalicarumScriptores16'),  # 1: Muratori RIS 16 (1730)
    ('Annales Rosenveldenses', 'https://www.dmgh.de/mgh_ss_16/index.htm'),  # 1: MGH SS 16
    ('Annales S\\. Jacobi Leodienses', 'https://www.dmgh.de/mgh_ss_16/index.htm'),  # 1: MGH SS 16
    ('Annales Veterocellenses', 'https://www.dmgh.de/mgh_ss_16/index.htm'),  # 1: MGH SS 16
    ('Annals of Clonmacnoise( \\d+)?', 'https://archive.org/details/annalsofclonmacn00murp'),  # 1: Murphy ed. 1896
    ('Anqing fuzhi', 'https://en.wikipedia.org/wiki/Difangzhi'),  # 4: Wikipedia on Chinese local gazetteers
    ('Apian', 'https://en.wikipedia.org/wiki/Petrus_Apianus'),  # 4: Wikipedia on the author
    ('Augustine, De urbis excidio( [\\d.]+)?', 'https://bkv.unifr.ch/works/cpl-312/versions/de-la-ruine-de-rome/divisions/1'),  # 1: French trans. Burlereaux 1869 (BKV)
    ('Bar Hebraeus, Chronography', 'https://archive.org/details/b31365334'),  # 1: Budge trans. 1932
    ('Berthold of Zwiefalten, Chronicon', 'https://www.dmgh.de/mgh_ss_10/index.htm'),  # 1: MGH SS 10
    ('Boece, Scotorum historia appendix', 'https://en.wikipedia.org/wiki/Hector_Boece'),  # 4: Wikipedia on the author (appendix in 1574 Ferrerius ed.)
    ('Britton 1937', 'https://search.worldcat.org/search?q=Britton+%22meteorological+chronology+to+A.D.+1450%22'),  # 3: WorldCat search: Geophysical Memoirs 70
    ('Burchard of Ursperg, Chronicon', 'https://www.dmgh.de/mgh_ss_rer_germ_16/index.htm'),  # 1: MGH SS rer. Germ. 16 (Holder-Egger & Simson 1916)
    ('Camerarius', 'https://en.wikipedia.org/wiki/Joachim_Camerarius'),  # 4: Wikipedia on the author
    ('Cassiodorus, Chronica', 'https://www.dmgh.de/mgh_auct_ant_11/index.htm'),  # 1: MGH Auct. ant. 11 (Mommsen 1894)
    ('Cavitelli', 'https://archive.org/details/bub_gb_iX0fpjY_U9EC'),  # 1: Annales Cremonenses 1588
    ('Changshan xianzhi', 'https://en.wikipedia.org/wiki/Difangzhi'),  # 4: Wikipedia on Chinese local gazetteers
    ('Chronica apostolorum et imperatorum Basileensia', 'https://www.dmgh.de/mgh_ss_31/index.htm'),  # 1: MGH SS 31 (Chronicon pontificum et imperatorum Basileense), probable
    ('Chronicle of Angers', 'https://archive.org/details/recueildannalesa00halp'),  # 1: Halphen, Recueil d'annales angevines 1903
    ('Chronicle of Poitou', 'https://archive.org/details/comtographieou01ping'),  # 4: no ed. found; cited via Pingré 1783 vol. 1
    ('Chronicon Bossianum', 'https://it.wikipedia.org/wiki/Donato_Bossi'),  # 4: Wikipedia on Donato Bossi
    ('Chronicon Estense', 'https://archive.org/details/RerumItalicarumScriptores15'),  # 1: Muratori RIS 15 (1729)
    ('Chronicon Rotomagense', 'https://archive.org/details/comtographieou01ping'),  # 4: no ed. found; cited via Pingré 1783 vol. 1
    ('Cicero, Div\\.( [\\d.]+)?', 'https://www.thelatinlibrary.com/cicero/divinatione1.shtml'),  # 1: Latin Library, De divinatione 1
    ('Claudian, IV Cons\\. Hon\\.( [\\d–-]+)?', 'https://penelope.uchicago.edu/Thayer/E/Roman/Texts/Claudian/De_IV_Consulatu_Honorii*.html'),  # 1: LacusCurtius, Loeb text
    ('Comiers', 'https://archive.org/details/bub_gb_14L10T4GVgoC'),  # 1: La nature et presage des cometes 1665
    ('Cosmae chronica, continuatio canonicorum Wissegradensium', 'https://www.dmgh.de/mgh_ss_9/index.htm'),  # 1: MGH SS 9
    ('Cromer( \\d+)?', 'https://archive.org/details/bub_gb_Tk5gqoktPysC'),  # 1: De origine et rebus gestis Polonorum, 1568 ed.
    ('Curtis 1908', 'https://archive.org/details/northamericanind0003vari'),  # 1: The North American Indian vol. 3, 1908
    ('Dai Viet su ky', 'https://zh.wikisource.org/wiki/大越史記全書'),  # 1: Wikisource text
    ('Dempsey 1965', 'https://search.worldcat.org/search?q=Dempsey+%22Blackfoot+winter+count%22'),  # 3: WorldCat search: Glenbow occasional paper 1
    ('Dlugosz( \\d+)?', 'https://en.wikipedia.org/wiki/Jan_Długosz'),  # 4: Wikipedia on the author
    ('Durán 1867', 'https://archive.org/details/historiadelasind01dur'),  # 1: Ramírez ed. vol. 1, 1867
    ('Einhard, Vita Karoli', 'https://www.dmgh.de/mgh_ss_rer_germ_25/index.htm'),  # 1: MGH SS rer. Germ. 25 (Holder-Egger 1911)
    ('Engelhus, Chronicon', 'https://archive.org/details/scriptoresrerumbrunsvicensium1'),  # 1: Leibniz, SS rer. Brunsvic. (Engelhus in vol. 2)
    ('Eutychius', 'https://archive.org/details/CheikhoEutychiiPatriarchaeAlexandriniAnnalesPart1'),  # 1: Cheikho ed. (CSCO)
    ('Flodoard, Annales', 'https://archive.org/details/lesannalesdeflod00floduoft'),  # 1: Lauer ed. 1905
    ('Foresti, Supplementum chronicarum( \\d+)?', 'https://archive.org/details/A3350661'),  # 1: Supplementum chronicarum 1486
    ('Funccius', 'https://archive.org/details/bib_fict_9736975'),  # 1: Funck, Chronologia 1601
    ('Garcilaso 1609, bk\\. \\d+ ch\\. \\d+', 'https://archive.org/details/comentarios-reales-de-los-incas-1609'),  # 1: Comentarios reales 1609
    ('Garcilaso 1617, bk\\. \\d+ ch\\. \\d+', 'https://archive.org/details/historiagenerald00vega'),  # 1: Historia general del Peru 1617
    ('George the Monk', 'https://archive.org/details/theophanesconti00theogoog'),  # 1: Bonn CSHB Theophanes Continuatus etc. 1838
    ('Gesta Stephani', 'https://archive.org/details/chroniclesofreig03howl'),  # 1: Howlett, Chronicles vol. 3 (RS 82)
    ('Ghirardacci, Historia di Bologna( [\\d.]+)?', 'https://archive.org/details/dellahistoriadib00ghir'),  # 1: Della historia di Bologna 1605
    ('Glenbow Museum n\\.d\\.', 'https://en.wikipedia.org/wiki/Glenbow_Museum'),  # 4: Wikipedia on the Glenbow Museum
    ('Grandes Chroniques de France', 'https://archive.org/details/lesgrandeschroni06viar'),  # 1: Viard ed. vol. 6
    ('Guglielmo Schiavina, Annales Alexandrini', 'https://archive.org/details/HistoriaePatriaeMonumenta11'),  # 1: Historiae patriae monumenta (1863)
    ('Haishan ji', 'https://zh.wikisource.org/wiki/隋煬帝海山記'),  # 1: Wikisource text
    ('Hejian xianzhi', 'https://en.wikipedia.org/wiki/Difangzhi'),  # 4: Wikipedia on Chinese local gazetteers
    ('Henry Knighton', 'https://archive.org/details/chroniconhenrici01knig'),  # 1: Lumby ed. vol. 1 (RS 92)
    ('Herodian 1\\.14(\\.\\d+)?', 'https://www.tertullian.org/fathers/herodian_01_book1.htm'),  # 1: Echols trans. 1961, book 1
    ('Historia Bononiensis', 'https://archive.org/details/RerumItalicarumScriptores18'),  # 1: Muratori RIS 18 (Historia miscella Bononiensis)
    ('Honorius Augustodunensis, Summa et imago mundi', 'https://www.dmgh.de/mgh_ss_10/index.htm'),  # 1: MGH SS 10
    ('Howard 1960a', 'https://archive.org/details/bulletin1731960smit/page/335'),  # 1: BAE Bull. 173 (Anth. Pap. 61), pp. 335-416
    ('Howard 1960b', 'https://doi.org/10.2307/480740'),  # 2: Ethnohistory 7
    ('Howard 1976', 'https://doi.org/10.1080/2052546.1976.11908760'),  # 2: Plains Anthropologist memoir 11
    ('Hunan tongzhi( \\d+)?', 'https://en.wikipedia.org/wiki/Difangzhi'),  # 4: Wikipedia on Chinese local gazetteers
    ("Ibn 'Isa", 'https://archive.org/details/20221020_20221020/page/n115/mode/2up'),
    ('Ibn al-Athir, al-Kamil, AH \\d+', 'https://archive.org/details/kamil-Tornberg'),  # 1: Tornberg ed. (1851-76)
    ('Ibn al-Qalanisi, Tarikh Dimashq', 'https://archive.org/details/tarikhabiyala00ibnauoft'),  # 1: Amedroz ed. 1908
    ("Ibn Iyas, Bada'i' al-zuhur, AH \\d+", 'https://en.wikipedia.org/wiki/Ibn_Iyas'),  # 4: Wikipedia on the author
    ('Ibn Tulun', 'https://ar.wikipedia.org/wiki/ابن_طولون_الصالحي'),  # 4: Arabic Wikipedia on the author
    ('Jeungbo munheon bigo( \\d+)?', 'https://zh.wikisource.org/wiki/增補文獻備考'),  # 1: Wikisource text
    ('Jiaxing fuzhi', 'https://en.wikipedia.org/wiki/Difangzhi'),  # 4: Wikipedia on Chinese local gazetteers
    ('Jingyan xianzhi', 'https://en.wikipedia.org/wiki/Difangzhi'),  # 4: Wikipedia on Chinese local gazetteers
    ('John K\\. Bear count', 'https://doi.org/10.1080/2052546.1976.11908760'),  # 2: Howard 1976, Plains Anthropologist
    ('John of Worcester, Chronicle', 'https://archive.org/details/florentiiwigorni02flor'),  # 1: Thorpe ed. vol. 2, 1849
    ('Kazi Ahmad Ghaffari, Nigaristan', 'https://en.wikipedia.org/wiki/Ahmad_Ghaffari_Qazvini'),  # 4: Wikipedia on the author
    ('Konendai shiki', 'https://ui.adsabs.harvard.edu/abs/1958SCoA....2..131I'),  # 4: no ed. found; cited via Imoto & Hasegawa 1958
    ('Lampridius, Life of Commodus', 'https://penelope.uchicago.edu/Thayer/E/Roman/Texts/Historia_Augusta/Commodus*.html'),  # 1: LacusCurtius, Historia Augusta
    ('Leo the Deacon, History [\\d.]+', 'https://archive.org/details/leonisdiaconica00theogoog'),  # 1: Bonn CSHB ed. 1828
    ('Liudprand, Antapodosis( \\d+)?', 'https://www.dmgh.de/mgh_ss_rer_germ_41/index.htm'),  # 1: MGH SS rer. Germ. 41 (Becker 1915)
    ('Lubienietzki 1667', 'https://archive.org/details/bub_gb_ed6PpMG3aVsC'),  # 1: Theatrum cometicum (1681 issue)
    ('Lydus, De ostentis( \\d+)?', 'https://archive.org/details/joanneslaurenti00wachgoog'),  # 1: Wachsmuth ed. 1897
    ('Malvecius, Chronicon', 'https://archive.org/details/RerumItalicarumScriptores14'),  # 1: Muratori RIS 14 (Chronicon Brixianum)
    ('Matteo Villani, Cronica( \\d+)?', 'https://archive.org/details/b29325365_0001'),  # 1: Moutier ed. 1825 vol. 1
    ('Matthew Paris, Chronica maiora', 'https://archive.org/details/matthiparisiens01luargoog'),  # 1: Luard ed. (RS 57)
    ('McAfee & Barlow 2016', 'https://doi.org/10.19130/iifl.tlalocan.1952.360'),  # 2: Tlalocan 3(2), Anales de San Gregorio Acapulco
    ('Meteoritical Bulletin Database \\(Nogata\\)', 'https://www.lpi.usra.edu/meteor/metbull.php?sea=Nogata&sfor=names&stype=exact'),  # 1: MetBull name search Nogata (site blocks bots; unverified)
    ('Miechowita( \\d+)?', 'https://archive.org/details/chronicaabortupo00miec'),  # 1: Chronica Polonorum 1521
    ('Ming shilu', 'https://zh.wikisource.org/wiki/明實錄'),  # 1: Wikisource text
    ('Mizu kagami', 'https://ja.wikisource.org/wiki/水鏡'),  # 1: Wikisource text
    ("Muhammad 'Ali, Burhan al-Futuh", 'https://archive.org/details/the-history-of-india-as-told-by-its-own-historians-vol-8'),  # 1: Elliot & Dowson vol. 8 (extract)
    ('Nektarios, Epitome', 'https://en.wikipedia.org/wiki/Nectarius_of_Jerusalem'),  # 4: Wikipedia on the author
    ('Nicetas Choniates, History', 'https://archive.org/details/nicetaechoniata01chongoog'),  # 1: Bonn CSHB ed. 1835
    ('Nihon temmon shiryo( \\d+)?', 'https://dl.ndl.go.jp/pid/1063788'),  # 1: NDL scan, Kanda 1935
    ('Nongtian yuhua( \\d+)?', 'https://ctext.org/wiki.pl?if=gb&res=6145512'),  # 1: ctext wiki text
    ('Novgorod Third Chronicle( \\d+)?', 'https://psrl.csu.ru/toms/Tom_03.shtml'),  # 1: PSRL vol. 3
    ('Ovalle 1646', 'https://archive.org/details/historicarelacio00oval_0'),  # 1: Historica relacion 1646
    ('Pe Maung Tin & Luce 1923, p\\. \\d+', 'https://archive.org/details/in.ernet.dli.2015.99723'),  # 1: Glass Palace Chronicle 1923
    ('Pier Candido Decembrio', 'https://archive.org/details/RerumItalicarumScriptores20'),  # 1: Muratori RIS 20 (Vita Philippi Mariae)
    ('Polydore Vergil( \\d+)?', 'https://archive.org/details/bub_gb_LcXYNKVo1swC'),  # 1: Anglica historia, Basel 1534
    ("Povest' vremennykh let( \\d+)?", 'https://ru.wikisource.org/wiki/Повесть_временных_лет'),  # 1: Wikisource text
    ('Pseudo-Sphrantzes, Chronicon Maius', 'https://archive.org/details/fallofbyzantine00gerg'),  # 1: Philippides trans. 1980
    ('Ptolemy of Lucca, Historia ecclesiastica', 'https://archive.org/details/RerumItalicarumScriptores11'),  # 1: Muratori RIS 11
    ('Raczka 1979', 'https://search.worldcat.org/search?q=Raczka+%22Winter+count%22+Blackfoot'),  # 3: WorldCat search
    ('Ralph of Coggeshall, Chronicon Anglicanum', 'https://archive.org/details/ChroniconAnglicanum'),  # 1: Stevenson ed. 1875 (RS 66)
    ('Riccioli( 1651)?', 'https://archive.org/details/bub_gb_KcKeqsUu7FwC'),  # 1: Almagestum novum 1651
    ('Robert of Torigni, Chronica', 'https://archive.org/details/chroniclesofreig04howl'),  # 1: Howlett, Chronicles vol. 4 (RS 82)
    ('Roger of Howden, Chronica', 'https://archive.org/details/chronicamagistri01roge'),  # 1: Stubbs ed. vol. 1 (RS 51)
    ('Rosales, Historia general del Reyno de Chile', 'https://archive.org/details/historiageneral01rosagoog'),  # 1: Vicuña Mackenna ed. 1877
    ('SAA 8 303 \\(Oracc\\)', 'https://oracc.museum.upenn.edu/saao/saa08/P236917'),  # 1: Oracc SAAo
    ('SAA 8 35 \\(Oracc\\)', 'https://oracc.museum.upenn.edu/saao/saa08/P336584'),  # 1: Oracc SAAo
    ('Saba Malaspina( [\\d.]+)?', 'https://www.dmgh.de/mgh_ss_35/index.htm'),  # 1: MGH SS 35 (Koller & Nitschke 1999)
    ('Schove & Ho 1959', 'https://search.worldcat.org/search?q=%22Journal+of+the+British+Astronomical+Association%22'),  # 3: JBAA 69 (not on ADS); WorldCat journal search
    ('Sepúlveda y Herrera 1995', 'https://search.worldcat.org/search?q=Sep%C3%BAlveda+%22Anales+mexicanos%22'),  # 3: WorldCat search: Anales mexicanos
    ('Shanxi tongzhi', 'https://en.wikipedia.org/wiki/Difangzhi'),  # 4: Wikipedia on Chinese local gazetteers
    ('Shiryo soh?ran', 'https://ja.wikipedia.org/wiki/史料綜覧'),  # 4: Japanese Wikipedia on the work
    ('Sifridus presbyter, Epitome', 'https://www.dmgh.de/mgh_ss_25/index.htm'),  # 1: MGH SS 25
    ('Sigonius', 'https://en.wikipedia.org/wiki/Carlo_Sigonio'),  # 4: Wikipedia on the author
    ('Simeon of Durham, Historia regum', 'https://archive.org/details/symeonismonachiopera2'),  # 1: Arnold ed. vol. 2 (RS 75)
    ('Socrates, HE( [\\d.]+)?', 'https://www.newadvent.org/fathers/26016.htm'),  # 1: NPNF trans., book 6
    ('Srivara, Jaina-Rajatarangini', 'https://archive.org/details/in.ernet.dli.2015.38805'),  # 1: Dutt trans. 1898
    ('Stepanos Taronetsi, Universal History', 'https://archive.org/details/desstephanosvont00step'),  # 1: Gelzer & Burckhardt trans. 1907
    ('Suka, Rajatarangini \\(Dutt 1898, p\\. \\d+\\)', 'https://archive.org/details/in.ernet.dli.2015.38805'),  # 1: Dutt trans. 1898
    ('Symeon Magister, Annales', 'https://archive.org/details/theophanesconti00theogoog'),  # 1: Bonn CSHB ed. 1838
    ('Taiyuan xianzhi( \\d+)?', 'https://en.wikipedia.org/wiki/Difangzhi'),  # 4: Wikipedia on Chinese local gazetteers
    ('Tarikh-i Alfi', 'https://en.wikipedia.org/wiki/Tarikh-i_Alfi'),  # 4: Wikipedia on the work
    ('Theophanes', 'https://archive.org/details/bub_gb_QlPPAAAAMAAJ'),  # 1: de Boor ed. 1883
    ('Thomas Walsingham, Historia Anglicana', 'https://archive.org/details/historiaanglican01wals'),  # 1: Riley ed. vol. 1 (RS 28)
    ('Tommaso Fecini, Cronaca senese', 'https://search.worldcat.org/search?q=%22Cronache+senesi%22+Lisini+Iacometti'),  # 3: WorldCat search: Cronache senesi, RIS2 15.6
    ('Townsend 2010(, [\\d–-]+)?', 'https://search.worldcat.org/search?q=Townsend+%22Here+in+This+Year%22'),  # 3: WorldCat search: Stanford UP 2010
    ('Vaquero et al\\. 2000', 'https://doi.org/10.3989/alqantara.2000.v21.i1.413'),  # 2: Al-Qantara 21
    ('Wenxian tongkao( \\d+)?', 'https://zh.wikisource.org/wiki/文獻通考'),  # 1: Wikisource text (partial)
    ('William of Newburgh, Historia rerum Anglicarum', 'https://archive.org/details/chroniclesofreig01howl'),  # 1: Howlett, Chronicles vol. 1 (RS 82)
    ('Wudai huiyao 11', 'https://zh.wikisource.org/wiki/五代會要/卷十一'),  # 1: Wikisource juan 11
    ('Wudai huiyao( \\d+)?', 'https://zh.wikisource.org/wiki/五代會要'),  # 1: Wikisource text
    ('Xu Wenxian tongkao( \\d+)?', 'https://zh.wikipedia.org/wiki/續文獻通考'),  # 4: Chinese Wikipedia on the work
    ('Yanzhoufu Caoxianzhi( \\d+)?', 'https://en.wikipedia.org/wiki/Difangzhi'),  # 4: Wikipedia on Chinese local gazetteers
    ('Zapata y Mendoza 1995(, [\\d–-]+)?', 'https://search.worldcat.org/search?q=Zapata+y+Mendoza+%22Historia+cronol%C3%B3gica+de+la+noble+ciudad+de+Tlaxcala%22'),  # 3: WorldCat search
    ('Zhending xianzhi', 'https://en.wikipedia.org/wiki/Difangzhi'),  # 4: Wikipedia on Chinese local gazetteers
    ('Abbott 1865', 'https://ui.adsabs.harvard.edu/abs/1865MNRAS..25..197A'),  # 2: Abbott, On a New Comet observed in Australia, MNRAS 25 (also: Pap. Proc. R. Soc.
    ("ADART -105A rev\\. A26' \\(Oracc\\)", 'https://oracc.museum.upenn.edu/adsd/adart3/X301051'),  # 1: Oracc ADsD text -105A
    ("ADART -129A1 rev\\. 10' \\(Oracc\\)", 'https://oracc.museum.upenn.edu/adsd/adart3/X301291'),  # 1: Oracc ADsD text -129A1
    ("ADART -143A flake 21' \\(Oracc\\)", 'https://oracc.museum.upenn.edu/adsd/adart3/X301431'),  # 1: Oracc ADsD text -143A
    ('ADART -309 obv\\. 10 \\(Oracc\\)', 'https://oracc.museum.upenn.edu/adsd/adart1/X103090'),  # 1: Oracc ADsD text -309
    ("ADART -343 rev\\. 10', 12', 18' \\(Oracc\\)", 'https://oracc.museum.upenn.edu/adsd/adart1/X103430'),  # 1: Oracc ADsD text -343
    ('ADART -418A obv\\. 7-8, 12 \\(Oracc\\)', 'https://oracc.museum.upenn.edu/adsd/adart1/X104181'),  # 1: Oracc ADsD text -418A
    ('Adlzreitter, Annales Boicae gentis', 'https://archive.org/details/11683767bsb'),  # 1: Adlzreitter, Annales Boicae gentis, Frankfurt 1710 (BSB scan)
    ('al-Jawhari', 'https://en.wikipedia.org/wiki/Nur_al-Din_Ali_ibn_Da%27ud_al-Jawhari_al-Sayrafi'),  # 4: Wikipedia on al-Jawhari al-Sayrafi (Nuzhat al-nufus)
    ('al-Maqrizi, al-Suluk', 'https://shamela.ws/book/6667'),  # 1: al-Suluk, ed. Ata (Beirut 1997), Shamela
    ("al-Mas'udi, Muruj al-dhahab", 'https://archive.org/details/bub_gb_dsGO2_tsVWYC'),  # 1: Les Prairies d'or, ed./tr. Barbier de Meynard (Paris 1864)
    ('al-Suyuti, Husn al-muhadara', 'https://shamela.ws/book/3283'),  # 1: Husn al-muhadara, ed. Abu al-Fadl Ibrahim (1967), Shamela
    ('Alberic of Trois-Fontaines', 'https://www.dmgh.de/mgh_ss_23/'),  # 1: MGH SS 23 (Chronica Albrici)
    ('Ammianus (?P<n>\\d+)\\.[\\d.\\-]+', 'https://www.thelatinlibrary.com/ammianus/{n}.shtml'),  # 1: Latin Library, Ammianus by book
    ('Annales Cameracenses', 'https://www.dmgh.de/mgh_ss_16/'),  # 1: MGH SS 16
    ('Annales de Waverleia', 'https://archive.org/details/annalesmonastici02luar'),  # 1: Luard, Annales monastici vol. 2 (Rolls Series 1865)
    ('Annales Flandriae', 'https://dspace.library.uu.nl/handle/1874/428568'),  # 1: Meyerus, Commentarii sive Annales rerum Flandricarum (Antwerp 1561), Utrecht UL
    ('Annales Hirsaugienses', 'https://archive.org/details/bub_gb_3whCAAAAcAAJ'),  # 1: Trithemius, Annales Hirsaugienses (St Gallen 1690)
    ('Annales Neresheimenses', 'https://www.dmgh.de/mgh_ss_10/'),  # 1: MGH SS 10
    ('Annales S\\. Blasii', 'https://www.dmgh.de/mgh_ss_17/'),  # 1: MGH SS 17 (volume not checked page by page)
    ('Annales S\\. Nicasii Remenses', 'https://www.dmgh.de/mgh_ss_13/'),  # 1: MGH SS 13
    ('Annalista Saxo', 'https://www.dmgh.de/mgh_ss_6/'),  # 1: MGH SS 6 (Waitz)
    ('Annals of Margam', 'https://archive.org/details/annalesmonastici01luar'),  # 1: Luard, Annales monastici vol. 1 (Rolls Series 1864)
    ('Antiquitates Constantinopolis', 'https://archive.org/details/georgiicodiniex00lambgoog'),  # 1: Codinus, Excerpta de antiquitatibus Constantinopolitanis (Bonn 1843)
    ('Appian, BC (?P<n>\\d+)\\.[\\d\\-]+', 'https://penelope.uchicago.edu/Thayer/E/Roman/Texts/Appian/Civil_Wars/{n}*.html'),  # 1: Appian, Civil Wars, Loeb tr. on LacusCurtius
    ('Badauni, Muntakhab al-tawarikh', 'https://archive.org/details/in.ernet.dli.2015.533974'),  # 1: Muntakhabu-t-tawarikh vol. 2, tr. Lowe (1899)
    ('Basurah 2012 no\\. \\d+', 'https://arxiv.org/abs/1210.3941'),  # 2: Basurah 2012, arXiv
    ('Best 1899, p\\. (?P<p>\\d+)', 'https://archive.org/details/journal-of-the-polynesian-society_1899_8/page/{p}'),  # 1: Journal of the Polynesian Society vol. 8 (1899)
    ('Best 1922, pp?\\. [\\d, \\-]+', 'https://www.knowledge-basket.co.nz/kete/taonga/contents/taonga/text/dm/dm3.html'),  # 1: Best, Astronomical Knowledge of the Maori (Dominion Museum Monograph 3, 1922)
    ('Best 1955, pp?\\. [\\d, \\-]+', 'https://www.knowledge-basket.co.nz/kete/taonga/contents/taonga/text/dm/dm3.html'),  # 1: 1955 reprint of Dominion Museum Monograph 3; online text of 1922 ed.
    ('Bonfini, Rerum Ungaricarum decades [\\d.]+', 'https://archive.org/details/bub_gb_NBPp2aOaL0AC'),  # 1: Bonfini, Rerum Ungaricarum decades (Basel 1543)
    ('Brother Giles \\(Ægid\\., cited by Struyck\\)', 'https://en.wikipedia.org/wiki/Gilles_Li_Muisis'),  # 4: Wikipedia on Gilles Li Muisis (identification of Aegidius probable, not certain)
    ('Bustamante 1845', 'https://archive.org/details/apuntesparalahi00bustgoog'),  # 1: Bustamante, Apuntes para la historia del gobierno de Santa-Anna (Mexico 1845)
    ('Cardan', 'https://archive.org/details/hieronymicardani00card'),  # 1: Cardano, De subtilitate (1580); which Cardano work Pingré used is not certain
    ('Cassiodorus, Variae 12\\.\\d+', 'https://www.thelatinlibrary.com/cassiodorus/varia12.shtml'),  # 1: Latin Library, Variae book 12
    ('Cavitelli, Annales Cremonenses', 'https://archive.org/details/bub_gb_iX0fpjY_U9EC'),  # 1: Cavitelli, Annales (Cremona 1588)
    ('Chimalpahin 2006, [\\d\\-–]+', 'https://www.sup.org/books/title/?id=10319'),  # 3: Annals of His Time (Stanford UP 2006), publisher page
    ('Chronica regia Coloniensis \\(Annales Colonienses maximi\\)', 'https://www.dmgh.de/mgh_ss_rer_germ_18/'),  # 1: MGH SS rer. Germ. 18 (Waitz 1880)
    ('Chronicle of Maillezais', 'https://archive.org/details/chroniquesdesgl00mabigoog'),  # 1: Marchegay & Mabille, Chroniques des églises d'Anjou (1869), with Chronicon Malle
    ('Chronicle of Tours', 'https://search.worldcat.org/search?q=ti%3ARecueil+de+chroniques+de+Touraine'),  # 3: WorldCat search for Salmon, Recueil de chroniques de Touraine (1854); no free sc
    ('Chronicon Bothonis', 'https://de.wikipedia.org/wiki/Cronecken_der_Sassen'),  # 4: Wikipedia (de) on Bote's Cronecken der Sassen
    ('Chronicon Moissiacense', 'https://www.dmgh.de/mgh_ss_1/'),  # 1: MGH SS 1
    ('Chronicon S\\. Aegidii', 'https://www.dmgh.de/mgh_ss_30_1/'),  # 1: MGH SS 30,1 (Chronica S. Aegidii Brunswicensis); contents not checked
    ('Cieza de León', 'https://archive.org/details/travelsofpedrode33ciez'),  # 1: Cieza de León, Travels (Chronicle of Peru pt 1), tr. Markham, Hakluyt 1864
    ("Clémencet, L'art de vérifier les dates", 'https://archive.org/details/bub_gb_MAg7AAAAcAAJ'),  # 1: L'art de vérifier les dates (1819 ed.)
    ('continuation of Sigebert of Gembloux \\(ed\\. with Anselm of Gembloux\\)', 'https://www.dmgh.de/mgh_ss_6/'),  # 1: MGH SS 6 (Sigebert and continuations)
    ('Cosmae chronica, continuatio monachi Sazavensis', 'https://www.dmgh.de/mgh_ss_9/'),  # 1: MGH SS 9
    ('Cronica gestorum in partibus Lombardie', 'https://archive.org/details/cronicagestorum00bonagoog'),  # 1: RIS2 22.3, ed. Bonazzi (1904)
    ('Cyril of Jerusalem, Letter to Constantius \\d+', 'https://en.wikipedia.org/wiki/Cyril_of_Jerusalem'),  # 4: Wikipedia on Cyril (no free text of the letter found; ed. PG 33)
    ('Dainihonshi 359', 'https://dl.ndl.go.jp/pid/770006/1/42'),  # 1: Dainihonshi treatises (NDL)
    ('Diarium Parmense', 'https://archive.org/details/RerumItalicarumScriptores22'),  # 1: Muratori, RIS 22 (1733)
    ('Dlugosz, Annales( \\d+)?', 'https://archive.org/details/jbc.bj.uj.edu.pl.NDIGSTDR011225'),  # 1: Dlugosz, Historiae Polonicae libri XII (Leipzig 1711)
    ('Dutt 1898, pp?\\. (?P<p>\\d+)(-\\d+)?', 'https://archive.org/details/kingsofkashmira03kalhuoft/page/{p}'),  # 1: Dutt, Kings of Kashmira vol. 3 (1898)
    ('Ekkehard of Aura, Chronicon', 'https://www.dmgh.de/mgh_ss_6/'),  # 1: MGH SS 6
    ('Enomoto 1902', 'https://ja.wikipedia.org/wiki/%E6%B5%81%E6%98%9F%E5%88%80'),  # 4: Wikipedia (ja) on Enomoto's Ryuseito and his 1902 Ryuseito kiji
    ('Eyre 1845, pp?\\. (?P<p>\\d+)(-\\d+)?', 'https://archive.org/details/journalsofexpedi02eyre/page/{p}'),  # 1: Eyre, Journals of Expeditions vol. 2 (1845)
    ('Florence of Worcester', 'https://archive.org/details/florentiiwigorni01flor'),  # 1: Thorpe, Florentii Wigorniensis Chronicon vol. 1 (1848)
    ('Fracastoro, Homocentrica \\d+', 'https://archive.org/details/bub_gb_stLnVvFizA0C'),  # 1: Fracastoro, Homocentrica (Venice 1538)
    ('Fuso ryakki', 'https://dl.ndl.go.jp/pid/991096'),  # 1: Kokushi taikei vol. 6 (1897), NDL
    ('Gemma Frisius', 'https://en.wikipedia.org/wiki/Gemma_Frisius'),  # 4: Wikipedia on Gemma Frisius
    ('Georgios Hamartolos, Chronicon', 'https://archive.org/details/georgiimonachic00boorgoog'),  # 1: de Boor, Georgii monachi chronicon vol. 2 (1904)
    ('Gesta Treverorum', 'https://www.dmgh.de/mgh_ss_24/'),  # 1: MGH SS 24 (Gesta Treverorum continuationes)
    ('Giacomo Malvecci, Chronicon', 'https://archive.org/details/RerumItalicarumScriptores14'),  # 1: Muratori, RIS 14 (1729), Chronicon Brixianum
    ('Glycas', 'https://archive.org/details/michaelisglycae00glycgoog'),  # 1: Bekker, Michaelis Glycae Annales (Bonn 1836)
    ('Green & Orchiston 2004', 'https://www.researchgate.net/publication/320614698'),  # 2: Archaeoastronomy 18, 110
    ('Guillaume de Nangis', 'https://archive.org/details/chroniquelatined01guiluoft'),  # 1: Géraud, Chronique latine de Guillaume de Nangis vol. 1 (1843)
    ('Hassrick 1964', 'https://www.oupress.com/9780806121406/the-sioux'),  # 3: Univ. of Oklahoma Press page
    ('Helinand of Froidmont', 'https://archive.org/details/patrologiaecursu0212mign'),  # 1: Migne, PL 212 (Helinand, Chronicon)
    ('Hepidannus, Annales', 'https://www.dmgh.de/mgh_ss_1/'),  # 1: MGH SS 1 (Annales Sangallenses maiores / Hepidanni)
    ('Hevelius( 1668)?', 'https://archive.org/details/jbc.bj.uj.edu.pl.NDIGSTDR044098'),  # 1: Hevelius, Cometographia (Danzig 1668)
    ('Historia miscella \\d+', 'https://www.dmgh.de/mgh_auct_ant_2/'),  # 1: MGH Auct. ant. 2 (Droysen)
    ('Horyaku genraishu', 'https://ndlsearch.ndl.go.jp/books/R100000039-I12406170'),  # 3: NDL record, Zoku Nihon zuihitsu taisei bekkan 6 (1982)
    ('Hokaishi nikki', 'https://ndlsearch.ndl.go.jp/books/R100000111-I000019911'),  # 3: NDL record, Zoku Nihon zuihitsu taisei bekkan 10 (1983)
    ("D'Orazio 2007", 'https://doi.org/10.1144/gsl.sp.2007.273.01.17'),  # 2: Geological Society Special Publications 273
    ('Chen Zungui 1984', 'https://zh.wikipedia.org/wiki/%E9%99%88%E9%81%B5%E5%A6%AB'),  # 4: book not online; Chinese Wikipedia on the author
    ('Hugo Floriacensis', 'https://www.dmgh.de/mgh_ss_9/'),  # 1: MGH SS 9
    ('Hyde 1937', 'https://en.wikipedia.org/wiki/George_E._Hyde'),  # 4: Wikipedia on George E. Hyde (Red Cloud's Folk)
    ('Ibn Abi Zar, Rawd al-qirtas \\(Rabat 1976\\) p\\. \\d+', 'https://ar.wikisource.org/wiki/الأنيس_المطرب_بروض_القرطاس'),  # 1: Arabic Wikisource text (not the Rabat 1976 edition)
    ('Ibn al-Dawadari, Kanz al-durar', 'https://shamela.ws/book/18147'),  # 1: Kanz al-durar (Cairo 1961-94), Shamela
    ('Ibn Fadlan, Risala', 'https://en.wikipedia.org/wiki/Ahmad_ibn_Fadlan'),  # 4: Wikipedia on Ibn Fadlan
    ('Ibn Kathir, al-Bidaya wa-l-nihaya', 'https://shamela.ws/book/23708'),  # 1: al-Bidaya wa-l-nihaya (Sa'ada ed.), Shamela
    ('Iperius', 'https://archive.org/details/ThesaurusNovusAnecdotorum3'),  # 1: Martène & Durand, Thesaurus novus anecdotorum 3 (1717), Chronicon Sithiense
    ('Jiangsu Pingwangzhi \\d+', 'https://search.worldcat.org/search?q=%E5%B9%B3%E6%9C%9B%E5%BF%97'),  # 3: WorldCat search for Pingwang zhi
    ('Jiaxing xianzhi( \\d+)?', 'https://search.worldcat.org/search?q=%E5%98%89%E8%88%88%E7%B8%A3%E5%BF%97'),  # 3: WorldCat search for Jiaxing xianzhi
    ('Jizhou zhi', 'https://search.worldcat.org/search?q=%E5%90%89%E5%B7%9E%E5%BF%97'),  # 3: WorldCat search for Jizhou zhi
    ('Qizhou zhi', 'https://search.worldcat.org/search?q=%E8%98%84%E5%B7%9E%E5%BF%97'),  # WorldCat search for Qizhou zhi
    ('John Lydus, De ostentis \\d+', 'https://archive.org/details/ioannislaurentii00lydu'),  # 1: Wachsmuth, Lydus De ostentis (Teubner 1897)
    ('Jordanus, Chronicon', 'https://search.worldcat.org/search?q=Jordanus+Chronicon'),  # 3: WorldCat search; edition not identified
    ('Keating 1824', 'https://archive.org/details/narrativeofexped01keat'),  # 1: Keating, Narrative of an Expedition vol. 1 (1824)
    ('Krey 1921', 'https://archive.org/details/firstcrusadeacco00krey'),  # 1: Krey, The First Crusade (1921)
    ('Laurentian chronicle \\d+', 'https://archive.org/details/Complete_Collection_of_Russian_Chronicles_1926_Vol_1_Laurentian_Chronicle'),  # 1: PSRL vol. 1 (1926)
    ('Leovitius', 'https://archive.org/details/bim_early-english-books-1475-1640_de-coniunctionibus-magni_geowitz-cyp-von_1573'),  # 1: Leowitz, De coniunctionibus magnis (London 1573)
    ('Lone Dog, The Swan, Cloud Shield, Iron Shell and Ironhawk counts', 'https://www.gutenberg.org/ebooks/54643'),  # 1: Mallery 1886, Pictographs (Gutenberg)
    ('L(?:uo|e)jiao siyu', 'https://zh.wikisource.org/wiki/樂郊私語'),  # 1: Chinese Wikisource
    ('Magdeburg Centuries', 'https://archive.org/details/bub_gb_lb4IceI1_gUC'),  # 1: Ecclesiastica historia (Basel 1574 vol.); centuria not checked
    ('Manilius 1\\.[\\d\\-]+', 'https://www.thelatinlibrary.com/manilius1.html'),  # 1: Latin Library, Astronomica 1
    ('Matthew of Edessa, Chronicle( [\\d.]+)?', 'https://archive.org/details/india.history.resource.87168'),  # 1: Dulaurier, Bibliothèque historique arménienne (1858), French tr.
    ('Matthew Paris, Chronica majora', 'https://archive.org/details/matthiparisien03pari'),  # 1: Luard, Chronica majora vol. 3 (Rolls Series 1876)
    ('Meigetsuki', 'https://dl.ndl.go.jp/pid/991253'),  # 1: Meigetsuki vol. 1 (Kokusho kankokai 1911), NDL
    ('Meteoritical Bulletin Database \\(Veramin\\)', 'https://www.lpi.usra.edu/meteor/metbull.php?code=24162'),  # 1: MetBull entry Veramin (code from NASA landings data)
    ('Miechowita, Chronica Polonorum \\d+', 'https://archive.org/details/chronicaabortupo00miec'),  # 1: Miechowita, Chronica Polonorum (Kraków 1521)
    ('Ming Xiaozong shilu \\d+', 'https://ctext.org/wiki.pl?if=gb&res=6114372'),  # 1: Ctext Ming shilu: Xiaozong shilu
    ('Mizukagami', 'https://ja.wikisource.org/wiki/水鏡'),  # 1: Japanese Wikisource
    ('Nan Qi shu (?P<n>\\d+)', 'https://github.com/kanripo/KR2a0017/blob/master/KR2a0017_{n:03d}.txt'),  # 1: Kanripo Nan Qishu
    ('Neuhäuser et al\\. 2016b', 'https://www2.astro.uni-jena.de/images/stories/aiu/terra/Neuh_JHA2016_SNe_final.pdf'),  # Yemeni reports of SN 1572 and SN 1604, JHA 47
    ('Neuhäuser et al\\. 2016', 'https://doi.org/10.1177/0003702816645734'),  # 2: Tycho Brahe, Abu Mashar and the comet beyond Venus, JHA 47
    ('Neuhäuser et al\\. 2017a', 'https://doi.org/10.1002/asna.201613139'),  # 2: Yemeni reports of SN 1006, AN 338
    ('Neuhäuser et al\\. 2017b', 'https://doi.org/10.1002/asna.201613200'),  # 2: Ibn Sina on SN 1006, AN 338
    ('Nicolò Barbaro, Giornale', 'https://archive.org/details/giornale-dell-assedio-di-costantinopoli-1453-1856'),  # 1: Barbaro, Giornale, ed. Cornet (1856)
    ('Nikephoros Gregoras \\d+', 'https://archive.org/details/nicephorigregor06schogoog'),  # 1: Gregoras, Byzantina historia vol. 1 (Bonn 1829)
    ('Novgorod First Chronicle \\d+', 'https://archive.org/details/chronicleofnovgo00michrich'),  # 1: Michell & Forbes tr. (1914)
    ('Nuremberg Chronicle', 'https://archive.org/details/LiberChronicarum'),  # 1: Schedel, Liber chronicarum (1493)
    ('Pachymeres, History', 'https://archive.org/details/bub_gb_0-YPAAAAQAAJ'),  # 1: Bekker, Pachymeres (Bonn 1835)
    ('Petrarch', 'https://en.wikipedia.org/wiki/Petrarch'),  # 4: Wikipedia on Petrarch; work not named
    ('Imaeda & Kiang 1980', 'https://adsabs.harvard.edu/full/1980JHA....11...77I'),  # 1: ADS scan
    ('Stephenson & Yau 1986', 'https://adsabs.harvard.edu/full/1986QJRAS..27..559S'),  # 1: ADS scan
    ('Pingré 1783', 'https://archive.org/details/comtographieou01ping'),  # 1: Pingré, Cométographie vol. 1
    ('Pingré 1783, p\\. (?P<p>\\d+)', 'https://archive.org/details/comtographieou01ping/page/{p}'),  # 1: Pingré, Cométographie vol. 1, page
    ('Polydore Vergil, Anglica historia \\d+', 'https://philological.cal.bham.ac.uk/polverg/intro.html'),  # 1: Sutton's hypertext edition (Philological Museum); not reachable from here
    ('Powers 1963', 'https://en.wikipedia.org/wiki/Winter_count'),  # 4: Wikipedia on winter counts (Powers, A winter count of the Oglala)
    ('Pseudo-Zachariah, Chronicle [\\d.]+', 'https://archive.org/details/syriacchroniclek00zachuoft'),  # 1: Hamilton & Brooks tr. (1899)
    ('Qidan guozhi \\d+', 'https://zh.wikisource.org/wiki/契丹國志'),  # 1: Chinese Wikisource
    ('Rada & Neuhäuser 2015', 'https://doi.org/10.1002/asna.201412152'),  # 2: AN 336, 249
    ('Regino, Chronicon \\d+', 'https://archive.org/details/reginonisabbatis00regiuoft'),  # 1: Kurze, MGH SS rer. Germ. 50 (1890)
    ('Ripamonti, Historia Mediolanensis \\d+', 'https://archive.org/details/bub_gb_BJcZ2rsLMNwC'),  # 1: Ripamonti, Historiae patriae (1648)
    ('Robert the Monk, Historia Hierosolymitana \\d+', 'https://archive.org/details/RecueilDesHistoriensDesCroisadesOccidentaux3'),  # 1: RHC Occ. 3 (1866)
    ('Rolandino of Padua, Chronicon', 'https://www.dmgh.de/mgh_ss_19/'),  # 1: MGH SS 19
    ('Roupas 2010, pp?\\. [\\d, \\-]+', 'https://www.astro.auth.gr/documents/diplomas/102010_Roupas-ByzantinePhenomena-gr.pdf'),  # 1: Roupas 2010 thesis PDF
    ('SAA 8 309 \\(Oracc\\)', 'https://oracc.museum.upenn.edu/saao/saa08/P236907'),  # 1: Oracc SAAo
    ('SAA 8 396 \\(Oracc\\)', 'https://oracc.museum.upenn.edu/saao/saa08/P237892'),  # 1: Oracc SAAo
    ('Sangang shilue', 'https://zh.wikisource.org/wiki/三岡識略'),  # 1: Chinese Wikisource
    ('Schreiner, Chronica Byzantina Breviora', 'https://search.worldcat.org/search?q=ti%3ADie+byzantinischen+Kleinchroniken'),  # 3: WorldCat search, Schreiner, Die byzantinischen Kleinchroniken (CFHB 12)
    ('Sepúlveda y Herrera 1995, [\\d\\-–]+', 'https://search.worldcat.org/search?q=Anales+mexicanos+Puebla+Tepeaca+Cholula'),  # 3: WorldCat search, Anales mexicanos: Puebla, Tepeaca, Cholula (INAH 1995)
    ('Shen Kuo, Mengxi bitan (?P<n>\\d+)', 'https://zh.wikisource.org/wiki/夢溪筆談/卷{n}'),  # 1: Chinese Wikisource by chapter
    ("Sibt ibn al-'Ajami, Kunuz al-dhahab", 'https://shamela.ws/book/11786'),  # 1: Kunuz al-dhahab (Aleppo 1996), Shamela
    ('Sigebert of Gembloux', 'https://www.dmgh.de/mgh_ss_6/'),  # 1: MGH SS 6
    ('Silliman & Kingsley 1809', 'https://doi.org/10.2307/1004809'),  # 2: Trans. Am. Phil. Soc. 6 (1809)
    ('Sitiankao', 'https://github.com/kanripo/KR2a0030/blob/master/KR2a0030_059.txt'),  # 1: Xin Wudaishi 59, Sitian kao 2 (Kanripo)
    ('Sofia Second Chronicle \\d+', 'https://ru.wikipedia.org/wiki/Софийская_вторая_летопись'),  # 4: Wikipedia (ru)
    ('Srivara, Jaina-Rajatarangini \\(Dutt 1898, p\\. (?P<p>\\d+)\\)', 'https://archive.org/details/kingsofkashmira03kalhuoft/page/{p}'),  # 1: Dutt, Kings of Kashmira vol. 3 (1898)
    ('Stephenson, Willis & Hallinan 2004', 'https://doi.org/10.1046/j.1468-4004.2003.45615.x'),  # 2: A&G 45, 6.15
    ('Suprasl chronicle \\d+', 'https://ru.wikipedia.org/wiki/Супрасльская_летопись'),  # 4: Wikipedia (ru)
    ('Tackius', 'https://search.worldcat.org/search?q=au%3ATackius'),  # 3: WorldCat author search; work not identified
    ('Tale of Nestor-Iskander', 'https://en.wikipedia.org/wiki/Nestor_Iskander%27s_Tale_on_the_Taking_of_Tsargrad'),  # 4: Wikipedia
    ('Taylor, Te Ika a Maui', 'https://archive.org/details/teikamauiornewze1855rich'),  # 1: Taylor, Te Ika a Maui (1855)
    ('Theophanes Continuatus', 'https://archive.org/details/theophanesconti00theogoog'),  # 1: Bekker, Theophanes continuatus (Bonn 1838)
    ('Tianjin fuzhi', 'https://ctext.org/wiki.pl?if=gb&res=553906'),  # 1: Ctext, Tianjin fuzhi (Qing)
    ('Tongcheng xuxiu xianzhi', 'https://search.worldcat.org/search?q=%E6%A1%90%E5%9F%8E%E7%BA%8C%E4%BF%AE%E7%B8%A3%E5%BF%97'),  # 3: WorldCat search
    ('Townsend 2010, [\\d\\-–]+', 'https://doi.org/10.1515/9780804773478'),  # 2: Here in This Year (Stanford UP)
    ('Vergil, Georg\\. 1\\.[\\d\\-]+', 'https://www.thelatinlibrary.com/vergil/geo1.shtml'),  # 1: Latin Library, Georgics 1
    ('Whitby & Whitby 1989', 'https://doi.org/10.3828/978-0-85323-096-0'),  # 2: Chronicon Paschale 284-628 AD (TTH 7)
    ('William of Tocco, Life of Thomas Aquinas', 'https://pims.ca/?p=1282'),  # 3: PIMS ed. Le Brun-Gouanvic (1996), publisher page
    ('Wuding fuzhi \\d+', 'https://ctext.org/wiki.pl?if=gb&res=391148'),  # 1: Ctext Wuding fuzhi (Qing); edition not matched to Yau
    ('Xu Zizhi tongjian', 'https://zh.wikisource.org/wiki/續資治通鑑'),  # 1: Chinese Wikisource
    ('Yasutomi ki', 'https://ja.wikipedia.org/wiki/%E5%BA%B7%E5%AF%8C%E8%A8%98'),  # 4: Wikipedia (ja)
    ('Zapata y Mendoza 1995, [\\d\\-–]+', 'https://catalog.lib.ecu.edu/catalog/1053012'),  # 3: Library record, Historia cronológica de Tlaxcala (1995)
    ('Zoku honcho tsugan', 'https://ja.wikipedia.org/wiki/%E6%9C%AC%E6%9C%9D%E9%80%9A%E9%91%91'),  # 4: Wikipedia (ja) on Honcho tsugan
    ('Ademar of Chabannes, Historia', 'https://www.dmgh.de/mgh_ss_4/index.htm'),  # 1: Historiarum libri III, MGH SS 4 (Waitz 1841) (dMGH)
    ('Aimoin, Historia Francorum', 'https://archive.org/details/RecueilDesHistoriensDesGaules31741'),  # 1: Bouquet, RHF 3 (1741), Aimoin excerpts (archive.org)
    ('Andreas Bergomas, Historia', 'https://www.dmgh.de/mgh_ss_rer_lang_1/index.htm'),  # 1: MGH SS rer. Lang. 1 (Waitz 1878) (dMGH)
    ('Angelus de Tummulillis, Notabilia temporum', 'https://archive.org/details/notabiliatemporu00tumm'),  # 1: Corvisieri ed., Fonti per la storia d'Italia 7 (1890) (archive.org)
    ('Annales Brunwilarenses', 'https://www.dmgh.de/mgh_ss_16/index.htm'),  # 1: MGH SS 16 (dMGH)
    ('Annales Lausannenses', 'https://www.dmgh.de/mgh_ss_24/index.htm'),  # 1: MGH SS 24 (dMGH)
    ('Annales Polonorum', 'https://www.dmgh.de/mgh_ss_19/index.htm'),  # 1: MGH SS 19 (dMGH)
    ('Annales Scheftlarienses minores', 'https://www.dmgh.de/mgh_ss_17/index.htm'),  # 1: MGH SS 17 (dMGH)
    ('Annales Stadenses', 'https://www.dmgh.de/mgh_ss_16/index.htm'),  # 1: MGH SS 16 (dMGH)
    ('Annales Wirziburgenses', 'https://www.dmgh.de/mgh_ss_2/index.htm'),  # 1: MGH SS 2 (dMGH)
    ('Catalogus imperatorum et pontificum Romanorum Cencianus', 'https://www.dmgh.de/mgh_ss_24/index.htm'),  # 1: MGH SS 24 (Weiland) (dMGH)
    ('Chronicon Novalicense', 'https://www.dmgh.de/mgh_ss_7/index.htm'),  # 1: MGH SS 7 (dMGH)
    ('Chronicon S\\. Michaelis in periculo maris', 'https://archive.org/details/bub_gb_AA1UJk28wGQC'),  # 1: Labbe, Nova bibliotheca manuscriptorum 1 (1657) (archive.org)
    ('Conforto da Costoza, Frammenti di storia vicentina', 'https://archive.org/details/p1rerumitalicarums13card'),  # 1: RIS2 13.1 (Steiner ed.) (archive.org)
    ('Continuatio Zwetlensis quarta', 'https://www.dmgh.de/mgh_ss_9/index.htm'),  # 1: MGH SS 9 (dMGH)
    ('Cronaca senese', 'https://archive.org/details/p6arerumitalicarums15card'),  # 1: Cronache senesi, RIS2 15.6 (Lisini & Iacometti) (archive.org)
    ('Galvano Fiamma, Opusculum', 'https://archive.org/details/p4rerumitalicarums12card'),  # 1: Opusculum de rebus gestis ab Azone..., RIS2 12.4 (Castiglioni) (archive.org)
    ('Gesta Boemundi archiepiscopi Treverensis', 'https://www.dmgh.de/mgh_ss_24/index.htm'),  # 1: MGH SS 24 (dMGH)
    ('Guillaume de Nangis, Chronicon', 'https://archive.org/details/chroniquelatined01guiluoft'),  # 1: Geraud ed., Chronique latine, vol. 1 (1843) (archive.org)
    ('Helmold, Chronica Slavorum', 'https://www.dmgh.de/mgh_ss_rer_germ_32/index.htm'),  # 1: MGH SS rer. Germ. 32 (Schmeidler 1937) (dMGH)
    ('Jacobus Malvecius, Chronicon', 'https://archive.org/details/RerumItalicarumScriptores14'),  # 1: Muratori, RIS 14 (1729) (archive.org)
    ('Jiu Wudaishi, Jin annals', 'https://zh.wikisource.org/wiki/%E8%88%8A%E4%BA%94%E4%BB%A3%E5%8F%B2/%E5%8D%B776'),  # 1: Jiu Wudaishi juan 76 (Jin Gaozu ji 2, Tianfu 2) (Wikisource)
    ('Monumenta Poloniae historica 3', 'https://commons.wikimedia.org/wiki/File:Monumenta_Poloniae_Historica_T3.djvu'),  # 1: MPH vol. 3 scan (Wikimedia Commons)
    ('Omuro Soshoki', 'https://ndlsearch.ndl.go.jp/books/R100000002-I000001062509'),  # 3: Ninnaji shiryo, Jishi-hen 1 (1964), NDL Search record
    ('Pietro di Mattiolo, Cronaca bolognese', 'https://archive.org/details/cronacabolognese00matt'),  # 1: Ricci ed. (1885) (archive.org)
    ('Richer, Historiae', 'https://www.dmgh.de/mgh_ss_38/index.htm'),  # 1: MGH SS 38 (Hoffmann 2000) (dMGH)
    ('Rolandinus Patavinus, Chronicon', 'https://www.dmgh.de/mgh_ss_19/index.htm'),  # 1: MGH SS 19 (dMGH)
    ('Thomas Agnellus, Sermo de morte et sepultura Henrici regis junioris', 'https://archive.org/details/ChroniconAnglicanum'),  # 1: In Stevenson ed., Ralph of Coggeshall, Chronicon Anglicanum, Rolls Series 66 (18
    ('Zokushi gusho', 'https://dl.ndl.go.jp/pid/991110'),  # 1: Kokushi taikei (1902) vol. 3, Zokushi gusho maki 55-81 (NDL Digital)
    ("Abu Shama, al-Dhayl 'ala al-Rawdatayn", 'https://archive.org/details/20251207_20251207_1900'),  # 1: Abu Shama, al-Dhayl 'ala al-Rawdatayn, Arabic printed ed. scan (archive.org)
    ('Abu al-Qasim Balkhi, Kitab al-tasyirat', 'https://doi.org/10.1111/j.1600-0498.1980.tb00373.x'),  # 2: Lost work, known via Junabadi; Kennedy 1980 (Centaurus) DOI
    ('Basurah 2010', 'https://doi.org/10.4197/Sci.22-2.15'),  # 2: Basurah 2010, Auroras in Arabian Peninsula, JKAU Sci. 22(2) 195
    ('De la Guerra y Peña 2002', 'https://doi.org/10.1007/s11207-010-9650-0'),  # 2: Memorias (Cabildo de Tenerife 2002) not online; Vázquez & Vaquero 2010 DOI
    ('Dhikr bilad al-Andalus \\(Molina 1983\\)', 'https://archive.org/details/BBib-Alex-04654'),  # 1: Molina ed. (CSIC 1983), vol. 1 Arabic text (archive.org)
    ('Eco del Comercio 1854', 'https://doi.org/10.1007/s11207-010-9650-0'),  # 2: Santa Cruz newspaper, no reachable scan (Jable blocks); Vázquez & Vaquero 2010 D
    ('El Atlante, 15 Nov 1837', 'https://doi.org/10.1007/s11207-010-9650-0'),  # 2: Santa Cruz newspaper, no reachable scan (Jable blocks); Vázquez & Vaquero 2010 D
    ('Gazeta de Madrid, 9 Feb 1779, p\\. 99', 'https://www.boe.es/datos/pdfs/BOE//1779/012/A00099-00100.pdf'),  # 1: Gazeta de Madrid no. 12 (9 Feb 1779) pp. 99-100, BOE historical archive PDF
    ('Ibn Kathir, al-Bidaya wa al-nihaya', 'https://shamela.ws/book/4445'),  # 1: al-Bidaya wa al-nihaya, ed. al-Turki, full text (al-Maktaba al-Shamila)
    ("Ibn al-'Ajami, Kunuz al-dhahab", 'https://shamela.ws/book/11786'),  # 1: Kunuz al-dhahab, ed. Sha'ath & al-Bakkur (Aleppo 1996), full text (Shamela)
    ('Praetorius 178[2356], Almanach de Lisboa', 'https://doi.org/10.1007/s11207-005-1583-7'),  # 2: Almanach de Lisboa not found online; Vaquero & Trigo 2005 DOI
    ('Salvá, Tablas meteorológicas \\(manuscript\\)', 'https://doi.org/10.1016/j.asr.2010.02.009'),  # 2: Manuscript; Vaquero et al. 2010 (ASR) DOI
    ('Sanches Dorta 1797', 'https://archive.org/details/memoriasdaacadem01lisb/page/n361'),  # 1: Memorias da Academia Real das Sciencias de Lisboa 1 (1797) p. 345 (archive.org)
    ('Sanches Dorta 1799a', 'https://archive.org/details/memoriasdaacadem02lisb/page/n368'),  # 1: Memorias ... Lisboa 2 (1799) p. 346 (archive.org)
    ('Sanches Dorta 1799b', 'https://archive.org/details/memoriasdaacadem02lisb/page/n393'),  # 1: Memorias ... Lisboa 2 (1799) p. 369 (archive.org)
    ('Sanches Dorta 1812a', 'https://archive.org/details/memoriasdaacadem03lisb/page/n76'),  # 1: Memorias ... Lisboa 3 (1812) p. 68 (archive.org)
    ('Sanches Dorta 1812a, p\\. 77', 'https://archive.org/details/memoriasdaacadem03lisb/page/n85'),  # 1: Memorias ... Lisboa 3 (1812) p. 77 (archive.org)
    ('Sanches Dorta 1812b', 'https://archive.org/details/memoriasdaacadem03lisb/page/n116'),  # 1: Memorias ... Lisboa 3 (1812) p. 108 (archive.org)
    ('Sanches Dorta 1812b, p\\. 116', 'https://archive.org/details/memoriasdaacadem03lisb/page/n124'),  # 1: Memorias ... Lisboa 3 (1812) p. 116 (archive.org)
    ('Sanches Dorta 1812c, p\\. 167', 'https://archive.org/details/memoriasdaacadem03lisb/page/n175'),  # 1: Memorias ... Lisboa 3 (1812) p. 167 (archive.org)
    ('Schulze 1790 \\(manuscript\\)', 'https://doi.org/10.1007/s11207-005-1583-7'),  # 2: Manuscript, Academia das Ciências de Lisboa; Vaquero & Trigo 2005 DOI
    ('Viera y Clavijo 1770', 'https://doi.org/10.1007/s11207-010-9650-0'),  # 2: Carta filosófica sobre la aurora boreal (1770), no scan found; Vázquez & Vaquero
    ("al-'Azimi, Tarikh Halab \\(ed\\. Za'rur 1984\\), p\\. 258", 'https://archive.org/details/p.d.f4454/page/n257'),  # 1: Za'rur ed. (Damascus 1984) p. 258 (archive.org)
    ("al-'Azimi, Tarikh Halab \\(ed\\. Za'rur 1984\\), p\\. 363", 'https://archive.org/details/p.d.f4454/page/n362'),  # 1: Za'rur ed. (Damascus 1984) p. 363 (archive.org)
    ("al-'Azimi, Tarikh Halab \\(ed\\. Za'rur 1984\\), p\\. 383", 'https://archive.org/details/p.d.f4454/page/n382'),  # 1: Za'rur ed. (Damascus 1984) p. 383 (archive.org)
    ('al-Diyarbakri, Tarikh al-khamis', 'https://archive.org/details/in.ernet.dli.2015.361110'),  # 1: Tarikh al-khamis vol. 2 (Cairo 1302/1884) (archive.org, DLI)
    ('al-Nasiri, Kitab al-Istiqsa(, vol\\. 3, p\\. 360)?', 'https://shamela.ws/book/6627'),  # 1: al-Istiqsa, printed-ed. pagination, full text (Shamela)
    ("as-Salati, Ma'alim al-istibsar \\(MSS Algiers BNA 2694, 2678\\)", 'https://doi.org/10.1007/s11207-019-1567-7'),  # 2: Manuscripts, Algiers BNA; Bekli & Chadou 2020 DOI
    ('Álvarez Rixo, Anales del Puerto de la Cruz', 'https://doi.org/10.1007/s11207-010-9650-0'),  # 2: Anales (Cabildo de Tenerife 1994) not online; Vázquez & Vaquero 2010 DOI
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
    "Dizuo": (258.7, 14.4, 4), "Scorpius": (250.0, -30.0, 10), "Hegu": (297.7, 8.9, 4), "Heshu": (112.0, 17.0, 7),
    "Wangliang": (2.3, 59.1, 5), "Gedao": (25.0, 65.0, 5), "Juanshe": (58.0, 40.0, 4),
    "Tianchuan": (51.0, 49.9, 5), "Santai": (145.0, 45.0, 10), "Tianyuan": (62.0, -18.0, 8),
    "Langhu": (105.0, -22.0, 8), "Hu": (111.0, -27.0, 6), "Yulin": (340.0, -15.0, 8),
    "Zuozhifa": (184.9, -0.7, 3), "Nanmen": (211.0, -55.0, 5),
    "Wuche": (80.0, 38.0, 10), "Beihe": (113.0, 30.0, 4), "Kulou": (210.0, -45.0, 8),
    "Tianbang": (265.0, 53.0, 7), "Tianjiang": (258.0, -24.0, 4),
}
# Every perihelion of comet 1P/Halley on the time axis, joined by arcs: (year, date, culture
# whose icon the arc joins, or None for the record's first culture). A return is recorded when
# a row titled with "Halley" falls within a year of it. From 240 BCE the dates are Yeomans &
# Kiang's (1981), as tabulated by Yau (1988, Table 3.2), in the Julian calendar to 1531 and the
# Gregorian after. Before that no observation fixes the orbit: the dates are their Table 4, integrated
# back from the observed returns, the push of the comet's jets included. They put the error at no
# more than about a month as far as 1404 BCE, and stop there because the comet then passed 0.04 AU from
# the Earth (JPL Horizons' own backward run drifts from theirs by up to five months by 616 BCE).
HALLEY = [(-1404, "15 Oct", None), (-1334, "25 Aug", None), (-1266, "5 Sep", None), (-1198, "11 May", None),
          (-1129, "3 Apr", None), (-1059, "3 Dec", None), (-986, "2 Dec", None), (-911, "20 May", None),
          (-836, "9 May", None), (-763, "5 Aug", None), (-690, "22 Jan", None), (-616, "28 Jul", None),
          (-540, "10 May", None), (-466, "18 Jul", None), (-391, "14 Sep", None), (-315, "8 Sep", None),
          (-240, "25 May", "China"),
          (-164, "12 Nov", "Babylonia"), (-87, "6 Aug", "China"), (-12, "10 Oct", "China"),
          (66, "26 Jan", "China"), (141, "22 Mar", "China"), (218, "17 May", None), (295, "20 Apr", None),
          (374, "16 Feb", None), (451, "28 Jun", None), (530, "27 Sep", None), (607, "15 Mar", None),
          (684, "2 Oct", None), (760, "20 May", None), (837, "28 Feb", None), (912, "18 Jul", None),
          (989, "5 Sep", None), (1066, "20 Mar", None), (1145, "18 Apr", None), (1222, "28 Sep", None),
          (1301, "25 Oct", None), (1378, "10 Nov", None), (1456, "9 Jun", None), (1531, "26 Aug", None),
          (1607, "27 Oct", None), (1682, "15 Sep", None), (1759, "13 Mar", None), (1835, "16 Nov", None)]
# When each unrecorded return could be seen by eye from latitude 34 N, by our calculation
# (research/halley_visibility.py) from the same orbits.
HALLEY_SEEN = {
    -1404: "from late August to mid-November; it passed 0.04 AU from the Earth on 7 Sep, almost as close as in 837",
    -1334: "from mid-July to mid-September", -1266: "from late July to late September", -1198: "from mid-April to late June",
    -1129: "from late March to late May",
    -1059: "from late September to late January 1058, though it stayed far from the Earth and faint, near magnitude 2.6 at best",
    -986: "from late September 986 to late January 985, though never brighter than magnitude 2.6", -911: "from late April to late June", -836: "from mid-April to mid-June",
    -763: "in July and August", -690: "from late December 691 to early April 690", -616: "from late June to late August",
    -540: "from late April to late June", -466: "from mid-June to mid-August", -391: "from early August to late September",
    -315: "from late July to late September"}
HORIZONS = "https://ssd.jpl.nasa.gov/horizons/app.html#/"


# Other periodic comets, projected the same way: (year, date, epoch of the JPL orbit used, title of
# the record of that return or None). Dates come from JPL Horizons' orbit for the nearest observed
# return, integrated to the date; they grow less certain with distance from that return. JPL has
# no orbit for Tempel-Tuttle much before its return of 1366,
# so we start them there; Swift-Tuttle's orbit rests on the Chinese records of 69 BCE and 188.
# Its dates before 577 BCE are our own integration of the same JPL orbit (the code of
# research/previous_visits.py), which gives JPL's date for 577 BCE within 5 days.
SWIFT_TUTTLE = [(-1497, "19 Nov", -68, None), (-1365, "10 Jun", -68, None), (-1229, "12 Feb", -68, None),
                (-1095, "10 Jul", -68, None), (-963, "17 Feb", -68, None), (-833, "17 Dec", -68, None),
                (-703, "10 Mar", -68, None), (-577, "1 Jul", -68, None), (-452, "19 Oct", -68, None), (-322, "23 Jan", -68, None),
                (-195, "11 Dec", -68, None), (-69, "27 Aug", -68, "Guest stars at Jiao and Guansuo"),
                (59, "15 Aug", -68, None), (188, "10 Jul", 188, "Guest star at Guansuo"), (316, "20 Dec", 188, None),
                (442, "23 Mar", 188, None), (569, "21 Apr", 188, None), (699, "5 Jun", 188, None),
                (829, "9 Apr", 188, None), (956, "28 Dec", 188, None), (1081, "21 Dec", 188, None),
                (1210, "8 Jan", 188, None), (1340, "19 Jul", 188, None), (1474, "22 Dec", 188, None),
                (1610, "28 Jan", 1737, None), (1737, "15 Jun", 1737, "Comet 1737 II"),
                (1862, "23 Aug", 1862, "Comet Swift-Tuttle")]
TEMPEL_TUTTLE = [(y, d, 1366 if y < 1600 else 1699 if y < 1780 else 1865, t) for y, d, t in [
    (868, "9 Feb", None), (901, "30 Sep", None), (935, "26 Jan", None), (968, "16 Mar", None),
    (1001, "8 Jun", None), (1035, "4 Jan", None), (1069, "27 Feb", None), (1102, "19 Jun", None),
    (1135, "26 Feb", None), (1167, "27 Nov", None), (1201, "14 Jan", None), (1234, "31 Oct", None),
    (1268, "8 Jan", None), (1300, "18 Nov", None), (1333, "13 Sep", None), (1366, "18 Oct", "Comet Tempel-Tuttle"),
    (1400, "18 May", None), (1433, "27 Jul", None), (1466, "26 Jul", None), (1499, "30 Aug", None),
    (1533, "17 Feb", None), (1567, "4 Mar", None), (1600, "4 Aug", None), (1633, "26 Jun", None),
    (1666, "8 Jun", None), (1699, "10 Oct", "Comet Tempel-Tuttle"), (1733, "28 Sep", None),
    (1767, "14 Feb", None), (1800, "22 Feb", None), (1832, "29 Dec", None), (1866, "11 Jan", "Comet Tempel-Tuttle"),
    (1899, "6 Jul", None)]]
# Meyer et al. 2020, Table 2: one orbit fitted to positions from 1385 to 2020. The third entry is the title
# of the record; the fourth, for a return with none, is what they say of the records near it.
PONS_BROOKS = [
    (33, "24 Mar", None, None), (105, "27 Aug", None, None), (176, "17 May", None, None),
    (245, "15 Sep", "White broom star at Xing", None), (315, "12 Mar", None, None),
    (386, "8 Sep", None, "The guest star seen in Sagittarius from spring to summer that year was elsewhere in the sky."),
    (459, "16 Jul", None, None), (532, "28 Jun", None, None), (603, "3 Jul", None, None),
    (673, "8 Jan", None, "It should have reached about second magnitude at the end of 672, well placed. The Korean annals' broom star "
     "seen seven times in the north in the autumn of 672 could be it only if it had flared up."),
    (742, "28 Oct", None, "It should have reached about magnitude 1.5 in October, well placed, yet no record can be tied to it."),
    (813, "6 Aug", None, "The sign that Theophanes reports on 4 August 813 reads more like a fireball."),
    (886, "2 Apr", None, "The bushy star of June 886 was in another part of the sky."),
    (959, "24 Jan", None, "The Byzantine comet of 959 came in the autumn, too late for it."), (1030, "12 Jul", None, None),
    (1100, "12 Jun", None, None), (1170, "27 Feb", None, None),
    (1241, "11 Apr", None, "The broom star that Japan saw on 17 February 1241 could be it only if it had flared up."),
    (1313, "1 May", None, "The comet of April 1313 was in Gemini, while this one was in Aries, close to the Sun."),
    (1385, "6 Nov", "Star in Taiwei", None), (1457, "30 Jan", "Broom star at Bi", None), (1527, "12 Mar", None, None),
    (1597, "3 Jul", None, None), (1668, "17 Apr", None, "The great comet of March 1668 followed another orbit."),
    (1740, "14 Jul", None, None), (1812, "15 Sep", "Comet Pons-Brooks", None), (1884, "26 Jan", "Comet Pons-Brooks", None)]
# Hasegawa & Nakano 2003, Table 1, and Meyer & Kronk 2025, Table 4: comets of longer period, whose visits
# are linked through the records themselves.
IKEYA_ZHANG = [
    (77, "31 Dec", None, "It is not known whether the comets of January 78 in China or of 79 in Korea and Rome were this one."),
    (459, "18 Apr", None, "None of the three Chinese comets between 455 and 466 fits it."),
    (877, "14 Feb", "Guest star in Dongbi, seen in the west", None), (1273, "5 Feb", "Broom star of February 1273", None),
    (1661, "29 Jan", "Comet of February 1661", None)]
CHESEAUX = [(336, "25 Feb", "Broom star within Kui at dusk", None), (676, "4 Nov", "Broom star at Dongjing for 58 days", None),
            (1032, "31 Jul", "Guest star with rays in the northeast", None), (1402, "25 Mar", "Broom star east of Kui", None),
            (1744, "1 Mar", "De Chéseaux's comet of 1744", None)]
RECORDS = {"109P": {-68: 90000981, 188: 90000982, 1737: 90000983, 1862: 90000984},
           "55P": {1366: 90000622, 1699: 90000623, 1865: 90000624}}
# The recurrent nova T Coronae Borealis, projected back from its eruptions like the comets. Of the
# ten known recurrent novae in the Galaxy only T CrB reaches the naked eye at its best (V 2-2.5);
# RS Oph peaks near 4.8 and the rest at 6.4 (T Pyx) to 9.5, and RS Oph, T Pyx and U Sco recur at
# intervals that vary by 24-40% (Schaefer 2010), which no projection survives. T CrB's eruptions:
# (fractional year, date, year and title of the record, or None for 1946, after this timeline).
# 1217 and 1787 rest on Schaefer's (2023) readings of Burchard of Ursperg and of Wollaston's
# catalog. The intervals are 7 x 81.4 (1217-1787), 78.5 and 79.7 years, and the next is over
# 80.9, since T CrB had not erupted again by late 2026. Their scatter about the mean is near
# 2 years a cycle, and we take the cycles to vary independently: between 1217 and 1787 the
# six eruptions fall at even spacing, uncertain by 2 to 2.6 years (one standard deviation); before
# 1217 the mean of the nine cycles to 1946 (80.9 years, itself uncertain by 2/3 of a year) is
# projected back, and the uncertainty grows from 2 years to 33 at the start of the timeline. The
# projection would end at the first range wider than a cycle, which it does not reach. Every step
# rests on 1217 being T CrB. We tie records to an eruption only while its uncertainty is small.
TCRB = [(1217.8, "autumn 1217", (1217, "Comet in the southwest reported in Europe")),
        (1787.9, "Dec 1787", (1787, "Star at the place of T Coronae Borealis in Wollaston's catalog")),
        (1866.4, "12 May 1866", (1866, "T Coronae Borealis, the Blaze Star")), (1946.1, "9 Feb 1946", None)]
TCRB_SIGMA, TCRB_START, TCRB_TIES = 2.0, -2500, 5.0  # years per cycle; where the timeline starts; largest uncertainty with ties to records
TCRB_SKY = {"name": "T CrB", "ra": 239.876, "dec": 25.920, "r": 2}
CITATIONS[:0] = [  # variable stars, 2026-12-28
    (r"Hamacher 2018", "https://arxiv.org/abs/1709.04634"),
    (r"Leaman & Hamacher 2014", "https://arxiv.org/abs/1403.7849"),
    (r"Meyer 1846", "https://archive.org/details/nativetribessou00benngoog/page/n279"),
    (r"Schaefer 2018", "https://arxiv.org/abs/1808.01862"),
    (r"Taplin 1879, p\. 57", "https://archive.org/details/nativetribessou00benngoog/page/n119"),
    (r"Argelander 1847, col\. 369", "https://articles.adsabs.harvard.edu/pdf/1848AN.....26..369A"),
    (r"Argelander 1847, col\. 370", "https://articles.adsabs.harvard.edu/pdf/1848AN.....26..369A"),
    (r"Argelander 1856a, col\. 332", "https://archive.org/details/bub_gb_RWQ_AAAAcAAJ/page/n183"),
    (r"Argelander 1856b, cols\. 203-204", "https://articles.adsabs.harvard.edu/pdf/1856AN.....44..203A"),
    (r"Argelander 1858, cols\. 377-378", "https://articles.adsabs.harvard.edu/pdf/1858AN.....48..377A"),
    (r"Argelander 1861, col\. 242", "https://articles.adsabs.harvard.edu/pdf/1861AN.....54..241A"),
    (r"Argelander 1869", "https://archive.org/details/astronomischebe01bonngoog/page/n331"),
    (r"Argelander in Humboldt 1851, p\. 232", "https://archive.org/details/cosmosasketchap06ottgoog/page/n237"),
    (r"Baxendell 1856, p\. 201", "https://archive.org/details/monthlynoticesr45socigoog/page/n449"),
    (r"Baxendell 1857, pp\. 266-267", "https://archive.org/details/monthly-notices-of-the-royal-astronomical-society_1857-07-10_17_9/page/n12"),
    (r"Birmingham 1871", "https://www.digitale-sammlungen.de/en/view/bsb11030606?page=162"),
    (r"Boulliau, in Phil\. Trans\. 1667", "https://archive.org/details/philosophicaltra1166roya/page/n405"),
    (r"Cannon 1907", "https://articles.adsabs.harvard.edu/pdf/1907AnHar..55....1C"),
    (r"Ceraski 1879", "https://articles.adsabs.harvard.edu/pdf/1879AN.....94..175C"),
    (r"Chandler 1896", "https://articles.adsabs.harvard.edu/pdf/1896AJ.....16..145C"),
    (r"Copeland & Becker 1885", "https://www.digitale-sammlungen.de/en/view/bsb11471755?page=90"),
    (r"Copeland 1886", "https://archive.org/details/paper-doi-10_1093_mnras_46_3_108/page/n1"),
    (r"Dunér 1886", "https://articles.adsabs.harvard.edu/pdf/1886AN....115..311D"),
    (r"Espin 1886", "https://articles.adsabs.harvard.edu/pdf/1886AN....115..159E"),
    (r"Espin 1887", "https://articles.adsabs.harvard.edu/pdf/1887AN....116...63E"),
    (r"Espin, Wolsingham Observatory Circular 27", "https://articles.adsabs.harvard.edu/pdf/1890AN....126...79E"),
    (r"Fleming, Astronomische Nachrichten 125, col\. 155", "https://articles.adsabs.harvard.edu/pdf/1890AN....125..155P"),
    (r"Fleming, Astronomische Nachrichten 125, col\. 365", "https://articles.adsabs.harvard.edu/pdf/1890AN....125..365B"),
    (r"Fleming, Astronomische Nachrichten 126, col\. 117", "https://articles.adsabs.harvard.edu/pdf/1890AN....126..117P"),
    (r"Fleming, Astronomische Nachrichten 128, col\. 11", "https://articles.adsabs.harvard.edu/pdf/1891AN....128...11P"),
    (r"Fleming, Astronomische Nachrichten 130, col\. 125", "https://articles.adsabs.harvard.edu/pdf/1892AN....130..125P"),
    (r"Fritsch 1821, p\. 252", "https://archive.org/details/bub_gb_OPQNAAAAQAAJ/page/n261"),
    (r"Goodricke 1783", "https://archive.org/details/jstor-106502/page/n2"),
    (r"Goodricke 1784", "https://archive.org/details/jstor-106591/page/n2"),
    (r"Goodricke 1785", "https://archive.org/details/jstor-106752/page/n1"),
    (r"Goodricke 1786", "https://archive.org/details/jstor-106614/page/n2"),
    (r"Gore 1886a", "https://archive.org/details/paper-doi-10_1093_mnras_46_3_108/page/n0"),
    (r"Gore 1886b", "https://archive.org/details/paper-doi-10_1093_mnras_46_7_392/page/n0"),
    (r"Gore 1890", "https://archive.org/details/paper-doi-10_1093_mnras_50_8_518/page/n0"),
    (r"Gould 1879, p\. 253", "https://www.digitale-sammlungen.de/en/view/bsb11382241?page=273"),
    (r"Gould 1879, pp\. 251-252", "https://www.digitale-sammlungen.de/en/view/bsb11382241?page=271"),
    (r"Gould 1879, pp\. 261-262", "https://www.digitale-sammlungen.de/en/view/bsb11382241?page=281"),
    (r"Gould 1879, pp\. 268-269", "https://www.digitale-sammlungen.de/en/view/bsb11382241?page=288"),
    (r"Gould 1879, pp\. 278-279", "https://www.digitale-sammlungen.de/en/view/bsb11382241?page=298"),
    (r"Harding 1816, pp\. 450-451", "https://archive.org/details/bub_gb_dnUwAAAAYAAJ/page/n453"),
    (r"Hencke 1861, cols\. 131-132", "https://articles.adsabs.harvard.edu/pdf/1861AN.....54..131H"),
    (r"Herschel 1780", "https://archive.org/details/per_abstracts-of-the-papers-printed-in-the-philoso_1780_70_0/page/n45"),
    (r"Herschel 1783, p\. 257", "https://archive.org/details/bim_eighteenth-century_philosophical-transactio_royal-society-great-bri_1783_73/page/n303"),
    (r"Herschel 1796", "https://archive.org/details/jstor-107014/page/n1"),
    (r"Herschel, On the Variability of Alpha Orionis, 1840", "https://articles.adsabs.harvard.edu/pdf/1840MmRAS..11..269H"),
    (r"Hevelius, Mercurius in Sole visus 1662", "https://archive.org/details/jbc.bj.uj.edu.pl.NDIGSTDR044351/page/n170"),
    (r"Hind 1850, col\. 276", "https://articles.adsabs.harvard.edu/pdf/1850AN.....30..275H"),
    (r"Hind 1852, col\. 268", "https://articles.adsabs.harvard.edu/pdf/1852AN.....35..267H"),
    (r"Hoffleit 1997, p\. 126", "https://ui.adsabs.harvard.edu/abs/1997JAVSO..25..115H/abstract"),
    (r"Kirch 1710", "https://digilib.bbaw.de/digitallibrary/digilib.html?fn=/silo10/Bibliothek.tiff/01-misc/1/tif/&pn=233"),
    (r"Kloppenborg et al\. 2010", "https://arxiv.org/abs/1004.2464"),
    (r"Knott 1871", "https://www.digitale-sammlungen.de/en/view/bsb11030607?page=120"),
    (r"Koch 1790, p\. 191", "https://archive.org/details/berlinerastrono02insgoog/page/n199"),
    (r"Ludendorff 1904", "https://articles.adsabs.harvard.edu/pdf/1904AN....164...81L"),
    (r"Ludendorff 1904, cols\. 81-82", "https://articles.adsabs.harvard.edu/pdf/1904AN....164...81L"),
    (r"Maraldi 1706", "https://archive.org/details/histoiredelacad06laca/page/n294"),
    (r"Maraldi 1709", "https://archive.org/details/histoiredelacad09laca/page/n177"),
    (r"Monck 1887", "https://articles.adsabs.harvard.edu/pdf/1887Obs....10...69M"),
    (r"Montanari 1671, pp\. 374-375", "https://archive.org/details/prosedesignoriac00zani/page/n400"),
    (r"Pickering, Astronomische Nachrichten 124, col\. 271", "https://articles.adsabs.harvard.edu/pdf/1890AN....124..271P"),
    (r"Pickering, Astronomische Nachrichten 135, col\. 161", "https://articles.adsabs.harvard.edu/pdf/1894AN....135..161P"),
    (r"Pickering, Harvard College Observatory Circular 6", "https://articles.adsabs.harvard.edu/pdf/1896HarCi...6....1P"),
    (r"Pigott 1785", "https://archive.org/details/jstor-106750/page/n1"),
    (r"Pigott 1786, p\. 194", "https://archive.org/details/jstor-106621/page/n6"),
    (r"Pigott 1797", "https://archive.org/details/jstor-106921/page/n5"),
    (r"Pingré 1901", "https://archive.org/details/annalescelestedu00ping/page/n103"),
    (r"Pogson 1856, p\. 187", "https://archive.org/details/monthlynoticesr45socigoog/page/n435"),
    (r"Pogson 1908, p\. 131", "https://articles.adsabs.harvard.edu/pdf/1908MmRAS..58....1P"),
    (r"Schickard, in Historia coelestis 1666", "https://archive.org/details/den-kbd-pil-220022001400-001/page/n1113"),
    (r"Schmidt 1843, col\. 108", "https://articles.adsabs.harvard.edu/pdf/1843AN.....21..107S"),
    (r"Schmidt 1854, cols\. 83-92", "https://articles.adsabs.harvard.edu/pdf/1854AN.....39...81."),
    (r"Schmidt 1855, cols\. 111-112", "https://archive.org/details/bub_gb_MGQ_AAAAcAAJ/page/n61"),
    (r"Schmidt 1876, col\. 150", "https://articles.adsabs.harvard.edu/pdf/1876AN.....87..145S"),
    (r"Schmidt 1876, cols\. 150-151", "https://articles.adsabs.harvard.edu/pdf/1876AN.....87..145S"),
    (r"Schönfeld 1875, p\. 116", "https://archive.org/details/jahresberichtdes3940mann/page/n119"),
    (r"Schönfeld 1875, p\. 98", "https://archive.org/details/jahresberichtdes3940mann/page/n101"),
    (r"Schönfeld 1883", "https://articles.adsabs.harvard.edu/pdf/1884AN....107..269S"),
    (r"Thome, Cordoba Durchmusterung, vol\. 16", "https://articles.adsabs.harvard.edu/pdf/1892RNAO...16....1T"),
    (r"Zijlstra et al\. 2002", "https://arxiv.org/abs/astro-ph/0203328"),
]
CITATIONS[:0] = [  # novae and supernovae of 1600-1900, 2026-12-23
    (r"Hsi 1957.*", "https://ui.adsabs.harvard.edu/abs/1957SvA.....1..161T/abstract"),
    (r"Lundmark 1921", "https://doi.org/10.1086/123101"),
    (r"Chambers 1867", "https://doi.org/10.1093/mnras/27.6.243"),
    (r"Lynn 1883", "https://ui.adsabs.harvard.edu/abs/1883Obs.....6..126L/abstract"),
    (r"Zsoldos & Lévai 1999", "https://doi.org/10.1177/002182869903000303"),
    (r"Seraphimoff 1898", "https://doi.org/10.1002/asna.18981471907"),
    (r"Pickering 1898", "https://ui.adsabs.harvard.edu/abs/1898BHarO..23....1P/abstract"),
    (r"Barnard 1898", "https://doi.org/10.1086/140523"),
    (r"Downes & Szkody 1989", "https://doi.org/10.1086/115113"),
    (r"Shara et al\. 1990", "https://doi.org/10.1086/115535"),
    (r"Soria et al\. 2013", "https://arxiv.org/abs/1301.1855"),
    (r"Schaefer 2026", "https://ui.adsabs.harvard.edu/abs/2026AAS...24713804S/abstract"),
    (r"Ashworth 1981", "https://ui.adsabs.harvard.edu/abs/1981QJRAS..22...22A"),
    (r"Ashworth 1980", "https://doi.org/10.1177/002182868001100102"),
    (r"Broughton 1979", "https://ui.adsabs.harvard.edu/abs/1979JRASC..73..381B"),
    (r"Ringwald & Naylor 1997", "https://arxiv.org/abs/astro-ph/9706273"),
    (r"our calculation \(vanished_stars\.py\)", "https://github.com/guillochon/guest-stars/blob/main/research/vanished_stars.py"),
    (r"Baxendell 1861", "https://doi.org/10.1093/mnras/21.2.68"),
    (r"Schwab 1901", "https://doi.org/10.1002/asna.19011562205"),
    (r"McLaughlin 1946", "https://doi.org/10.1086/125817"),
    (r"Shafter & Abbott 1989", "https://doi.org/10.1086/185423"),
    (r"Schaefer 2022", "https://arxiv.org/abs/2210.03181"),
    (r"Schaefer et al\. 2010", "https://arxiv.org/abs/0906.0933"),
    (r"MNRAS 55, 249 \(1895\)", "https://doi.org/10.1093/mnras/55.4.249"),
    (r"CBAT supernova list", "http://www.cbat.eps.harvard.edu/lists/Supernovae.html"),
    (r"Pickering & Fleming 1895", "https://doi.org/10.1086/140151"),
    (r"Pickering & Fleming 1896", "https://doi.org/10.1086/140191"),
    (r"Pickering & Fleming 1900", "https://doi.org/10.1086/140728"),
    (r"Bianchini et al\. 2001", "https://doi.org/10.1046/j.1365-8711.2001.04043.x"),
    (r"Schaefer 1995", "https://doi.org/10.1086/309549"),
    (r"Cendes et al\. 2020", "https://arxiv.org/abs/2001.03558"),
    (r"Schaefer 2024", "https://doi.org/10.3847/2515-5172/ad38ad"),
    (r"Schaefer 2025", "https://ui.adsabs.harvard.edu/abs/2025AAS...24522503S/abstract"),
    (r"Shafter 2026b", "https://arxiv.org/abs/2607.23849"),
    (r"Shafter 2026", "https://arxiv.org/abs/2611.11664"),
    (r"Pickering 1899", "https://ui.adsabs.harvard.edu/abs/1899HarCi..42....1P/abstract"),
    (r"Cannon 1911", "https://articles.adsabs.harvard.edu/pdf/1911HarCi.163....1C"),
    (r"Pritchard 1892", "https://articles.adsabs.harvard.edu/pdf/1892MNRAS..52..367K"),
    (r"Tebbutt 1878", "https://articles.adsabs.harvard.edu/pdf/1878MNRAS..38..330T"),
    (r"Cannon & Pickering 1905", "https://ui.adsabs.harvard.edu/abs/1905HarCi..99....1C"),
    (r"Tappert et al\. 2016", "https://arxiv.org/abs/1608.00527"),
    (r"Pagnotta et al\. 2009", "https://arxiv.org/abs/0908.2143"),
]
CITATIONS[:0] = [  # the pass before 687 BCE and the works read with it, 2026-12-21
    (r"Zhushu jinian, current text \(with sources\), vol\. 1", "https://zh.wikisource.org/wiki/%E4%BB%8A%E6%9C%AC%E7%AB%B9%E6%9B%B8%E7%B4%80%E5%B9%B4%E7%96%8F%E8%AD%89/%E5%8D%B7%E4%B8%8A"),
    (r"Zhushu jinian, current text \(with sources\), vol\. 2", "https://zh.wikisource.org/wiki/%E4%BB%8A%E6%9C%AC%E7%AB%B9%E6%9B%B8%E7%B4%80%E5%B9%B4%E7%96%8F%E8%AD%89/%E5%8D%B7%E4%B8%8B"),
    (r"Huainanzi 15", "https://zh.wikisource.org/wiki/%E6%B7%AE%E5%8D%97%E5%AD%90/%E5%85%B5%E7%95%A5%E8%A8%93"),
    (r"Yuejue shu 6", "https://zh.wikisource.org/wiki/%E8%B6%8A%E7%B5%95%E6%9B%B8/%E5%8D%B7%E5%85%AD"),
    (r"Wu 2022", "https://ui.adsabs.harvard.edu/abs/2022AcASn..63...63W"),
    (r"Mereghetti et al\. 1996", "https://doi.org/10.1086/177370"),
    (r"Pankenier 1992", "https://www.lehigh.edu/~dwp0/Assets/images/bambooannals2.pdf"),
    (r"Hughes 1979", "https://doi.org/10.1038/281428a0"),
    (r"Heji (?:11503|17282)", "https://www.thepaper.cn/newsDetail_forward_33681666"),
    (r"Xia 2026", "https://www.thepaper.cn/newsDetail_forward_33681666"),
    (r"Liu et al\. 2021", "https://doi.org/10.1017/RDC.2020.90"),
    (r"Stephenson & Green 2005", "https://ui.adsabs.harvard.edu/abs/2005JHA....36..217S"),
    (r"Wang 1987", "https://doi.org/10.1126/science.235.4795.1485"),
    (r"van der Sluijs & Hayakawa 2023", "https://doi.org/10.1016/j.asr.2022.01.010"),
    (r"Bjorkman 1973", "https://adsabs.harvard.edu/pdf/1973Metic...8...91B"),
    (r"Lynn 1903", "https://adsabs.harvard.edu/pdf/1903Obs....26..422L"),
    (r"SAA 8 158 \(Oracc\)", "https://oracc.museum.upenn.edu/saao/saa08/P336503"),
    (r"Gebel Barkal stela, lines 33-36", "https://mjn.host.cs.st-andrews.ac.uk/egyptian/texts/corpus/pdf/GebelBarkalTuthmosisIII.pdf"),
    (r"Winkler 2013", "https://doi.org/10.2143/RE.64.0.3011336"),
    (r"Annals of Mursili II, AhT 1A-1B", "https://www.sbl-site.org/wp-content/uploads/2024/11/Beckman_Ahhiyawa.pdf"),
    (r"Cooper 2012", "https://www.talanta.nl/wp-content/uploads/2017/08/Cooper.pdf"),
    (r"Religious Chronicle \(ABC 17\) ii 14", "https://www.livius.org/sources/content/mesopotamian-chronicles-content/abc-17-religious-chronicle/?level=2"),
    (r"Glassner 2004", "https://www.sbl-site.org/wp-content/uploads/2024/11/Glassner.pdf"),
    (r"van Gent, Babylonian chronology", "https://webspace.science.uu.nl/~gent0113/babylon/babybibl_chronology.htm"),
    (r"Plutarch, Numa 13", "https://en.wikisource.org/wiki/Lives_(Dryden_translation)/Numa_Pompilius"),
    (r"Gheorghe & McBeath 2006", "https://adsabs.harvard.edu/pdf/2006JIMO...34...94G"),
    (r"Ezekiel 1:1-4", "https://en.wikisource.org/wiki/Bible_(King_James)/Ezekiel"),
    (r"Siscoe, Silverman & Siebert 2002", "https://doi.org/10.1029/2002EO000113"),
    (r"Silverman 2006", "https://doi.org/10.1016/j.asr.2005.03.158"),
    (r"Sekanina 2025 \(arXiv:(?P<x>[\d.]+)\)", "https://arxiv.org/abs/{x}"),
    (r"Sekanina 2022", "https://arxiv.org/abs/2202.01164"),
    (r"Sekanina & Królikowska 2026", "https://arxiv.org/abs/2607.25939"),
    (r"Shara et al\. 2026", "https://arxiv.org/abs/2608.26555"),
    (r"Shara et al\. 2024", "https://arxiv.org/abs/2310.00123"),
    (r"Neuhäuser 2026", "https://ui.adsabs.harvard.edu/abs/2026AAS...24841308N"),
    (r"Annals of Dunstable 1217", "https://figshare.com/articles/journal_contribution/29377373"),
    (r"Kapoor 2019a", "https://ui.adsabs.harvard.edu/abs/2019JAHH...22..137K"),
    (r"Kapoor 2019b", "https://ui.adsabs.harvard.edu/abs/2019JAHH...22..147K"),
    (r"Kapoor 2021a", "https://ui.adsabs.harvard.edu/abs/2021JAHH...24..665K"),
    (r"Kapoor 2021b", "https://ui.adsabs.harvard.edu/abs/2021JAHH...24..703K"),
    (r"Kapoor 2022, pp?\. [\d-]+", "https://ui.adsabs.harvard.edu/abs/2022JAHH...25..518K"),
    (r"(?:Ahom|Tungkhungia) Buranji \(.*", "https://ui.adsabs.harvard.edu/abs/2021JAHH...24..665K"),
    (r"Gurzadyan 2012", "https://arxiv.org/abs/1207.3865"),
    (r"Stone 2022, pp\. [\d-]+", "https://glorisunglobalnetwork.org/wp-content/uploads/2023/06/hualin5.1_stone.pdf"),
    (r"Wade 2019", "https://repository.up.ac.za/handle/2263/76028"),
    (r"World Tribune 2024", "https://www.worldtribune.org/2024/the-dawn-of-tatsunokuchi-part-1/"),
]
CITATIONS += [
    (r"Marsden 1997", "https://doi.org/10.1023/A:1006268813208"),
    # the comets of the 4th to 9th centuries, from the group at Sormano and Valencia
    (r"Kinsman & Asher 2017", "https://arxiv.org/abs/1707.08246"),
    (r"Kinsman & Asher 2020", "https://arxiv.org/abs/2002.00106"),
    (r"Lodders 2024", "https://www.hou.usra.edu/meetings/metsoc2024/pdf/6466.pdf"),
    (r"Papyrus Hermitage 1115", "https://en.wikipedia.org/wiki/Tale_of_the_Shipwrecked_Sailor"),
    (r"Jastrow & Clay 1920", "https://www.gutenberg.org/ebooks/11000"),
    (r"Shanhaijing, Guo Pu commentary", "https://zh.wikisource.org/wiki/%E5%B1%B1%E6%B5%B7%E7%B6%93"),
    (r"Pizzone 2020", "https://arxiv.org/abs/2005.07411"),
    (r"Vogt & Crocco 2024", "https://doi.org/10.1002/asna.20240042"),
    (r"Hasegawa 1999", "https://ui.adsabs.harvard.edu/abs/1999md98.conf..177H/abstract"),
    (r"Chapman et al. 2015", "https://arxiv.org/abs/1508.06627"),
    (r"Tamazawa et al. 2017", "https://arxiv.org/abs/1612.03283"),
    (r"Stephenson et al. 2019", "https://arxiv.org/abs/1903.06806"),
    (r"Cosmas of Prague.*", "https://www.dmgh.de/mgh_ss_rer_germ_n_s_2/index.htm"),
    (r"Shiji 6", "https://zh.wikisource.org/wiki/%E5%8F%B2%E8%A8%98/%E5%8D%B7006"),
    (r"Shiji 40", "https://zh.wikisource.org/wiki/%E5%8F%B2%E8%A8%98/%E5%8D%B7040"),
    (r"Shiji 44", "https://zh.wikisource.org/wiki/%E5%8F%B2%E8%A8%98/%E5%8D%B7044"),
    (r"McConnell et al\. 2020", "https://doi.org/10.1073/pnas.2002722117"),
    (r"Sigl et al\. 2022", "https://doi.org/10.5194/essd-14-3167-2022"),
    (r"Patterson et al\. 2013", "https://arxiv.org/abs/1212.5836"),
    (r"Kimeswenger et al\. 2021", "https://arxiv.org/abs/2110.03935"),
    (r"Castro Segura et al\. 2021", "https://arxiv.org/abs/2008.07462"),
    (r"Yau & Stephenson 1988.*", "https://articles.adsabs.harvard.edu/pdf/1988QJRAS..29..175Y"),
    (r"Simpson 2020", "https://articles.adsabs.harvard.edu/pdf/2020JBAA..130...15S"),
    (r"Hayakawa et al\. 2019 \(Venus transit\)", "https://arxiv.org/abs/1908.02452"),
    (r"Wang & Li 2022", "https://doi.org/10.1007/s11207-022-02046-w"),
    (r"Carrasco et al\. 2020", "https://arxiv.org/abs/2011.00340"),
    (r"Neuhäuser et al\. 2020", "https://doi.org/10.1002/asna.202013654"),
    (r"Willis & Stephenson 2001", "https://doi.org/10.5194/angeo-19-289-2001"),
    (r"Stephenson & Willis 1999", "https://scixplorer.org/abs/1999A%26G....40f..21S/abstract"),
    (r"Usoskin et al\. 2021", "https://arxiv.org/abs/2103.15112"),
    (r"Miyake et al\. 2026", "https://doi.org/10.1098/rsta.2025.0264"),
    (r"Basurah 2003", "https://repository.arizona.edu/handle/10150/655725"),
    (r"Philby 1933", "https://en.wikipedia.org/wiki/Wabar_craters"),
    (r"Wynn & Shoemaker 1997", "https://www.mail-archive.com/meteorite-list@meteoritecentral.com/msg06848.html"),
    (r"Prescott et al\. 2004", "https://doi.org/10.1029/2003JE002136"),
    (r"Losiak et al\. 2016", "https://doi.org/10.1111/maps.12616"),
    (r"Losiak et al\. 2024", "https://www.hou.usra.edu/meetings/lpsc2024/pdf/1499.pdf"),
    (r"Losiak 2023", "https://doi.org/10.2478/mgrsd-2023-0016"),
    (r"Sighinolfi et al\. 2015", "https://doi.org/10.1111/maps.12417"),
    (r"Kofman et al\. 2010", "https://doi.org/10.1111/j.1945-5100.2010.01118.x"),
    (r"Stow, Annals of England", "https://en.wikipedia.org/wiki/John_Stow"),
    (r"Martínez Usó & Marco Castillo 2017", "https://riunet.upv.es/bitstreams/588bbf32-9f2d-4e9d-b3c5-3d6659febdda/download"),
    (r"Hartung 1976", "https://ui.adsabs.harvard.edu/abs/1976Metic..11..187H/abstract"),
    (r"Withers 2001", "https://ui.adsabs.harvard.edu/abs/2001M%26PS...36..525W/abstract"),
    (r"Westminster chronicle \(Polychronicon vol\. 9\)", "https://archive.org/details/polychroniconran09higd"),
    (r"Annales de Oseneia|Annales de Wigornia", "https://archive.org/details/annalesmonastici04luar"),
    (r"Annales de Theokesberia", "https://archive.org/details/annalesmonastici01luar"),
    (r"Chronicle of 754", "https://la.wikisource.org/wiki/Chronicon_(Isidorus_Pacensis)"),
    (r"Martínez-González 2026c", "https://doi.org/10.3847/2515-5172/ae4c8a"),
    (r"McBeath & Gheorghe 2007", "https://adsabs.harvard.edu/pdf/2007JIMO...35..139M"),
    (r"Nardi 2023", "https://ui.adsabs.harvard.edu/abs/2023JAHH...26..878N"),
    (r"Priani Saisó et al\. 2024", "https://ui.adsabs.harvard.edu/abs/2024JAHH...27...73S"),
    (r"Meyer & Kronk 2026", "https://ui.adsabs.harvard.edu/abs/2026JAHH...29...93M"),
    (r"Venkateswaran & Kapoor 2026", "https://ui.adsabs.harvard.edu/abs/2026JAHH...29..125V"),
    (r"Purananuru 229", "https://en.wikipedia.org/wiki/Purananuru"),
    (r"Fuller & Hamacher 2017", "https://ui.adsabs.harvard.edu/abs/2017JAHH...20..349F"),
    (r"Vaquero 2026", "https://doi.org/10.3847/2515-5172/ae728a"),
    (r"Gorelli 2023", "https://ui.adsabs.harvard.edu/abs/2023eMetN...8..149G"),
    (r"Sears & Sears 1977", "https://doi.org/10.1111/j.1945-5100.1977.tb00330.x"),
    (r"Hayakawa et al\. 2025", "https://doi.org/10.3847/2041-8213/ae0461"),
    (r"Chunqiu", "https://zh.wikisource.org/wiki/春秋"),
    (r"Murata & Hayakawa 2024", "https://doi.org/10.5209/dmae.94559"),
    (r"Hayakawa et al\. 2021 \(comet tails\)", "https://doi.org/10.1051/swsc/2020045"),
    (r"Hayakawa et al\. 2021 \(corona\)", "https://centaur.reading.ac.uk/92706/"),
    (r"Hayakawa et al\. 2024", "https://centaur.reading.ac.uk/114495/"),
    (r"Hayakawa et al\. 2026", "https://arxiv.org/abs/2604.24503"),
    (r"Liu, Liu & Ma 2003", "https://ui.adsabs.harvard.edu/abs/2003JAHH....6...53L"),
    (r"Wang & Siscoe 1980", "https://ui.adsabs.harvard.edu/abs/1980SoPh...66..187W"),
    (r"Stephenson et al\. 2023", "https://doi.org/10.1007/978-3-031-29493-8_22"),
    (r"Philostratus, Life of Apollonius 8\.23", "https://www.livius.org/sources/content/philostratus-life-of-apollonius/philostratus-life-of-apollonius-8.21-25/"),
    (r"Chambers 1902", "https://archive.org/details/storyofeclipses00chamrich"),
    (r"Leo the Deacon, History 4\.11", "https://archive.org/details/leonisdiaconica00liutgoog"),
    (r"Martínez Usó & Marco Castillo 2022", "https://repositori.uji.es/server/api/core/bitstreams/756065b5-e4e1-4221-9199-4879d79d085b/content"),
    (r"Wassenius 1733", "https://doi.org/10.1098/rstl.1733.0027"),
    (r"Gurzadyan & Vardanyan 2004", "https://arxiv.org/abs/physics/0405073"),
    (r"Molnar 1997", "https://ui.adsabs.harvard.edu/abs/1997AAS...191.3503M"),
    (r"Augustine, City of God 21\.8", "https://www.newadvent.org/fathers/120121.htm"),
    (r"Eusebius, Praeparatio evangelica 10\.10", "https://www.tertullian.org/fathers/eusebius_pe_10_book10.htm"),
    (r"Barsegian & Parsamian 1990", "https://arar.sci.am/Content/110276/file_0.pdf"),
    (r"Barsegian et al\. 2003", "https://arar.sci.am/Content/45983/file_0.pdf"),
    (r"Chladni 1819(?:, pp?\. [\d-]+)?", "https://archive.org/details/bub_gb_X_MRAAAAYAAJ"),
    (r"Flight 1887(?:, pp?\. [\d-]+)?", "https://archive.org/details/chapterinhistory00fligrich"),
    (r"Farrington 1915(?:, pp?\. [\d-]+)?", "https://archive.org/details/catalogueofmeteo00farrrich"),
    (r"Angot 1897(?:, pp?\. [\d-]+)?", "https://archive.org/details/auroraborealis00angogoog"),
    (r"Kirkwood 1867(?:, pp?\. [\d-]+)?", "https://archive.org/details/meteoricastro00kirkrich"),
    (r"Phipson 1867(?:, pp?\. [\d-]+)?", "https://archive.org/details/meteorsaerolite00phipgoog"),
    (r"Bigot de Morogues 1812(?:, pp?\. [\d-]+)?", "https://archive.org/details/morogues_memoire_chutes_pierres_french_1812"),
    (r"Garrison et al\. 2021(?:, Table A1)?", "https://doi.org/10.5194/cp-17-2607-2021"),
    (r"Hutchison et al\. 2024", "https://doi.org/10.1073/pnas.2416699122"),
    (r"CBAT nova list", "http://www.cbat.eps.harvard.edu/nova_list.html"),
    (r"Shara et al\. 1984", "https://doi.org/10.1086/162260"),
    (r"Dieball et al\. 2010", "https://arxiv.org/abs/1001.1161"),
    (r"Tappert et al\. 2013", "https://doi.org/10.1093/mnras/stt139"),
    (r"Thorsett 1992", "https://doi.org/10.1038/356690a0"),
    (r"Schaefer 1993", "https://doi.org/10.1086/133301"),
    (r"Strom 1994", "https://doi.org/10.1093/mnras/268.1.L5"),
    (r"Motizuki et al\. 2009", "https://arxiv.org/abs/0902.3446"),
    (r"Green & Stephenson 2004", "https://doi.org/10.1016/j.astropartphys.2003.08.002"),
    (r"Dee et al\. 2017", "https://arxiv.org/abs/1608.02308"),
    (r"Terrasi et al\. 2020", "https://doi.org/10.1017/RDC.2020.58"),
    (r"Rakowski et al\. 2026", "https://doi.org/10.1017/RDC.2026.10202"),
    (r"Liu et al\. 2019", "https://arxiv.org/abs/1909.05714"),
    (r"Suherli et al\. 2026", "https://arxiv.org/abs/2512.04956"),
    (r"Hofmann et al\. 2023", "https://doi.org/10.1016/j.jas.2023.105827"),
    (r"Howard 1802", "https://archive.org/details/howard_meteorites_1802_english"),
    (r"Fritz 1873(?:, pp?\. [\d-]+)?", "https://books.google.com/books?id=vD8D_NC3i8QC"),
    (r"Jean de Roye, Chronique scandaleuse", "https://archive.org/details/journaldejeande02royegoog"),
    (r"Tycho Brahe, Historia coelestis \(1666\), p\. \d+", "https://archive.org/details/den-kbd-pil-220022001400-001"),
    (r"Tycho Brahe, Meteorologisk dagbog \(1876\), pp?\. [\d-]+", "https://archive.org/details/meteorologiskeda00brahuoft"),
    (r"Tycho Brahe, Observationes septem cometarum \(1867\)", "https://archive.org/details/tychonisbraheob00brahgoog"),
    (r"David Fabricius, Calendarium historicum \(Emden yearbook 6\), p\. \d+", "https://archive.org/details/Jahrbuch_der_Gesellschaft_fr_Bildende-6"),
    (r"David Fabricius to Kepler, 1607 \(Emden yearbook 7\), p\. \d+", "https://archive.org/details/Jahrbuch_der_Gesellschaft_fr_Bildende-7"),
    (r"Caesarius of Heisterbach, Dialogus miraculorum X\.\d+", "https://archive.org/details/caesariiheister02stragoog"),
    (r"Martin of Troppau, Chronicon", "https://www.dmgh.de/mgh_ss_22/"),
    (r"Annales Cavenses", "https://www.dmgh.de/mgh_ss_3/"),
    (r"Robert of Auxerre, Chronicon", "https://www.dmgh.de/mgh_ss_26/"),
    (r"Annals of Weihenstephan 1275", "https://www.dmgh.de/mgh_ss_9/"),
    (r"Cosmae chronica, continuatio canonicorum Pragensium", "https://www.dmgh.de/mgh_ss_9/"),
    (r"Pietro Cantinelli, Chronicon", "https://archive.org/details/petricantinelli00cantgoog"),
    (r"Stefano Infessura, Diario.*", "https://archive.org/details/diariodellacitt01infeuoft"),
    (r"Chronicle of Oliva", "https://archive.org/details/scriptoresrerum00stregoog"),
    (r"Monumenta historiae Danicae 2\.II.*", "https://archive.org/details/monumentahistori02rr"),
    (r"Raynaldus & Laderchi, Annales ecclesiastici 35", "https://archive.org/details/annalesecclesias35barouoft"),
    (r"Neuhäuser et al\. 2016", "https://arxiv.org/abs/1607.05032"),
    (r"Martínez Usó & Marco 2019", "https://hdl.handle.net/10234/182855"),
    (r"Annales Corbeienses \d+", "https://www.dmgh.de/mgh_ss_3/"),
    ("Gesta Trevirorum", "https://archive.org/details/bub_gb_4d8-AAAAcAAJ"),  # Wyttenbach & Müller ed., vol. 2 (1838)
    ("Flores historiarum", "https://archive.org/details/floreshistoriaru03pari"),  # Luard ed., vol. 3 (1890)
    (r"Sanudo, Diarii, vol\. 7", "https://archive.org/details/idiariidimarinos07sanu"),
    (r"Sanudo, Diarii, vol\. 11", "https://archive.org/details/idiariidimarinos11sanu"),
    (r"Sanudo, Diarii, vol\. 12", "https://archive.org/details/idiariidimarinos12sanu"),
    (r"Sanudo, Diarii, vol\. 34", "https://archive.org/details/idiariidimarinos34sanu"),
    (r"Sanudo, Diarii, vol\. 37", "https://archive.org/details/idiariidimarinos37sanu"),
    (r"Sanudo, Diarii, vol\. 49", "https://archive.org/details/idiariidimarinos49sanu"),
    (r"Sanudo, Diarii, vol\. 52", "https://archive.org/details/idiariidimarinos52sanu"),
    (r"Knebel, Diarium \(Basler Chroniken 3\)", "https://archive.org/details/baslerchroniken03unse"),
    (r"Ryff, Chronik \(Basler Chroniken 1\)", "https://archive.org/details/baslerchroniken01unse"),
    (r"Wassenberch, Chronik", "https://archive.org/details/diechronikender14kommgoog"),
    (r"Annales de Wigornia", "https://archive.org/details/rerumbritannicar0004henr"),
    (r"Annales de Wintonia", "https://archive.org/details/rerumbritannicar0002henr"),
    (r"Chronicle of Saint-Denis, book 17", "https://archive.org/details/chroniquedurelig12dionuoft"),
    (r"Cronaca malatestiana", "https://archive.org/details/p2rerumitalicarums15card"),
    (r"Matthaeus de Griffonibus, Memoriale", "https://archive.org/details/p2rerumitalicarums18card"),
    (r"Chronicon Tolosanum", "https://archive.org/details/recueildeshistor19bouq"),
    (r"Majus chronicon Lemovicense", "https://archive.org/details/recueildeshistor21bouq"),
    (r"A Chronicle of London 1089-1483", "https://archive.org/details/achroniclelondo00tyrrgoog"),
    (r"Annales ecclesiastici, vol\. 26", "https://archive.org/details/annalesecclesias26barouoft"),
    (r"Appenwiler, Chronik \(Basler Chroniken 4\)", "https://archive.org/details/baslerchroniken04unse"),
    (r"Chronicon Conimbricense", "https://archive.org/details/espaasagradathea23flre"),
    (r"Astronomia: Eclipses e Trânsitos", "https://rjtx.hopto.org/sphaera/eclipses_portugueses.html"),
    (r"Annales Sancti Albini Andegavenses", "https://archive.org/details/RecueilDesHistoriensDesGaules121781"),
    (r"Liber regiminum Padue", "https://archive.org/details/p1rerumitalicarums08card"),
    (r"Bauch 2023", "https://doi.org/10.58079/rhbu"),
    (r"Chronicle of Rainald of Angers", "https://archive.org/details/recueildeshistor11bouq"),
    (r"Chronicon Floriacense", "https://archive.org/details/RecueilDesHistoriensDesGaules81752"),
    (r"Annales Altahenses maiores", "https://www.dmgh.de/mgh_ss_20/index.htm"),
    (r"Codex Modoetiensis of Paul the Deacon", "https://archive.org/details/RerumItalicarumScriptores1"),
    (r"Zhongxing xiaoji (?P<n>\d+)", KANRIPO + "/KR2b0018/blob/master/KR2b0018_{n:03d}.txt"),
    (r"Wenxian tongkao (?P<n>\d+)", KANRIPO + "/KR2m0009/blob/master/KR2m0009_{n:03d}.txt"),
    (r"Jianyan yilai xinian yaolu (?P<n>\d+)", KANRIPO + "/KR2b0024/blob/master/KR2b0024_{n:03d}.txt"),
    (r"Yuhai (?P<n>\d+)", KANRIPO + "/KR3k0032/blob/master/KR3k0032_{n:03d}.txt"),
    (r"Zizhi tongjian (?P<n>\d+)", KANRIPO + "/KR2b0007/blob/master/KR2b0007_{n:03d}.txt"),
    (r"Shiliuguo chunqiu (?P<n>\d+)", KANRIPO + "/KR2i0005/blob/master/KR2i0005_{n:03d}.txt"),
    (r"Tongzhi 192", KANRIPO + "/KR2d0006/blob/master/KR2d0006_218.txt"),
    (r"Tongzhi (?P<n>\d+)", KANRIPO + "/KR2d0006/blob/master/KR2d0006_{n:03d}.txt"),
    (r"Huayang guozhi (?P<n>\d+)", KANRIPO + "/KR2i0003/blob/master/KR2i0003_{n:03d}.txt"),
    (r"Hirayama 1911", "https://scixplorer.org/abs/1911Obs....34..193H/abstract"),
    (r"Anales del Cuzco [\d, ]+", "https://archive.org/details/analesdelcuzco1600palm"),
    (r"Jesuit Relations 48, ch\. 1", "https://archive.org/details/jesuitrelationsa48jesuuoft"),
    (r"Jesuit Relations 50, ch\. 10", "https://archive.org/details/jesuitrelationsa50jesuuoft"),
    (r"Josselyn 1674", "https://archive.org/details/accounttwovoyag00Joss"),
    (r"Mather 1683", "https://archive.org/details/komtographiaordi00math"),
    (r"Banks 1896, ch\. \d+", "https://archive.org/details/journalofrightho00bankuoft"),
    (r"Cook 1777, vol\. 1", "https://www.gutenberg.org/ebooks/15777"),
    (r"Collins 1798", "https://www.gutenberg.org/ebooks/12565"),
    (r"Hamacher 2013", "https://arxiv.org/abs/1309.3367"),
    (r"Symeon of Durham, Historia regum", "https://en.wikipedia.org/wiki/Historia_Regum"),
    (r"Malvezzi, Chronicon Brixianum", "https://hdl.handle.net/10234/182855"),
    (r"our calculation \(hasegawa2002_orbits\.py\)", "https://github.com/guillochon/guest-stars/blob/main/research/hasegawa2002_orbits.py"),
    (r"our calculation \(oceania_americas\.py\)", "https://github.com/guillochon/guest-stars/blob/main/research/oceania_americas.py"),
    (r"Jesuit Relations 2, pp\. \d+-\d+", "https://archive.org/details/jesuitrelationsa02jesuuoft"),
    (r"Jesuit Relations 68, pp\. \d+-\d+", "https://archive.org/details/jesuitrelationsa68jesuuoft"),
    (r"Collections of the Massachusetts Historical Society 2, pp\. \d+-\d+", "https://archive.org/details/bim_eighteenth-century_collections-of-the-massa_1793_2"),
    (r"(?:Williams|Gannett) 1785", "https://archive.org/details/mobot31753002119144"),
    (r"Silverman 2005", "https://doi.org/10.1016/j.jastp.2005.01.002"),
    (r"McMurry et al\. 2007", "https://doi.org/10.1071/WF05095"),
    (r"al-Saqqaf 1940, vol\. 2, pp\. 54, 68", "https://archive.org/details/AAlexandrina-076418"),
    (r"Basurah, al-I'jaz al-'ilmi 19", "https://www.eajaz.org/index.php/component/content/article/77-Nineteenth-issue/779-History-lint-meteor-crash-in-the-Empty-Quarter"),
    (r"our calculation \(tarim_fire\.py\)", "https://github.com/guillochon/guest-stars/blob/main/research/tarim_fire.py"),
    (r"Ahn 2005", "https://doi.org/10.5140/JASS.2005.22.3.293"),
    (r"Zizhi tongjian 209", "https://zh.wikisource.org/wiki/%E8%B3%87%E6%B2%BB%E9%80%9A%E9%91%91/%E5%8D%B7209"),
    (r"Nithard, Histories", "https://www.thelatinlibrary.com/nithardus.html"),
    (r"Liber Pontificalis", "https://archive.org/details/duchesne01"),
    (r"Sicoli et al\. 2023", "https://doi.org/10.4995/sccie.2023.666301"),
    (r"Sicoli et al\. 2024", "https://riunet.upv.es/handle/10251/219898"),
    (r"Martínez et al\. 2022", "https://riunet.upv.es/handle/10251/196927"),
    (r"Martínez & Marco 2021", "http://hdl.handle.net/10234/194571"),
    (r"Sicoli, Cesario & Gorelli 2022", "https://ui.adsabs.harvard.edu/abs/2022JAHH...25..213S"),
    (r"Sicoli & Testa 2025", "https://ui.adsabs.harvard.edu/abs/2025JAHH...28..925S"),
    (r"Hasegawa & Nakano 2001", "https://doi.org/10.1093/pasj/53.5.931"),
    (r"Hasegawa 2002, no\. \d+", "https://doi.org/10.1093/pasj/54.6.1091"),
    (r"Esquivel y Navia 1980", "https://openlibrary.org/works/OL6365894W"),
    (r"Seiner Lizárraga 2009", "https://openlibrary.org/works/OL18786352W"),
    (r"Robles, Diario de sucesos notables", "https://historicas.unam.mx/comunicacion-publica/proyectos-especiales/gran-cometa-de-1680"),
    # Monumenta Germaniae Historica, Scriptores: scans of the folio volumes
    (r"Annales Sanctae Columbae Senonensis", "https://archive.org/details/gri_33125006186502"),
    (r"Fragmentum chronici Fontanellensis", "https://archive.org/details/gri_33125006186494"),
    (r"Annales Einsidlenses", "https://archive.org/details/gri_33125006186577"),
    (r"Annales Sancti Maximini Trevirensis", "https://archive.org/details/gri_33125006186585"),
    (r"Lampert of Hersfeld, Annales", "https://archive.org/details/gri_33125006186593"),
    (r"Bernold, Chronicon", "https://archive.org/details/gri_33125006186593"),
    (r"Anselm of Gembloux, Chronica", "https://archive.org/details/gri_33125006186601"),
    (r"Hugh of Flavigny, Chronicon", "https://archive.org/details/gri_33125006186627"),
    (r"Historia Francorum Senonensis", "https://archive.org/details/gri_33125006186635"),
    (r"Annales Pragenses", "https://archive.org/details/gri_33125006186635"),
    (r"Annales Sancti Rudberti Salisburgenses", "https://archive.org/details/gri_33125006186635"),
    (r"Annales Remenses et Colonienses", "https://archive.org/details/gri_33125006186718"),
    (r"Annales Sancti Blasii", "https://archive.org/details/gri_33125006186726"),
    (r"Annales Reicherspergenses", "https://archive.org/details/gri_33125006186726"),
    (r"Annales Colonienses maximi", "https://archive.org/details/gri_33125006186726"),
    (r"Baldwin of Ninove, Chronicon", "https://archive.org/details/gri_33125006186809"),
    (r"JPL Horizons\b.*", HORIZONS),
    (r"JPL Small-Body Database", "https://ssd.jpl.nasa.gov/tools/sbdb_lookup.html"),
    (r"our calculation \(auspicious_stars\.py\)", "https://github.com/guillochon/guest-stars/blob/main/research/auspicious_stars.py"),
    (r"our integration \(previous_visits\.py\)", "https://github.com/guillochon/guest-stars/blob/main/research/previous_visits.py"),
    (r"Yeomans & Kiang 1981", "https://ui.adsabs.harvard.edu/abs/1981MNRAS.197..633Y"),
    (r"Panyushkina et al\. 2024", "https://doi.org/10.1038/s43247-024-01618-x"),
    (r"Hasegawa & Nakano 2003", "https://doi.org/10.1046/j.1365-8711.2003.07009.x"),
    (r"Meyer et al\. 2020", "https://arxiv.org/abs/2012.15583"),
    (r"Meyer & Kronk 2025", "https://ui.adsabs.harvard.edu/abs/2025JAHH...28...29M"),
    (r"Cui et al\. 2025", "https://doi.org/10.1016/j.icarus.2024.116382"),
    (r"Martínez-González 2026a", "https://doi.org/10.3847/2515-5172/ae8791"),
    (r"Martínez-González 2026b", "https://doi.org/10.3847/2515-5172/ae914f"),
    (r"Hasegawa & Nakano 1995", "https://doi.org/10.1093/pasj/47.5.699"),
    (r"Miyake et al\. 2012", "https://doi.org/10.1038/nature11123"),
    (r"Miyake et al\. 2013", "https://doi.org/10.1038/ncomms2783"),
    (r"Neuhäuser, Neuhäuser & Chapman 2021", "https://arxiv.org/abs/2012.06285"),
    (r"Neuhäuser & Neuhäuser 2021", "https://doi.org/10.1002/asna.202113872"),
    (r"Neuhäuser et al\. 2024", "https://arxiv.org/abs/2412.13756"),
    (r"Neuhäuser et al\. 2025", "https://arxiv.org/abs/2512.13277"),
    (r"Yang, Vogt & Hoffmann 2025", "https://arxiv.org/abs/2505.10728"),
    (r"Shara et al\. 2017", "https://arxiv.org/abs/1704.00086"),
    (r"Guerrero et al\. 2025", "https://arxiv.org/abs/2412.12813"),
    (r"Guo et al\. 2026", "https://arxiv.org/abs/2611.22800"),
    (r"Park et al\. 2016", "https://arxiv.org/abs/1611.03576"),
    (r"Hoffmann & Vogt 2020", "https://arxiv.org/abs/2007.01013"),
    (r"Schaefer 2023\b.*", "https://arxiv.org/abs/2308.13668"),
    (r"Schaefer 2010\b.*", "https://arxiv.org/abs/0912.4426"),
    (r"Shipley 2025\b.*", "https://figshare.com/articles/journal_contribution/29377373"),
    (r"Pei et al\. 2026\b.*", "https://arxiv.org/abs/2607.15245"),
    (r"Wollaston 1789\b.*", "https://archive.org/details/bim_eighteenth-century_a-specimen-of-a-general-_wollaston-francis_1789"),
]
MONTHS = {m: i for i, m in enumerate("Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec".split(), 1)}
SEASONS = {"spring": (3, 1.5), "summer": (6, 1.5), "autumn": (9, 1.5), "winter": (12, 1.5)}


def yr(y: int) -> str:
    return f"{-y} BCE" if y < 0 else f"{y} CE"


def when_of(e: dict) -> tuple[float, float]:
    """A record's date as a fractional year and a half-width in years (0.5 when only the year is known)."""
    w = e["when"]
    ms = [MONTHS[m] for m in re.findall(r"\b(Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)", w)]
    if ms:
        lo, hi = ms[0], ms[-1] + (12 if ms[-1] < ms[0] else 0)
        return e["year"] + ((lo + hi) / 2 - .5) / 12, (hi - lo + 1) / 24
    for k, (m, h) in SEASONS.items():
        if k in w.lower():
            return e["year"] + (m - .5) / 12, h / 12
    return e["year"] + .5, .5


def is_comet(e: dict) -> bool:
    return not e.get("computed") and (e["type"] in ("comet", "uncertain") or "comet" in e["title"].lower())


def near_comet(e: dict, year: int) -> bool:
    """For Halley before 240 BCE, whose dates and records are both loose: a comet within a year."""
    gap = abs(e["year"] - year) - (1 if (e["year"] < 0) != (year < 0) else 0)
    return gap <= 1 and is_comet(e)


def near_date(e: dict, year: int, date: str, months: float = 4) -> bool:
    """A comet record whose dates fall within a few months of a perihelion date."""
    if not is_comet(e) or abs(e["year"] - year) > 1:
        return False
    d, m = date.split()
    t = year + (MONTHS[m] - 1 + int(d) / 31) / 12
    c, h = when_of(e)
    return abs(c - t) <= h + months / 12


def fits(back: list[tuple]) -> list[tuple]:
    """Of the returns before the earliest identified one, given as (time, spread, ...) from the latest back, those whose range
    (twice the spread) is no wider than the time to the next return. The first that fails ends the list."""
    for k in range(1, len(back)):
        if 2 * back[k][1] > back[k - 1][0] - back[k][0]:
            return back[1:k]
    return back[1:]


def off_by(s: float) -> str:
    return ("less than two weeks" if s < .03 else f"about {max(1, round(12 * s))} month{'s' * (round(12 * s) > 1)}" if s < .95 else
            f"about {round(s, 1):g} years" if s < 5 else f"about {s:.0f} years")


def returns(events: list[dict], track: int, name: str, label: str, stops: list, find, loose, about) -> dict:
    """Join a comet's recorded returns, add a computed marker for each return with no record,
    and tie records near an unrecorded return to it loosely."""
    pts, ghosts = [], []
    match = lambda year, culture, extra: [i for i, e in enumerate(events) if find(e, year, extra) and (culture is None or culture in e["cultures"])]
    # How far the returns before the earliest identified one may be off (research/return_spread.py), nearest first.
    first = next(k for k, (y, _, c, x) in enumerate(stops) if match(y, c, x))
    widths = json.loads((DATA / "return_spread.json").read_text(encoding="utf-8")).get(name.split("/")[0], [])
    assert len(widths) == first, (name, first, len(widths))
    back = fits([(stops[first][0], 0)] + [(stops[first - 1 - k][0], w) for k, w in enumerate(widths)])
    spread = dict(back)
    for year, date, culture, extra in stops[first - len(back):]:
        hits = match(year, culture, extra)
        assert len(hits) <= 1, (name, year, [events[i]["title"] for i in hits])
        cal = "Julian calendar" if year < 1582 else "Gregorian calendar"
        if hits:
            pts.append({"i": hits[0], "culture": culture or events[hits[0]]["cultures"][0],
                        "date": f"{date} {yr(year)}", "loose": []})
            continue
        near = [i for i, e in enumerate(events) if loose(e, year, date)]
        names = "; ".join(f"“{events[i]['title']}” ({' and '.join(events[i]['cultures'])}, "
                          f"{yr(events[i]['year'])})" for i in near)
        why, source, *verdict = about(year, extra)  # verdict: what the source says of the records near this return
        detail = f"{label} passed perihelion on {date} {yr(year)} ({cal}). {why} "
        wide = {}
        if year in spread:
            w = spread[year]
            detail += (f"{'But by' if w >= .5 else 'By'} our calculation, small changes in the push of the comet's own jets, together with the pull of the planets, "
                       f"could put the date off by {off_by(w)}" + (" (one standard deviation; the bar spans it). " if w >= .5 else ". "))
            source += "; our calculation (return_spread.py)"
            wide = {"lo": round(year - w, 1), "hi": round(year + w, 1)} if w >= .5 else {}
        detail += (f"Comet records close to that date that may be this return: {names}. The dotted lines join them."
                   if near else verdict[0] if verdict and verdict[0] else "No comet record on this timeline is close enough to that date.")
        ghosts.append({"year": year, "when": date, "type": "comet", "cultures": [], "computed": True, "track": track,
                       "title": f"{label}, computed return", "detail": detail, "status": "computed",
                       "source": source, "cites": cite(source), "sky": [], **wide})
        pts.append({"ghost": len(ghosts) - 1, "date": f"{date} {yr(year)}", "loose": near})
    base = len(events)
    events.extend(ghosts)
    for q in pts:
        if "ghost" in q:
            q["i"] = base + q.pop("ghost")
    return {"name": name, "label": label, "kind": "comet", "track": track, "pts": pts}


def sep(ra1: float, dec1: float, ra2: float, dec2: float) -> float:
    """Angle between two points on the sky, in degrees."""
    a, b, c, d = map(math.radians, (ra1, dec1, ra2, dec2))
    return math.degrees(math.acos(max(-1, min(1, math.sin(b) * math.sin(d) + math.cos(b) * math.cos(d) * math.cos(a - c)))))


def remnants(events: list[dict], track: int) -> list[dict]:
    """Supernovae dated from their remnants, with no record of their own: a marker at the
    estimated year, a bar over its range, and loose ties to the record proposed for it in the
    literature and to any guest star in that range recorded near its place in the sky."""
    out = []
    data = json.loads((DATA / "remnants.json").read_text(encoding="utf-8"))
    known = {x["record"]["year"] for x in data if x["record"] and x["record"]["strength"] == "identified"}
    for r in (x for x in data if x["year_lo"] != x["year_hi"] and (x["year_hi"] is None or x["year_hi"] - x["year_lo"] <= 1000 or x.get("wide"))):
        lo, hi = r["year_lo"], r["year_hi"]
        rng = f"after about {yr(lo)}" if hi is None else f"between {yr(lo)} and {yr(hi)}"
        near = []
        for i, e in enumerate(events):
            if e.get("computed") or e["type"] not in ("nova", "supernova", "uncertain") or e["year"] < lo or (hi and e["year"] > hi):
                continue
            proposed = r["record"] and r["record"]["year"] == e["year"] and e["type"] in ("supernova", "nova")
            if e["year"] in known and not proposed:
                continue  # a supernova whose remnant is already known
            if proposed or any(s_["r"] <= 10 and sep(r["ra"], r["dec"], s_["ra"], s_["dec"]) <= max(s_["r"], 3) for s_ in e["sky"]):
                near.append(i)
        detail = f"The remnant dates the explosion {rng}. {r['note']} "
        if near:
            detail += "Guest-star records in that range near its place in the sky, or proposed for it: " + "; ".join(
                f"\u201c{events[i]['title']}\u201d ({yr(events[i]['year'])})" for i in near) + ". The dotted lines join them."
        elif r["record"]:
            detail += f"Proposed record, not on this timeline: {r['record']['description']} ({r['record']['strength']})."
        else:
            detail += "No guest-star record on this timeline falls in that range near its place in the sky."
        source = "; ".join(x["short"] for x in r["refs"])
        events.append({"year": r["year"], "when": "", "type": "supernova", "cultures": [], "computed": True,
                       "track": track, "lo": lo, "hi": hi,
                       "title": f"Supernova that left {r['name']}", "detail": detail.strip(), "status": "computed",
                       "source": source, "cites": [{"text": x["short"], "url": x["url"]} for x in r["refs"]],
                       "sky": [{"name": r["name"].split(" (")[0], "ra": r["ra"], "dec": r["dec"], "r": 2}]})
        out.append({"name": r["name"], "label": r["name"], "kind": "remnant", "track": track,
                    "pts": [{"i": len(events) - 1, "date": f"about {yr(r['year'])}", "loose": near}]})
    return out


def periodic(events: list[dict]) -> list[dict]:
    def halley_about(year, _):
        return ("Yeomans and Kiang computed the date from the later, observed returns; no record before 240 BCE is known "
                "to be Halley's, and they allow an error of about a month. By our calculation it could have been seen "
                f"by eye from latitude 34 N {HALLEY_SEEN[year]}.", "Yeomans & Kiang 1981")

    def about(code, label):
        def f(year, epoch):
            seen = epoch - (epoch < 1)  # JPL counts a year 0
            gap = abs(year - seen) - (year < 0 < seen)
            way = "backward" if year < seen else "forward"
            return (f"The date comes from JPL's orbit for the {label} return of {yr(seen)}, integrated {way} "
                    f"{gap} years; the further from an observed return, the less certain the date.",
                    f"JPL Horizons, {code} record {RECORDS[code][epoch]}")
        return f

    def titled(t):
        return lambda e, year, title: not e.get("computed") and abs(e["year"] - year) <= 1 and e["title"] == title

    def linked(e, year, x):
        return x[0] is not None and titled(x[0])(e, year, x[0])

    def unlinked(e, year, date):  # the sources weigh the records near these returns: we add no ties of our own
        return False

    halley = [(y, d, c, None) for y, d, c in HALLEY]
    return [
        returns(events, 0, "1P/Halley", "Halley's comet", halley,
                lambda e, year, _: not e.get("computed") and abs(e["year"] - year) <= 1 and "Halley" in e["title"],
                lambda e, year, date: near_comet(e, year), halley_about),
        returns(events, 1, "109P/Swift-Tuttle", "Comet Swift–Tuttle",
                [(y, d, None, (t, ep)) for y, d, ep, t in SWIFT_TUTTLE],
                lambda e, year, x: x[0] is not None and titled(x[0])(e, year, x[0]),
                lambda e, year, date: near_date(e, year, date), lambda y, x: about("109P", "Swift–Tuttle")(y, x[1])),
        returns(events, 2, "55P/Tempel-Tuttle", "Comet Tempel–Tuttle",
                [(y, d, None, (t, ep)) for y, d, ep, t in TEMPEL_TUTTLE],
                lambda e, year, x: x[0] is not None and titled(x[0])(e, year, x[0]),
                lambda e, year, date: near_date(e, year, date)
                or (e["type"] == "meteor" and "Leonid" in e["title"] + e["detail"] and -1 <= e["year"] - year <= 2),
                lambda y, x: about("55P", "Tempel–Tuttle")(y, x[1])),
        returns(events, 3, "12P/Pons-Brooks", "Comet Pons–Brooks",
                [(y, d, None, (t, note)) for y, d, t, note in PONS_BROOKS], linked, unlinked,
                lambda y, x: ("Meyer and colleagues computed the date from positions between 1385 and 2020.", "Meyer et al. 2020", x[1])),
        returns(events, 7, "153P/Ikeya-Zhang", "Comet Ikeya–Zhang",
                [(y, d, None, (t, note)) for y, d, t, note in IKEYA_ZHANG], linked, unlinked,
                lambda y, x: ("Hasegawa and Nakano computed the date from the visits of 877, 1661 and 2002; it may be off by two or "
                              "three years.", "Hasegawa & Nakano 2003", x[1])),
        returns(events, 7, "C/1743 X1", "the great comet of 1744",
                [(y, d, None, (t, note)) for y, d, t, note in CHESEAUX], linked, unlinked, None),
    ]


def tcrb_projection() -> list[tuple[float, float]]:
    """T CrB's unrecorded eruptions as (fractional year, one-standard-deviation uncertainty in years):
    between the eruptions of 1217 and 1787 at even spacing, a Brownian bridge with TCRB_SIGMA a
    cycle; before 1217 the mean cycle to 1946 projected back, a random walk plus the error of the mean."""
    (t0, *_), (t1, *_) = TCRB[0], TCRB[1]
    n = 7
    out = [(t0 + k * (t1 - t0) / n, TCRB_SIGMA * math.sqrt(k * (n - k) / n)) for k in range(1, n)]
    cycles = 9
    mean = (TCRB[-1][0] - t0) / cycles
    back = [(t0 - k * mean, math.sqrt(k * TCRB_SIGMA ** 2 + (k * TCRB_SIGMA / math.sqrt(cycles)) ** 2))
            for k in range(int((t0 - TCRB_START) / mean) + 1)]
    return sorted(out + fits(back))


# Three bursts of carbon-14 in dated tree rings, each put down to an extreme solar particle storm:
# (year, first and last year, words for the date, note, source, records discussed with it).
STORMS = [
    (-664, -664, -663, "664 or 663 BCE",
     "The three Assyrian reports of red glows that Hayakawa and colleagues read as possible aurorae fall within some "
     "fifteen years of it; one of them, dated to 679-655 BCE, may be of the same years.",
     "Panyushkina et al. 2024; Hayakawa et al. 2019", ["Red glow blazing high in the sky"]),
    (774, 774, 775, "774 or 775 CE",
     "Whether anyone saw its lights is argued: the signs of 772 and 773 in Syria are too early, and the red "
     "cross in England has been read both as an aurora and as a halo.",
     "Miyake et al. 2012; Usoskin et al. 2013; Neuhäuser & Neuhäuser 2015", ["A red cross in the sky after sunset"]),
    (993, 992, 994, "992 to 994 CE",
     "Red skies were reported from Saxony, Ireland and Korea between October 992 and January 993, and Hayakawa and "
     "colleagues link them to the same active Sun.",
     "Miyake et al. 2013; Hayakawa et al. 2017 (990s)",
     ["Blood-red sky on St Stephen's night", "The whole sky red three times", "The gate of heaven opened"])]


def storms(events: list[dict], track: int) -> list[dict]:
    """Solar storms dated from carbon-14 in tree rings, tied to the aurora-like records discussed with them."""
    out = []
    for year, lo, hi, words, note, source, titles in STORMS:
        near = [i for i, e in enumerate(events) if not e.get("computed") and e["title"] in titles and abs(e["year"] - year) <= 4]
        assert len(near) == len(titles), (year, titles)
        events.append({"year": year, "when": "", "type": "sky", "cultures": [], "computed": True, "track": track,
                       "lo": lo, "hi": hi, "title": "Solar storm recorded in tree rings",
                       "kicker": "Solar storm · dated from tree rings",
                       "detail": f"Tree rings of {words} hold a sudden excess of carbon-14, put down to a burst of "
                                 "particles from the Sun stronger than any measured directly. Such an outburst may come with aurorae "
                                 f"far from the poles, but need not. {note} The dotted lines join the records discussed with it.",
                       "status": "computed", "source": source, "cites": cite(source), "sky": []})
        out.append({"name": f"storm {year}", "label": "the solar storm", "kind": "storm", "track": track,
                    "pts": [{"i": len(events) - 1, "date": words, "loose": near}]})
    return out


# Meteorite craters whose dates fall within the span of the register: (name, place, year of the marker, first and last year of
# the range, words for the date, how it was dated and what may have been seen, source, records discussed with it).
CRATERS = [
    ("Kaali", "on the island of Saaremaa, Estonia", -1490, -1530, -1450, "soon after 1530 to 1450 BCE",
     "Charred wood in the earth thrown out of the crater gives the date; older studies range from about 6400 to 400 BCE. People already lived "
     "on the island, so the fall was probably seen, but no text tells of it. An arrowhead of meteoritic iron from a lake village of 900 to 800 BCE at "
     "Mörigen in Switzerland may be a piece of it that was traded across Europe.", "Losiak et al. 2016; Hofmann et al. 2023", []),
    ("Kamil", "in the desert of southern Egypt", -1000, -1600, -400, "1600 to 400 BCE",
     "The glow stored in heated sand gives the date; the authors' safe range is 2000 BCE to 500 CE. The crater, 45 meters wide, "
     "lies far from the Nile, and we know of no Egyptian text that can be tied to it.", "Sighinolfi et al. 2015", []),
    ("Campo del Cielo", "in the Chaco, Argentina", 475, 410, 540, "410 to 540 CE",
     "Charcoal in the thrown-out earth gives the date, still a preliminary result; an older one was about 2000 BCE. The iron weighed "
     "thousands of tons and must have been seen over a wide region, but nobody there kept written records.", "Losiak et al. 2024", []),
    ("Whitecourt", "in Alberta, Canada", 850, 850, None, "after about 850 CE",
     "Charcoal under the thrown-out earth shows that the crater is less than about 1,100 years old. It is 36 meters wide.",
     "Kofman et al. 2010", []),
    ("Wabar", "in the Empty Quarter of Arabia", 1714, 1676, 1752, "1676 to 1752",
     "The glow stored in shocked sand gives an age of 290 years, give or take 38. Two sights have been proposed as the fall. The fire at Tarim "
     "in 1704 has the right date, but the poems that tell of it do not describe a fireball. The fireball over Riyadh in 1863 or 1891 is too late.", "Prescott et al. 2004; Basurah 2003",
     ["A fire like a wind on the outskirts of Tarim", "Fireball over Riyadh toward the south-east"])]


def craters(events: list[dict], track: int) -> list[dict]:
    """Young meteorite craters, with a bar over the range of their dates, tied to the fireballs proposed as their falls."""
    out = []
    for name, place, year, lo, hi, words, note, source, titles in CRATERS:
        near = [i for i, e in enumerate(events) if not e.get("computed") and e["title"] in titles]
        assert len(near) == len(titles), (name, titles)
        events.append({"year": year, "when": "", "type": "meteor", "cultures": [], "computed": True, "track": track,
                       "lo": lo, "hi": hi, "title": f"Meteorite impact at {name}", "kicker": "Meteorite crater · dated from the ground",
                       "detail": f"An iron meteorite struck {place}, {words}. {note}"
                                 + (" The dotted lines join them." if near else ""),
                       "status": "computed", "source": source, "cites": cite(source), "sky": []})
        out.append({"name": f"crater {name}", "label": name, "kind": "crater", "track": track,
                    "pts": [{"i": len(events) - 1, "date": words, "loose": near}]})
    return out


# A record worth weighing against a computed visit: designation -> (year, title, what we make of it).
VISIT_LEADS = {
    "C/1969 Y1": (374, "Bushy star at Tianshi",
                  "If the comet passed the Sun in the last days of October 374, it would have come out of the evening twilight about "
                  "19 to 21 November in Tianshi, near magnitude 2.5: the place and day of the bushy star of 19 November 374. "
                  "That is one position and one date, which a wrong comet would match by chance at least one time in seven, and we tried 55 "
                  "comets, so it is a lead and not an identification."),
    "C/1861 J1": (1500, "Broom star above Leibizhen",
                  "Hasegawa and Nakano identify it with the comet of 1500, which passed the Sun about 20 April by their orbit.")}
VISIT_NOTES = {
    "C/1769 P1": "The Greek comets of 346 and 341 BCE fall in the range, but no text says enough of where they stood to test them.",
    "C/1995 O1": "Marsden put it in 2215 BCE, after a close pass by Jupiter that may have changed the orbit; before it no "
                 "date can be trusted."}


def visits(events: list[dict], track: int) -> list[dict]:
    """The previous visit of each great comet with a long period (data/visits.json, from
    research/previous_visits.py), with a bar over its uncertainty."""
    out = []
    for v in json.loads((DATA / "visits.json").read_text(encoding="utf-8")):
        hist = lambda t: math.floor(t) if t >= 1 else math.floor(t) - 1  # noqa: E731  (1 BCE is year 0 there)
        year, lo, hi = hist(v["year"]), hist(v["year"] - v["sigma"]), hist(v["year"] + v["sigma"])
        lead = VISIT_LEADS.get(v["designation"])
        near = [i for i, e in enumerate(events) if lead and not e.get("computed") and (e["year"], e["title"]) == lead[:2]]
        assert not lead or len(near) == 1, lead
        short = re.sub(r" of \d{4}$", "", v["name"])
        source = "JPL Small-Body Database; our integration (previous_visits.py)" + {"C/1861 J1": "; Hasegawa & Nakano 1995", "C/1995 O1": "; Marsden 1997"}.get(v["designation"], "")
        detail = (f"Before {v['seen']}, {short} ({v['designation']}) last came by in about {yr(year)}, give or take {v['sigma']:.0f} years (one standard "
                  f"deviation; the bar spans it). We integrated its orbit backward with the pull of the planets. The spread "
                  f"{'combines the error of the orbit with' if v['formal'] else 'rests on'} an allowance of ours for "
                  f"{'the push of the comet' + chr(39) + 's own jets' if v['formal'] else 'an old orbit and the push of the comet' + chr(39) + 's own jets'}. ")
        detail += (lead[2] + " The dotted line joins them." if lead else
                   VISIT_NOTES.get(v["designation"], "With so wide a range, no record can be tied to it by date alone."))
        events.append({"year": year, "when": "", "type": "comet", "cultures": [], "computed": True, "track": track,
                       "lo": lo, "hi": hi, "title": f"Previous visit of {v['name']}", "kicker": "Long-period comet · computed from its orbit",
                       "detail": detail, "status": "computed", "source": source, "cites": cite(source), "sky": []})
        out.append({"name": v["designation"], "label": v["name"], "kind": "visit", "track": track,
                    "pts": [{"i": len(events) - 1, "date": f"about {yr(year)} ± {v['sigma']:.0f} yr", "loose": near}]})
    return out


def recurrent(events: list[dict], track: int) -> list[dict]:
    """T CrB's eruptions on the timeline: the records of them, a computed marker with an error bar
    for each projected eruption, and loose ties to any nova-like record near its place and date."""
    label = "T Coronae Borealis"
    stops = [(t, None, date, rec) for t, date, rec in TCRB if rec] + [(t, s, None, None) for t, s in tcrb_projection()]
    pts, ghosts = [], []
    for t, s, date, rec in sorted(stops, key=lambda x: x[0]):
        if rec:
            hits = [i for i, e in enumerate(events) if not e.get("computed") and (e["year"], e["title"]) == rec]
            if hits:  # until data/timeline.csv has the row, the arc passes it by
                pts.append({"i": hits[0], "date": date, "loose": []})
            continue
        year = math.floor(t) if t >= 1 else math.floor(t) - 1  # there is no year 0
        lo, hi = year - s, year + s
        near = [i for i, e in enumerate(events) if not e.get("computed") and e["type"] in ("nova", "uncertain")
                and s <= TCRB_TIES and t - 2 * s <= e["year"] + .5 <= t + 2 * s
                and any(x["r"] <= 10 and sep(TCRB_SKY["ra"], TCRB_SKY["dec"], x["ra"], x["dec"]) <= max(x["r"], 3) for x in e["sky"])]
        bridge = t < TCRB[1][0] and t > TCRB[0][0]
        why = ("It lies between the eruptions of 1217 and 1787, seven cycles apart, so the date assumes even spacing between them."
               if bridge else
               f"It is {round((TCRB[0][0] - t) / ((TCRB[-1][0] - TCRB[0][0]) / 9))} cycles before 1217, at the mean cycle "
               f"of {(TCRB[-1][0] - TCRB[0][0]) / 9:.1f} years from 1217 to 1946, and stands or falls with the reading of 1217.")
        detail = (f"By the spacing of its known eruptions, the recurrent nova T Coronae Borealis should have erupted in about "
                  f"{yr(year) if year < 1000 else year}, give or take {s:.0f} years (one standard deviation; the bar spans it). {why} In eruption T CrB "
                  "rises from about magnitude 10 to 2 within a day and fades below naked-eye sight within about a week, in "
                  "Corona Borealis, the Chinese asterism Guansuo. The intervals between its eruptions vary by about 2 years a cycle. ")
        detail += ("Records of a new star near Corona Borealis within twice that range: " + "; ".join(
            f"“{events[i]['title']}” ({' and '.join(events[i]['cultures'])}, {yr(events[i]['year'])})" for i in near)
            + ". The dotted lines join them." if near else
            "No record on this timeline of a new star near Corona Borealis falls within twice that range." if s <= TCRB_TIES else
            "With so wide a range, no record can be tied to it by date alone.")
        source = "Schaefer 2023; Schaefer 2010"
        ghosts.append({"year": year, "when": "", "type": "nova", "cultures": [], "computed": True, "track": track,
                       "lo": round(lo, 1), "hi": round(hi, 1), "title": f"{label}, projected eruption", "detail": detail,
                       "status": "computed", "source": source, "cites": cite(source), "sky": [dict(TCRB_SKY)]})
        pts.append({"ghost": len(ghosts) - 1, "date": f"about {yr(year) if year < 1000 else year} ± {s:.0f} yr", "loose": near})
    base = len(events)
    events.extend(ghosts)
    for q in pts:
        if "ghost" in q:
            q["i"] = base + q.pop("ghost")
    return [{"name": "T CrB", "label": label, "kind": "nova", "track": track, "pts": pts}]

# The 88 constellations, (RA, Dec, radius) in degrees: the center and spread of the stars in
# each figure's lines. Records from Hasegawa's catalog say "First seen in Virgo".
CONSTELLATIONS = {
    "Andromeda": (7.7, 38.7, 14),
    "Antlia": (154.4, -35.1, 8),
    "Apus": (242.0, -78.8, 4),
    "Aquarius": (335.7, -7.4, 14),
    "Aquila": (294.8, 5.0, 10),
    "Ara": (258.7, -55.9, 5),
    "Aries": (32.7, 22.8, 5),
    "Auriga": (81.7, 42.1, 11),
    "Bootes": (216.6, 32.9, 14),
    "Caelum": (71.3, -39.9, 6),
    "Camelopardalis": (71.7, 66.2, 11),
    "Cancer": (130.6, 18.0, 11),
    "Canes Venatici": (191.3, 39.9, 4),
    "Canis Major": (103.7, -21.9, 8),
    "Canis Minor": (113.3, 6.8, 4),
    "Capricornus": (314.2, -18.3, 11),
    "Carina": (142.1, -61.3, 13),
    "Cassiopeia": (14.8, 60.4, 6),
    "Centaurus": (200.9, -49.7, 14),
    "Cepheus": (327.6, 64.6, 8),
    "Cetus": (31.4, -2.6, 14),
    "Chamaeleon": (160.6, -79.4, 4),
    "Circinus": (227.3, -61.1, 4),
    "Columba": (88.1, -36.3, 7),
    "Coma Berenices": (194.2, 24.7, 8),
    "Corona Australis": (285.0, -40.0, 4),
    "Corona Borealis": (236.0, 28.1, 4),
    "Corvus": (184.5, -21.3, 4),
    "Crater": (171.5, -16.5, 7),
    "Crux": (187.5, -59.7, 4),
    "Cygnus": (302.7, 40.7, 14),
    "Delphinus": (309.9, 14.6, 4),
    "Dorado": (76.2, -59.4, 7),
    "Draco": (256.4, 66.5, 14),
    "Equuleus": (318.4, 8.5, 4),
    "Eridanus": (53.5, -26.4, 14),
    "Fornax": (40.5, -30.4, 7),
    "Gemini": (105.9, 23.0, 11),
    "Grus": (336.6, -45.1, 7),
    "Hercules": (254.8, 32.8, 14),
    "Horologium": (46.4, -54.3, 10),
    "Hydra": (152.6, -10.2, 14),
    "Hydrus": (33.4, -70.1, 9),
    "Indus": (315.1, -52.5, 6),
    "Lacerta": (336.5, 46.2, 6),
    "Leo": (157.3, 18.8, 11),
    "Leo Minor": (154.1, 35.4, 8),
    "Lepus": (83.1, -17.3, 6),
    "Libra": (229.6, -19.3, 10),
    "Lupus": (232.2, -41.4, 9),
    "Lynx": (124.6, 47.2, 14),
    "Lyra": (281.9, 36.8, 4),
    "Mensa": (80.9, -74.5, 4),
    "Microscopium": (315.4, -36.2, 6),
    "Monoceros": (104.0, -0.3, 12),
    "Musca": (187.5, -69.3, 4),
    "Norma": (243.1, -47.5, 4),
    "Octans": (295.5, -85.1, 7),
    "Ophiuchus": (255.0, -8.0, 14),
    "Orion": (81.7, 6.5, 10),
    "Pavo": (293.6, -66.3, 11),
    "Pegasus": (341.5, 21.1, 14),
    "Perseus": (50.8, 45.3, 9),
    "Phoenix": (13.6, -46.7, 7),
    "Pictor": (91.3, -56.6, 6),
    "Pisces": (8.4, 9.9, 14),
    "Piscis Austrinus": (336.8, -31.3, 7),
    "Puppis": (115.8, -31.1, 9),
    "Pyxis": (128.8, -34.1, 7),
    "Reticulum": (61.5, -62.1, 4),
    "Sagitta": (296.7, 18.4, 4),
    "Sagittarius": (284.8, -27.8, 12),
    "Scorpius": (251.3, -32.9, 14),
    "Sculptor": (358.9, -32.3, 8),
    "Scutum": (279.5, -9.0, 5),
    "Serpens": (270.4, -8.1, 14),
    "Sextans": (153.8, -3.0, 4),
    "Taurus": (63.6, 14.3, 13),
    "Telescopium": (275.6, -47.0, 4),
    "Triangulum": (30.7, 32.0, 4),
    "Triangulum Australe": (242.9, -67.8, 5),
    "Tucana": (349.2, -63.1, 7),
    "Ursa Major": (164.9, 53.1, 14),
    "Ursa Minor": (236.4, 79.7, 7),
    "Vela": (142.4, -49.0, 10),
    "Virgo": (198.4, -0.8, 14),
    "Volans": (123.1, -68.1, 5),
    "Vulpecula": (296.7, 25.2, 7),
}


# The places (J2000) of the variable stars, by their names in the GCVS, which every such event cites.
with (DATA / "variables.csv").open(encoding="utf-8", newline="") as _f:
    VARIABLES = {"GCVS, " + r["star"]: {"name": r["name"], "ra": float(r["ra"]), "dec": float(r["dec"]), "r": 2} for r in csv.DictReader(_f)}


def sky(e: dict) -> list[dict]:
    """Asterisms named in an event's record, in the order in which the text names them."""
    if e["type"] == "variable":
        return [dict(VARIABLES[s]) for x in e["source"].split(";") if (s := x.strip()) in VARIABLES]
    # People whose family name is also the name of a lodge are not places in the sky.
    text = re.sub(r"\b(?:Xu Xian|Xu Zonggan|Zhang Meng|Zhang Zhongshu|Zhang Duanyi|Fang Hui)\b", "", f"{e['title']} {e['detail']}")
    hits = []
    for name, (ra, dec, rad) in ASTERISMS.items():
        m = re.search(rf"(?<![\w-]){re.escape(name)}(?![\w-])", text)
        if m:
            hits.append((m.start(), {"name": name, "ra": ra, "dec": dec, "r": rad}))
    for name, (ra, dec, rad) in CONSTELLATIONS.items():
        # A constellation named as the Sun's place ("when the Sun was in Gemini") dates the
        # record, and says nothing of where the object was.
        m = next((m for m in re.finditer(rf"\b(?:in|into|near|of) {name}(?![\w-]|\s(?:Minor|Major|Borealis|Australis|Austrinus|Australe|Venatici|Berenices))", text)
                  if not re.search(r"\b[Ss]un (?:was |is |being )?$", text[max(0, m.start() - 12):m.start()])), None)
        if m and not any(h["name"] == name for _, h in hits):
            hits.append((m.start() + len(m.group()) - len(name), {"name": name, "ra": ra, "dec": dec, "r": rad}))
    return [h for _, h in sorted(hits, key=lambda h: h[0])]


# Links for the papers cited in data/remnants.json, by their short form.
REF_URLS = {x["short"]: x["url"] for r in json.loads((DATA / "remnants.json").read_text(encoding="utf-8")) for x in r["refs"]}


# Compiled once: there are more patterns than re's own cache holds.
CITATIONS += [  # light curves of the supernovae, 2026-12-23
    (r"Schaefer 1996", "https://ui.adsabs.harvard.edu/abs/1996ApJ...459..438S/abstract"),
    (r"Ruiz-Lapuente 2004", "https://ui.adsabs.harvard.edu/abs/2004ApJ...612..357R/abstract"),
    (r"Clark & Stephenson 1977", "https://ui.adsabs.harvard.edu/abs/1977hisu.book.....C/abstract"),
    (r"Daily National Intelligencer, 18 June 1866", "https://www.loc.gov/resource/sn83026172/1866-06-18/ed-1/?sp=2"),
    (r"Swift 1885", "https://ui.adsabs.harvard.edu/abs/1885AN....112..313S/abstract"),
    (r"Swift 1886", "https://ui.adsabs.harvard.edu/abs/1886AN....113..305S/abstract"),
    (r"Gautier 1885", "https://ui.adsabs.harvard.edu/abs/1885AN....111..241G/abstract"),
    (r"Barnard 1892", "https://ui.adsabs.harvard.edu/abs/1892AN....130Q...7B/abstract"),
    (r"Barnard 1895", "https://ui.adsabs.harvard.edu/abs/1895MNRAS..55..442B/abstract"),
    (r"Corwin 1980", "https://ui.adsabs.harvard.edu/abs/1980MNRAS.191....1C/abstract"),
    (r"de Vaucouleurs 1991", "https://ui.adsabs.harvard.edu/abs/1991Obs...111..122D/abstract"),
    (r"Shears 2015", "https://arxiv.org/abs/1405.7725"),
    (r"Beninga, Volledige chronyk.*", "https://archive.org/details/volledigechrony00benigoog"),
    (r"Hannoversche Chronik.*", "https://archive.org/details/hannoverschechr00jrgoog"),
    (r"our calculation \(JPL Horizons\)", "https://ssd.jpl.nasa.gov/horizons/"),
    (r"our calculation \(distance of IC 48\)", "https://ned.ipac.caltech.edu/byname?objname=IC+48"),
    (r"Winkler et al\. 2003", "https://arxiv.org/abs/astro-ph/0208415"),
    (r"Schaefer 2023b", "https://arxiv.org/abs/2301.04807"),
    (r"Stephenson & Green 2002", "https://doi.org/10.1093/acprof:oso/9780198507666.001.0001"),
    (r"Moriya et al\. 2014", "https://arxiv.org/abs/1407.4563"),
    (r"Campbell 1897", "https://ui.adsabs.harvard.edu/abs/1897ApJ.....5..233C/abstract"),
    (r"Hussey 1896a", "https://ui.adsabs.harvard.edu/abs/1896AJ.....16...85H/abstract"),
    (r"Hussey 1896b", "https://ui.adsabs.harvard.edu/abs/1896PASP....8..220H/abstract"),
    (r"Hussey 1898", "https://ui.adsabs.harvard.edu/abs/1898AJ.....19...31H/abstract"),
    (r"Cadonau & Leibundgut 1990", "https://ui.adsabs.harvard.edu/abs/1990A%26AS...82..145C/abstract"),
]
CITATIONS[:0] = [  # sources beyond the standard catalogs, 2026-12-24
    (r"our calculation \(return_spread\.py\)", "https://github.com/guillochon/guest-stars/blob/main/research/return_spread.py"),
    (r"Dai Nihon shiryo 3-10(,|$).*", "https://dl.ndl.go.jp/pid/3450558"),
    (r"Dai Nihon shiryo 3-11(,|$).*", "https://dl.ndl.go.jp/pid/3450559"),
    (r"Qinding Xu Wenxian tongkao 212", "https://zh.wikisource.org/wiki/欽定續文獻通考_(四庫全書本)/卷212"),
    (r"Annales Pegavienses", "https://www.dmgh.de/mgh_ss_16/index.htm#page/254/mode/1up"),
    (r"Matthew Paris, Chronica majora 5", "https://archive.org/details/matthiparisiensi05pari"),
    (r"Bartosek of Drahonice, Chronicle", "https://archive.org/details/fontesrerumbohe00goog"),
    (r"Seonjo sillok 37/5/6", "https://zh.wikisource.org/wiki/朝鮮王朝實錄/宣祖實錄/三十七年"),
    (r"Guevara-Murua et al\. 2014", "https://doi.org/10.5194/cp-10-1707-2014"),
    (r"Guillet et al\. 2020", "https://doi.org/10.1038/s41598-020-63339-3"),
    (r"Guillet et al\. 2023", "https://doi.org/10.1038/s41586-023-05751-z"),
    (r"our calculation \(strange_suns\.py\)", "https://github.com/guillochon/guest-stars/blob/main/research/strange_suns.py"),
    (r"Sigl & Toohey 2024\b.*", "https://doi.org/10.1594/PANGAEA.971971"),
    (r"Strom 2002\b.*", "https://doi.org/10.1051/0004-6361:20020496"),
    (r"Stephenson & Willis 2008\b.*", "https://doi.org/10.1111/j.1468-4004.2008.49334.x"),
    (r"Chen & Lü 2022\b.*", "https://doi.org/10.1177/00218286211070275"),
    (r"Britanniae natalis 1630\b.*", "https://archive.org/details/bim_early-english-books-1475-1640_britanni-natalis_oxford-university_1630"),
    (r"Christie 1883\b.*", "https://archive.org/details/stanzasondeatho00dryduoft"),
    (r"Lunn 2012\b.*", "https://scixplorer.org/abs/2012JAVSO..40..150L/abstract"),
    (r"our calculation \(strom_venus\.py\)", "https://github.com/guillochon/guest-stars/blob/main/research/strom_venus.py"),
    (r"Steele & Ganguli 2022\b.*", "https://doi.org/10.1002/asna.20220031"),
    (r"Failler 1981\b.*", "https://www.persee.fr/doc/rebyz_0766-5598_1981_num_39_1_2121"),
    (r"ADART -366A \(Oracc\)", "https://oracc.museum.upenn.edu/adsd/adart1/X103661"),
    (r"ADART -330A \(Oracc\)", "https://oracc.museum.upenn.edu/adsd/adart1/X103301"),
    (r"ADART -284 \(Oracc\)", "https://oracc.museum.upenn.edu/adsd/adart1/X102840"),
    (r"ADART -168A \(Oracc\)", "https://oracc.museum.upenn.edu/adsd/adart2/X201681"),
    (r"our calculation \(babylon_2022\.py\)", "https://github.com/guillochon/guest-stars/blob/main/research/babylon_2022.py"),
    (r"Meskens 2020\b.*", "https://doi.org/10.1177/0021828620943990"),
    (r"Zsoldos 2020\b.*", "https://doi.org/10.1177/0021828620912872"),
    (r"our calculation \(eclipse_1056\.py\)", "https://github.com/guillochon/guest-stars/blob/main/research/eclipse_1056.py"),
    (r"our calculation \(tcrb_schonfeld\.py\)", "https://github.com/guillochon/guest-stars/blob/main/research/tcrb_schonfeld.py"),
    (r"Fuso ryakki 29, p\. 278", "https://dl.ndl.go.jp/pid/3431168/1/145"),
    (r"Hyakurensho 4, in Koji ruien", "https://dl.ndl.go.jp/pid/897569/1/64"),
    (r"Ichidai yoki, p\. 320", "https://dl.ndl.go.jp/pid/3431168/1/330"),
    (r"Azuma kagami 26, in Koji ruien", "https://dl.ndl.go.jp/pid/897569/1/67"),
    (r"Liceti 1623, p\. 264", "https://archive.org/details/denovisastrisetc00lice/page/n317"),
    (r"Chiaramonti 1628, p\. 388", "https://archive.org/details/detribvsnovisste00chia/page/n403"),
    (r"Chiaramonti 1633, p\. 94", "https://archive.org/details/difesadiscipione00chia/page/n109"),
    (r"Froidmont 1627, p\. 143", "https://archive.org/details/libertifromondim00froi/page/n158"),
    (r"Bond 1848", "https://articles.adsabs.harvard.edu/pdf/1848MNRAS...9...18B"),
    (r"Hind, AN 27 \(1848\), col\. 366", "https://articles.adsabs.harvard.edu/pdf/1848AN.....27..365H"),
    (r"Schmidt 1872, AN 80", "https://articles.adsabs.harvard.edu/pdf/1872AN.....80...79H"),
    (r"Baxendell 1902", "https://articles.adsabs.harvard.edu/pdf/1902AJ.....22..127B"),
    (r"Schmidt, AN 89 \(1877\), col\. 159", "https://articles.adsabs.harvard.edu/pdf/1877AN.....89..151S"),
    (r"Pogson 1908", "https://articles.adsabs.harvard.edu/pdf/1908MmRAS..58....1P"),
    (r"Valentiner 1900", "https://archive.org/details/bub_gb_S6g2AQAAIAAJ/page/n82"),
    (r"Shodo kanmon, Gunsho ruiju 462, p\. 90[89]", "https://dl.ndl.go.jp/pid/1879557/1/459"),
    (r"Chuyuki, 1132", "https://dl.ndl.go.jp/pid/1229323/1/173"),
    (r"Shiryo soran 2, p\. 45", "https://dl.ndl.go.jp/pid/2989087/1/28"),
    (r"Yashi 13, p\. 148", "https://dl.ndl.go.jp/pid/1173149/1/81"),
    (r"our calculation \(moon_hides\.py\)", "https://github.com/guillochon/guest-stars/blob/main/research/moon_hides.py"),
    (r"Setsuyo kikan 42", "https://dl.ndl.go.jp/pid/3436496/1/130"),
    (r"Nihon saiishi 1893, p\. 9", "https://dl.ndl.go.jp/pid/770752/1/437"),
    (r"Dai Nihon shiryo 12-44, p\. 189", "https://dl.ndl.go.jp/pid/3450664/1/106"),
    (r"Dai Nihon shiryo 6-11, pp\. 212-215", "https://dl.ndl.go.jp/pid/782849/1/134"),
    (r"Ludolff, Allgemeine Schau-Bühne der Welt 3.*", "https://archive.org/details/10940641bsb/page/n260"),
    (r"Klagendes Teutschland \(1664\)", "https://archive.org/details/10628195bsb/page/n8"),
    (r"Großenhayner Stadtchronik \(1788\), p\. 81", "https://archive.org/details/00103097bsb/page/n126"),
    (r"Zhaoyuan xian xuzhi 1", "https://github.com/garychowcmu/daizhigev20/blob/master/%E5%8F%B2%E8%97%8F/%E5%9C%B0%E7%90%86/%E6%8B%9B%E8%BF%9C%E5%8E%BF%E7%BB%AD%E5%BF%97.txt"),
    (r"Ryff, Basler Chroniken 1, p\. 174", "https://archive.org/details/baslerchroniken03basegoog/page/n207"),
    (r"Moller, Theatrum Freibergense.*", "https://archive.org/details/bub_gb_Nfs-AAAAcAAJ/page/n347"),
    (r"Haffner, Schaw-Platz \(1666\), p\. 496", "https://archive.org/details/bub_gb_T9c-AAAAcAAJ/page/n523"),
    (r"Guggenbühl's chronicle, in Wolf 1857, p\. 314", "https://archive.org/details/vierteljahrsschr1218561857natu/page/n759"),
    (r"Copeland & Becker 1892", "https://archive.org/details/transactionsofro37189395r/page/n81"),
    (r"Vogel 1878, p\. 302", "https://archive.org/details/monatsberichtede1878knig/page/n339"),
    (r"Vogel 1878, p\. 304", "https://archive.org/details/monatsberichtede1878knig/page/n341"),
    (r"our calculation \(jupiter_moon\.py\)", "https://github.com/guillochon/guest-stars/blob/main/research/jupiter_moon.py"),
    (r"our calculation \(dunecht_1882\.py\)", "https://github.com/guillochon/guest-stars/blob/main/research/dunecht_1882.py"),
    (r"our calculation \(nova_aurigae_1892\.py\)", "https://github.com/guillochon/guest-stars/blob/main/research/nova_aurigae_1892.py"),
    (r"Copeland & Lohse 1882, p\. 114", "https://archive.org/details/copernicusintern02dubluoft/page/n131"),
    (r"Lohse 1887", "https://ui.adsabs.harvard.edu/abs/1887MNRAS..47..494L/abstract"),
    (r"Lohse 1877", "https://archive.org/details/monatsberichtede1877knig/page/n932"),
    (r"Vogel 1877b", "https://archive.org/details/monatsberichtede1877knig/page/n285"),
    (r"Schmidt 1877c", "https://ui.adsabs.harvard.edu/abs/1877AN.....91...61S/abstract"),
    (r"Schmidt 1877d", "https://ui.adsabs.harvard.edu/abs/1877AN.....91..169S/abstract"),
    (r"Schmidt 1878", "https://ui.adsabs.harvard.edu/abs/1878AN.....92....7S/abstract"),
    (r"Schmidt 1879", "https://ui.adsabs.harvard.edu/abs/1879AN.....94..123S/abstract"),
    (r"Schmidt 1880", "https://ui.adsabs.harvard.edu/abs/1880AN.....96..257S/abstract"),
    (r"Bruhns 1878", "https://ui.adsabs.harvard.edu/abs/1878AN.....91R.351B/abstract"),
    (r"Burnham 1892", "https://ui.adsabs.harvard.edu/abs/1892MNRAS..53...58B/abstract"),
    (r"Newall 1892", "https://ui.adsabs.harvard.edu/abs/1892MNRAS..52..509N/abstract"),
    (r"Schur 1895", "https://ui.adsabs.harvard.edu/abs/1895AN....138..109S/abstract"),
    (r"Giblet, Historie de' re Lusignani", "https://archive.org/details/bub_gb_WPrrKB87b3sC"),
    (r"Bizzarri, Persicarum rerum historia 11", "https://archive.org/details/hin-wel-all-00001894-001"),
    (r"Kreutz 1881", "https://adsabs.harvard.edu/full/1881AN....100..305K"),
    (r"Astronomische Nachrichten 131 \(1892\), col\. 312", "https://ui.adsabs.harvard.edu/abs/1892AN....131S.311./abstract"),
    (r"MNRAS 55, 164 \(1895\)", "https://ui.adsabs.harvard.edu/abs/1895MNRAS..55..164./abstract"),
    (r"Barnard 1895b", "https://ui.adsabs.harvard.edu/abs/1895AN....137..233B/abstract"),
    (r"Hind 1861", "https://ui.adsabs.harvard.edu/abs/1861MNRAS..21..231H/abstract"),
    (r"Kanmon nikki, 1437", "https://dl.ndl.go.jp/pid/2591341/1/25"),
    (r"Morosato ki, 1437", "https://dl.ndl.go.jp/pid/2560992/1/16"),
    (r"Ota Nanpo, Ichiwa ichigen", "https://dl.ndl.go.jp/pid/993339/1/179"),
    (r"Tsugaru hanso ryakki", "https://dl.ndl.go.jp/pid/781964/1/21"),
    (r"Ming shilu, Yingzong", "https://zh.wikisource.org/wiki/明實錄"),
    (r"Seungjeongwon ilgi, 1744, 10th month", "https://zh.wikisource.org/wiki/承政院日記/英祖/二十年/十月"),
    (r"Seungjeongwon ilgi, 1744, 7th month", "https://zh.wikisource.org/wiki/承政院日記/英祖/二十年/七月"),
    (r"our calculation \(korea_1604\.py\)", "https://github.com/guillochon/guest-stars/blob/main/research/korea_1604.py"),
    (r"Changsha fuzhi \(1747\) 37", "https://commons.wikimedia.org/wiki/File:Harvard_drs_50075192_長沙府志_v.22災祥_藝文.pdf"),
    (r"Zuiwei lu, treatise 1", "https://zh.wikisource.org/wiki/罪惟錄_(四部叢刊本)/志卷一"),
    (r"Seungjeongwon ilgi, 1681", "https://sjw.history.go.kr/id/SJW-D07030030-00200"),
    (r"Seo Hyeong-su, Myeonggo jeonjip 10", "https://db.itkc.or.kr/dir/item?itemId=MO#/dir/node?dataId=ITKC_MO_0582A_0110_010_0070"),
    (r"Yu Hui-chun, Miam ilgi 3", "https://dl.ndl.go.jp/pid/2240417/1/159"),
    (r"Seonjo sillok 37/i9/25", "https://sillok.history.go.kr/id/wna_13709125_001"),
    (r"Nicephorus Gregoras, Byzantine History \(Bonn ed\.\) 2, p\. 765", "https://archive.org/details/nicephorigregor02schogoog"),
    (r"our calculation \(korean_guest_stars\.py\)", "https://github.com/guillochon/guest-stars/blob/main/research/korean_guest_stars.py"),
    (r"our calculation \(halley_1066\.py\)", "https://github.com/guillochon/guest-stars/blob/main/research/halley_1066.py"),
    (r"our calculation \(comet_1702\.py\)", "https://github.com/guillochon/guest-stars/blob/main/research/comet_1702.py"),
    (r"Bustan al\-jami' \(12th c\.\)", "https://raw.githubusercontent.com/OpenITI/0600AH/master/data/0597CimadDinKatibIsfahani/0597CimadDinKatibIsfahani.BustanJamic/0597CimadDinKatibIsfahani.BustanJamic.Sham19Y0016550-ara1.mARkdown"),
    (r"Yu Hui-chun, Miam ilgi, 25 November 1572", "https://dl.ndl.go.jp/pid/2240417/1/158"),
    (r"Yu Hui-chun, Miam ilgi, 30 September 1576", "https://dl.ndl.go.jp/pid/2240413/1/162"),
    (r"Yu Hui-chun, Miam ilgi, 18 June 1569", "https://dl.ndl.go.jp/pid/2240418/1/12"),
    (r"Mukhtar Pasha, al-Tawfiqat al-ilhamiyya, p\. 223", "https://archive.org/details/KitabAlTawfiqatAlIlhamia/page/n250"),
    (r"Kartlis Tskhovreba \(Tbilisi 2014\), p\. 384", "https://archive.org/details/kartlis-tskhovreba-english-2014"),
    (r"Bianchini 1737, pp\. 21-26", "https://archive.org/details/francisciblanch00bian/page/n52"),
    (r"Chronijk van Hoorn, p\. 249", "https://archive.org/details/gri_33125010718365/page/n304"),
    (r"Xu Xian, Xu Xiangyang Xiyuan zaji", "https://zh.wikisource.org/wiki/%E5%BE%90%E8%A5%84%E9%99%BD%E8%A5%BF%E5%9C%92%E9%9B%9C%E8%A8%98"),
    (r"Liao Daonan, Diange cilin ji 16", "https://zh.wikisource.org/wiki/%E6%AE%BF%E9%96%A3%E8%A9%9E%E6%9E%97%E8%A8%98_(%E5%9B%9B%E5%BA%AB%E5%85%A8%E6%9B%B8%E6%9C%AC)/%E5%8D%B716"),
    (r"Rawd al-qirtas \(ed\. Tornberg 1843\), p\. 99", "https://archive.org/details/annalesregummaur01alibuoft/page/n414"),
    (r"Song huiyao, Ruiyi 1, leaf 10", "https://commons.wikimedia.org/wiki/File:CADAL01040808_%E5%AE%8B%E6%9C%83%E8%A6%81%E7%A8%BF%C2%B7%E7%AC%AC%E4%BA%94%E5%8D%81%E4%BA%8C%E5%86%8A.djvu"),
    (r"Zhu Xi, Hui'an ji 13", "https://zh.wikisource.org/wiki/%E6%99%A6%E8%8F%B4%E9%9B%86_(%E5%9B%9B%E5%BA%AB%E5%85%A8%E6%9B%B8%E6%9C%AC)/%E5%8D%B7013"),
    (r"Songshi quanwen 27", "https://zh.wikisource.org/wiki/%E5%AE%8B%E5%8F%B2%E5%85%A8%E6%96%87_(%E5%9B%9B%E5%BA%AB%E5%85%A8%E6%9B%B8%E6%9C%AC)/%E5%8D%B727%E4%B8%8A"),
    (r"Koji ruien, quoting Gyokuyo 3", "https://dl.ndl.go.jp/pid/1873317/1/80"),
    (r"Fuso ryakki 29", "https://dl.ndl.go.jp/pid/991096/1/418"),
    (r"Minamoto no Toshifusa, Suisaki, 28 August 1080", "https://dl.ndl.go.jp/pid/1918017/1/63"),
    (r"Ibn al-Qadi, Durrat al-hijal 3, p\. 280", "https://raw.githubusercontent.com/OpenITI/1025AH/master/data/1025IbnQadiMaknasi/1025IbnQadiMaknasi.DurratHijal/1025IbnQadiMaknasi.DurratHijal.Sham19Y0132965-ara1.completed"),
    (r"Bekli et al\. 2019", "https://doi.org/10.1017/s0957423918000103"),
    (r"Ye et al\. 2018", "https://arxiv.org/abs/1802.08904"),
    # known to us through Bekli et al. 2019, which quotes them in French
    (r"Jughrafiya wa-tarikh al-Andalus", "https://doi.org/10.1017/s0957423918000103"),
    (r"al-Zarkashi, Tarikh al-dawlatayn, p\. 297", "https://doi.org/10.1017/s0957423918000103"),
    (r"Ibn Hamadush, Lisan al-maqal, p\. 107", "https://doi.org/10.1017/s0957423918000103"),
    (r"as-Salati, Ma'alim al-istibsar", "https://doi.org/10.1017/s0957423918000103"),
    (r"Bielz 1862, p\. 155", "https://archive.org/details/verhandlung1315186264sieb"),
    (r"Chronicle of Susenyos \(Beta masaheft\)", "https://betamasaheft.eu/works/LIT3951ChronSusenyos"),
    (r"Iskandar Beg Munshi, Alam-ara-yi Abbasi \(tr\. Savory\) 2, p\. 1162", "https://archive.org/details/monshi-shah-abbas-english"),
    (r"Danske Magazin 2, p\. 204", "https://archive.org/details/danskemagazin01unkngoog/page/n610"),
    (r"Jengtung State Chronicle \(tr\. Mangrai 1981\), p\. 274", "https://doi.org/10.3998/mpub.19301"),
    (r"Argelander 1848", "https://ui.adsabs.harvard.edu/abs/1848AN.....28...33A/abstract"),
    (r"Schmidt 1866", "https://ui.adsabs.harvard.edu/abs/1866AN.....67...89S/abstract"),
    (r"Astronomische Nachrichten 129 \(1892\), cols\. 75-80", "https://ui.adsabs.harvard.edu/abs/1892AN....129...75C/abstract"),
    (r"our calculation \(long_star_1529\.py\)", "https://github.com/guillochon/guest-stars/blob/main/research/long_star_1529.py"),
    (r"our calculation \(venus_1607\.py\)", "https://github.com/guillochon/guest-stars/blob/main/research/venus_1607.py"),
    (r"our calculation \(mars_1578\.py\)", "https://github.com/guillochon/guest-stars/blob/main/research/mars_1578.py"),
    (r"our calculation \(nova_oph_1848\.py\)", "https://github.com/guillochon/guest-stars/blob/main/research/nova_oph_1848.py"),
    (r"al-Maqdisi, Tuhfat al-albab \(1668\)", "https://hdl.handle.net/2027/mdp.39015081446661"),
    (r"Kim An-guk, Mojae jip 6", "https://db.itkc.or.kr/dir/node?dataId=ITKC_MO_0108A_0080_010_0880"),
    (r"Kim Jong-jik, Jeompiljae jip 7", "https://db.itkc.or.kr/dir/node?dataId=ITKC_MO_0066A_0070_010_0360"),
    (r"Kwon Mun-hae, Choganjip 4", "https://db.itkc.or.kr/dir/node?dataId=ITKC_MO_0196A_0060_010_0010"),
    (r"Jo Ik, Gongsan ilgi, 4th month of 1604", "https://db.itkc.or.kr/dir/node?dataId=ITKC_MO_0734A_0110_010_0250"),
    (r"Seong Hae-eung, Songgeum gijeong", "https://db.itkc.or.kr/dir/node?dataId=ITKC_MO_0594A_0990_010_0010"),
    (r"Kim Man-yeong, Namgyo ilgi", "https://db.itkc.or.kr/dir/node?dataId=ITKC_MO_0889A_0160_010_0060"),
    (r"Jo Geun, Haksan manpil", "https://db.itkc.or.kr/dir/node?dataId=ITKC_MO_0908A_0080_010_0010"),
    (r"Yi An-nul, Dongak jip 12", "https://db.itkc.or.kr/dir/node?dataId=ITKC_MO_0300A_0130_010_1000"),
    (r"Yi Se-gu, Yangwa jip 1", "https://db.itkc.or.kr/dir/node?dataId=ITKC_MO_0935A_0010_010_1650"),
    (r"Kim Seong-gu, Namcheonnok", "https://db.itkc.or.kr/dir/node?dataId=ITKC_MO_0923A_0070_000_0010"),
    (r"Choe Heung-won, Baekburam jip 11", "https://db.itkc.or.kr/dir/node?dataId=ITKC_MO_0523A_0110_010_0040"),
    (r"Baek Gyeong-hae, Changsang ilgi", "https://db.itkc.or.kr/dir/node?dataId=ITKC_MO_1152A_0040_020_0020"),
    (r"Jeong Yak-yong, Letter to a brother, winter 1811", "https://db.itkc.or.kr/dir/node?dataId=ITKC_MO_0597A_0200_010_0240"),
    (r"Stephenson 2010", "https://doi.org/10.1111/j.1468-4004.2010.51527.x"),
    (r"Chronicle of Saint-Maixent", "https://archive.org/details/RecueilDesHistoriensDesGaules71749/page/n375"),
    (r"William of Malmesbury, Gesta regum 2\.225", "https://archive.org/details/stubdegestisregumanglorum1/page/n433"),
    (r"Tebbutt 1892", "https://adsabs.harvard.edu/full/1892MNRAS..53...70T"),
    (r"Krueger 1892", "https://articles.adsabs.harvard.edu/pdf/1892AN....129S..59C"),
    (r"Courbebaisse 1866", "https://archive.org/details/ComptesRendusAcademieDesSciences0062/page/n1114"),
    (r"Henry 1928, p\. \d+", "https://babel.hathitrust.org/cgi/pt?id=mdp.39015011368456&seq=11"),
    (r"Brosset, Histoire de la Géorgie 1 \(1849\), p\. 332", "https://www.digitale-sammlungen.de/en/view/bsb10359540?page=342"),
    (r"Brosset, Histoire de la Géorgie 2 \(1856\), pp\. 35, 359, 389", "https://www.digitale-sammlungen.de/en/view/bsb10359541?page=43"),
    (r"Brosset, Histoire de la Géorgie 2 \(1857\), pp\. 80-81", "https://www.digitale-sammlungen.de/en/view/bsb10359542?page=90"),
    (r"Brosset, Histoire de la Géorgie 2 \(1857\), p\. 289", "https://www.digitale-sammlungen.de/en/view/bsb10359542?page=299"),
    (r"Brosset, Histoire de la Géorgie 2 \(1857\), p\. 54", "https://www.digitale-sammlungen.de/en/view/bsb10359542?page=64"),
    (r"Brosset, Histoire de la Géorgie 2 \(1857\), p\. 241", "https://www.digitale-sammlungen.de/en/view/bsb10359542?page=251"),
    (r"Brosset, Histoire de la Géorgie 2 \(1857\), p\. 304", "https://www.digitale-sammlungen.de/en/view/bsb10359542?page=314"),
    (r"Brosset, Histoire de la Géorgie 2 \(1857\), p\. 320", "https://www.digitale-sammlungen.de/en/view/bsb10359542?page=330"),
    (r"Hind 1866", "https://adsabs.harvard.edu/full/1866AReg....4..164C"),
    (r"MNRAS 26, 292 \(1866\)", "https://adsabs.harvard.edu/full/1866MNRAS..26..292S"),
    (r"Dawes 1866", "https://adsabs.harvard.edu/full/1866AReg....4..164D"),
    (r"Quetelet 1866", "https://adsabs.harvard.edu/full/1866AN.....67...31Q"),
    (r"Chambers 1866", "https://adsabs.harvard.edu/full/1866AReg....4..164C"),
    (r"Weiss 1866", "https://adsabs.harvard.edu/full/1866AN.....67...89W"),
    (r"Behrmann 1866", "https://adsabs.harvard.edu/full/1866AN.....67..301B"),
    (r"Peters 1866", "https://adsabs.harvard.edu/full/1866AN.....67..203S"),
    (r"Weiss 1876", "https://adsabs.harvard.edu/full/1876AN.....89...13B"),
    (r"MNRAS 37, 200 \(1877\)", "https://adsabs.harvard.edu/full/1877MNRAS..37..200."),
    (r"Vogel 1877", "https://adsabs.harvard.edu/full/1877AN.....89...37V"),
    (r"Holetschek 1877", "https://adsabs.harvard.edu/full/1877AN.....89...61H"),
    (r"Copeland 1877", "https://adsabs.harvard.edu/full/1877AN.....89...61C"),
    (r"Copeland 1877b", "https://adsabs.harvard.edu/full/1877AN.....89...79C"),
    (r"Schmidt 1877b", "https://adsabs.harvard.edu/full/1877AN.....89..159S"),
    (r"Copeland 1877c", "https://adsabs.harvard.edu/full/1877AN.....90..351C"),
    (r"Holetschek 1878", "https://adsabs.harvard.edu/full/1878AN.....92...77H"),
    (r"Backhouse 1880", "https://adsabs.harvard.edu/full/1880AReg...18...47B"),
    (r"Wolf 1892", "https://adsabs.harvard.edu/full/1892AN....129...75C"),
    (r"Copeland 1892", "https://adsabs.harvard.edu/full/1892AN....129...75C"),
    (r"PASP 4, 230 \(1892\)", "https://doi.org/10.1086/120507"),
    (r"Lohse 1892", "https://adsabs.harvard.edu/full/1892MNRAS..52..508L"),
    (r"Schwarzschild 1892", "https://adsabs.harvard.edu/full/1892AN....129..399S"),
    (r"Lindemann 1892", "https://adsabs.harvard.edu/full/1892AN....129..363V"),
    (r"Baxendell 1892", "https://adsabs.harvard.edu/full/1892JBAA....2..280B"),
    (r"Espin 1892", "https://adsabs.harvard.edu/full/1892JBAA....2..328E"),
    (r"Espin 1892b", "https://adsabs.harvard.edu/full/1892AN....130..237."),
    (r"Archenhold 1892", "https://adsabs.harvard.edu/full/1892AN....129...75C"),
    (r"Plassmann 1892", "https://adsabs.harvard.edu/full/1892AN....129..107H"),
    (r"Müller 1892", "https://adsabs.harvard.edu/full/1892AN....129..175M"),
    (r"Deichmüller 1892", "https://adsabs.harvard.edu/full/1892AN....129...93V"),
    (r"Ceraski 1892", "https://adsabs.harvard.edu/full/1892AN....130..233C"),
    (r"Luther 1892", "https://adsabs.harvard.edu/full/1892AN....131..143L"),
    (r"Yendell 1892", "https://adsabs.harvard.edu/full/1892AJ.....12...63Y"),
    (r"Stone 1892", "https://adsabs.harvard.edu/full/1892MNRAS..52..430S"),
    (r"Stone 1893", "https://adsabs.harvard.edu/full/1893MNRAS..53..126S"),
    (r"Christie 1892", "https://adsabs.harvard.edu/full/1892MNRAS..53...27C"),
    (r"Young 1892", "https://archive.org/details/sim_astronomy-and-astro-physics_1892-04_11_4/page/n40"),
    (r"Rayet 1892", "https://archive.org/details/sim_astronomy-and-astro-physics_1892-04_11_4/page/n40"),
    (r"Holetschek 1892", "https://adsabs.harvard.edu/full/1892AN....130..437."),
    (r"Küstner 1892", "https://adsabs.harvard.edu/full/1892AN....130..237."),
    (r"Ristenpart 1892", "https://adsabs.harvard.edu/full/1892AN....130R.343."),
    (r"Renz 1892", "https://adsabs.harvard.edu/full/1892AN....130..423R"),
    (r"Möller 1892", "https://adsabs.harvard.edu/full/1892AN....131...27."),
    (r"Barnard 1893", "https://adsabs.harvard.edu/full/1893AN....131..377B"),
    (r"Diário de Pernambuco, 1849 no\. 72", "https://archive.org/details/DiarioDePernambuco_PE_1849_00072/page/n0"),
    (r"Diário de Pernambuco, 1846 no\. 287", "https://archive.org/details/DiarioDePernambuco_PE_1846_00287/page/n0"),
    (r"Yeonsangun ilgi 12/7", "https://ko.wikisource.org/wiki/조선왕조실록/연산군일기/12년"),
    (r"Gwanghaegun ilgi \(draft\), accession year 4/4", "https://zh.wikisource.org/wiki/朝鮮王朝實錄/光海君日記_(中草本)/卽位年"),
    (r"Vaquero & Vázquez 2009\b.*", "https://doi.org/10.1007/978-0-387-92790-9"),
    (r"Lee et al\. 2004", "https://doi.org/10.1007/s11207-005-5199-8"),
    (r"Galileo, Istoria e dimostrazioni \(1613\), p\. \d+", "https://archive.org/details/istoriaedimostra00gali"),
    (r"Vaquero 2004", "https://doi.org/10.1007/s11207-004-1041-y"),
    (r"Greenwood 1731", "https://doi.org/10.1098/rstl.1731.0011"),
    (r"Lewis 1731", "https://doi.org/10.1098/rstl.1731.0012"),
    (r"Aragonès & Ordaz 2010|Rosell 1764", "https://museucienciesjournals.cat/en/tmgb/issue/17-2010-tmgb/auroras-boreales-observadas-en-la-peninsula-iberica-baleares-y-canarias-durante-el-siglo-xviii"),
    (r"Kilgour 1938", "https://doi.org/10.1086/347447"),
    (r"Mairan 1754, pp?\. [\d-]+", "https://archive.org/details/b30410952"),
    (r"Hoyt & Schatten 1992", "https://doi.org/10.1086/170879"),
    (r"Maunder & Maunder 1908, pp?\. [\d-]+", "https://archive.org/details/heavenstheirstor00maunuoft"),
    (r"Hill 1870", "https://doi.org/10.1093/mnras/30.8.207"),
    (r"Dawson 1888", "https://doi.org/10.1086/101019"),
    (r"Gwanghaegun ilgi 10/\d+", "https://ko.wikisource.org/wiki/조선왕조실록/광해군일기태백산본/10년"),
    (r"Chuyuki, 1090", "https://dl.ndl.go.jp/pid/1917940/1/26"),
    (r"Ichidai yoki", "https://dl.ndl.go.jp/pid/3431168/1/289"),
    (r"Azuma kagami 9", "https://dl.ndl.go.jp/pid/991111/1/173"),
    (r"Azuma kagami 33", "https://dl.ndl.go.jp/pid/991112/1/84"),
    (r"Hojo kudaiki", "https://dl.ndl.go.jp/pid/3431172/1/34"),
    (r"Moromoriki, 1345", "https://dl.ndl.go.jp/pid/1287934/1/7"),
    (r"Nochikagami", "https://dl.ndl.go.jp/pid/991113/1/428"),
    (r"Hosokawa ryoke ki", "https://dl.ndl.go.jp/pid/1879780/1/318"),
    (r"Nihon saiishi 1893", "https://dl.ndl.go.jp/pid/770752/1/437"),
    (r"Zokushi gusho, 1771", "https://dl.ndl.go.jp/pid/991110/1/374"),
    (r"Kyuyo 20", "https://zh.wikisource.org/wiki/%E7%90%83%E9%99%BD%E8%A8%98%E4%BA%8B/%E5%8D%B7%E4%B9%8B%E4%BA%8C%E5%8D%81"),
    (r"Kyuyo 21", "https://zh.wikisource.org/wiki/%E7%90%83%E9%99%BD%E8%A8%98%E4%BA%8B/%E5%8D%B7%E4%B9%8B%E4%BA%8C%E5%8D%81%E4%B8%80"),
    (r"Kyuyo 24", "https://zh.wikisource.org/wiki/%E7%90%83%E9%99%BD%E8%A8%98%E4%BA%8B/%E5%8D%B7%E4%B9%8B%E4%BA%8C%E5%8D%81%E5%9B%9B"),
    (r"our calculation \(vietnam_comets\.py\)", "https://github.com/guillochon/guest-stars/blob/main/research/vietnam_comets.py"),
    (r"our calculation \(moon_meetings\.py\)", "https://github.com/guillochon/guest-stars/blob/main/research/moon_meetings.py"),
    (r"Kham dinh Viet su thong giam cuong muc 32", "https://zh.wikisource.org/wiki/%E6%AC%BD%E5%AE%9A%E8%B6%8A%E5%8F%B2%E9%80%9A%E9%91%91%E7%B6%B1%E7%9B%AE/%E6%AD%A3%E7%B7%A8/%E5%8D%B7%E4%B9%8B%E4%B8%89%E5%8D%81%E4%BA%8C"),
    (r"Kham dinh Viet su thong giam cuong muc 34", "https://zh.wikisource.org/wiki/%E6%AC%BD%E5%AE%9A%E8%B6%8A%E5%8F%B2%E9%80%9A%E9%91%91%E7%B6%B1%E7%9B%AE/%E6%AD%A3%E7%B7%A8/%E5%8D%B7%E4%B9%8B%E4%B8%89%E5%8D%81%E5%9B%9B"),
    (r"Kham dinh Viet su thong giam cuong muc 39", "https://zh.wikisource.org/wiki/%E6%AC%BD%E5%AE%9A%E8%B6%8A%E5%8F%B2%E9%80%9A%E9%91%91%E7%B6%B1%E7%9B%AE/%E6%AD%A3%E7%B7%A8/%E5%8D%B7%E4%B9%8B%E4%B8%89%E5%8D%81%E4%B9%9D"),
    (r"Dai Nam thuc luc, fourth series 24", "https://zh.wikisource.org/wiki/%E5%A4%A7%E5%8D%97%E5%AF%94%E9%8C%84/%E5%A4%A7%E5%8D%97%E5%AF%94%E9%8C%84%E6%AD%A3%E7%B7%A8%E7%AC%AC%E5%9B%9B%E7%B4%80/%E5%8D%B724"),
    (r"Dai Nam thuc luc, fourth series 65", "https://zh.wikisource.org/wiki/%E5%A4%A7%E5%8D%97%E5%AF%94%E9%8C%84/%E5%A4%A7%E5%8D%97%E5%AF%94%E9%8C%84%E6%AD%A3%E7%B7%A8%E7%AC%AC%E5%9B%9B%E7%B4%80/%E5%8D%B765"),
    (r"Dai Nam thuc luc, fourth series 68", "https://zh.wikisource.org/wiki/%E5%A4%A7%E5%8D%97%E5%AF%94%E9%8C%84/%E5%A4%A7%E5%8D%97%E5%AF%94%E9%8C%84%E6%AD%A3%E7%B7%A8%E7%AC%AC%E5%9B%9B%E7%B4%80/%E5%8D%B768"),
    (r"Dai Nam thuc luc, fifth series 2", "https://zh.wikisource.org/wiki/%E5%A4%A7%E5%8D%97%E5%AF%94%E9%8C%84/%E5%A4%A7%E5%8D%97%E5%AF%94%E9%8C%84%E6%AD%A3%E7%B7%A8%E7%AC%AC%E4%BA%94%E7%B4%80/%E5%8D%B72"),
    (r"Dai Nam thuc luc, sixth series 2", "https://zh.wikisource.org/wiki/%E5%A4%A7%E5%8D%97%E5%AF%94%E9%8C%84/%E5%A4%A7%E5%8D%97%E5%AF%94%E9%8C%84%E6%AD%A3%E7%B7%A8%E7%AC%AC%E5%85%AD%E7%B4%80/%E5%8D%B702"),
    (r"Dai Nam thuc luc, sixth series 7", "https://zh.wikisource.org/wiki/%E5%A4%A7%E5%8D%97%E5%AF%94%E9%8C%84/%E5%A4%A7%E5%8D%97%E5%AF%94%E9%8C%84%E6%AD%A3%E7%B7%A8%E7%AC%AC%E5%85%AD%E7%B4%80/%E5%8D%B707"),
    (r"Dai Nam thuc luc tien bien 9", "https://lib.nomfoundation.org/collection/1/volume/181/page/71"),
    (r"Dai Nam thuc luc tien bien 11", "https://lib.nomfoundation.org/collection/1/volume/182/page/43"),
    (r"Yi I, Maneon bongsa", "https://db.itkc.or.kr/dir/node?dataId=ITKC_MO_0201A_0060_010_0070"),
    (r"Yi I, Seokdam ilgi", "https://db.itkc.or.kr/dir/node?dataId=ITKC_GO_1324A_0010_000_0090"),
    (r"Eiroku nikki of Tsugaru", "https://dl.ndl.go.jp/pid/2532530/1/8"),
    (r"Eiroku nikki of Tsugaru, frame 15", "https://dl.ndl.go.jp/pid/2532530/1/15"),
    (r"Aizu kyuji zakko 7", "https://dl.ndl.go.jp/pid/926592/1/23"),
    (r"Myohoji ki, 1471", "https://dl.ndl.go.jp/pid/1240918/1/11"),
    (r"Neubauer, Mediaeval Jewish Chronicles 2, p\. 246", "https://archive.org/details/mediaevaljewishc02neub/page/n249"),
    (r"Elias of Nisibis, tr\. Delaporte, p\. 131", "https://archive.org/details/lachronographied0000bars/page/n160"),
    (r"Elias of Nisibis, tr\. Delaporte", "https://archive.org/details/lachronographied0000bars"),
    (r"Kirakos of Gandzak, History \(tr\. Bedrosian\)", "https://www.attalus.org/armenian/kgtoc.html"),
    (r"our calculation \(calendar_checks\.py\)", "https://github.com/guillochon/guest-stars/blob/main/research/calendar_checks.py"),
    (r"Dongsa gangmok 4", "https://db.itkc.or.kr/dir/node?dataId=ITKC_GO_1366A_0120_000_0140"),
    (r"Yeollyeosil gisul, supplement 15", "https://db.itkc.or.kr/dir/node?dataId=ITKC_GO_1300A_0540_010_0060"),
    (r"Shiryo soran 7", "https://dl.ndl.go.jp/pid/2989093/1/143"),
    (r"Honcho kosoden 52", "https://dl.ndl.go.jp/pid/1089692/1/20"),
    (r"Gonki, 1006", "https://dl.ndl.go.jp/pid/1207143/1/42"),
    (r"Kocho shoshi 1", "https://dl.ndl.go.jp/pid/772406/1/17"),
    (r"Heikoki, 1242", "https://dl.ndl.go.jp/pid/1236603/1/90"),
    (r"Heikoki, 1245", "https://dl.ndl.go.jp/pid/1207138/1/45"),
    (r"Zokushi gusho, vol\. 3, frame 142", "https://dl.ndl.go.jp/pid/991110/1/142"),
    (r"Zokushi gusho, vol\. 2, frame 47", "https://dl.ndl.go.jp/pid/991109/1/47"),
    (r"Ming Xizong shilu 9", "https://zh.wikisource.org/wiki/大明熹宗悊皇帝實錄/卷009"),
    (r"Ming Wuzong shilu 195", "https://github.com/garychowcmu/daizhigev20/blob/master/史藏/别史/明实录武宗实录.txt"),
    (r"Shenbao, 3 July 1881", "https://zh.wikisource.org/wiki/申報/1881/07/03"),
    (r"Shenbao, 9 July 1881", "https://zh.wikisource.org/wiki/申報/1881/07/09"),
    (r"Shenbao, 13 October 1882", "https://zh.wikisource.org/wiki/申報/1882/10/13"),
    (r"Qing Dezong shilu", "https://github.com/garychowcmu/daizhigev20/blob/master/史藏/别史/清实录光绪朝实录.txt"),
    (r"Qing Muzong shilu", "https://github.com/garychowcmu/daizhigev20/blob/master/史藏/别史/清实录同治朝实录.txt"),
    (r"Zeng Jize, diary, 1881", "https://zh.wikisource.org/wiki/出使英法俄國日記/04"),
    (r"Yun Yuding, Chengzhai riji", "https://github.com/garychowcmu/daizhigev20/blob/master/史藏/志存记录/澄斋日记.txt"),
    (r"Xue Fucheng, Yong'an biji 2", "https://archive.org/details/02097134.cn/page/n33"),
    (r"Ye Mengzhu, Yueshi bian", "https://zh.wikisource.org/wiki/閱世編"),
    (r"Hajji Khalifa, Cronologia historica \(tr\. Carli 1697\)", "https://archive.org/details/bub_gb_yfu00hhNOr0C"),
    (r"Oruç Beg, Tarih", "https://archive.org/details/uc-osmanli-tarihi-huseyin-nihal-atsiz"),
    (r"Aşıkpaşazade, Tarih", "https://archive.org/details/asik-pasazade-osmanogullari-tarihi_202408"),
    (r"Neşri, Cihan-nüma", "https://archive.org/details/Kitb-Cihan-NmNerTarihiII.Cilt-MehmedNer"),
    (r"our calculation \(m33_1851\.py\)", "https://github.com/guillochon/guest-stars/blob/main/research/m33_1851.py"),
    (r"our calculation \(shenbao_comets\.py\)", "https://github.com/guillochon/guest-stars/blob/main/research/shenbao_comets.py"),
    (r"Harvard Annals 84, no\. 5", "https://adsabs.harvard.edu/full/1933AnHar..84..121S"),
    (r"PASP 4, 225 \(1892\)", "https://doi.org/10.1086/120507"),
    (r"Whitney 1892", "https://archive.org/details/sim_astronomy-and-astro-physics_1892-06_11_6"),
    (r"Pickering 1892", "https://archive.org/details/sim_astronomy-and-astro-physics_1892-10_11_8"),
    (r"Gould 1866", "https://doi.org/10.2475/ajs.s2-42.124.80"),
    (r"Auwers 1886", "https://articles.adsabs.harvard.edu/pdf/1886AN....114...47A"),
    (r"Luther 1860", "https://ui.adsabs.harvard.edu/abs/1860AN.....53..293L/abstract"),
    (r"Pogson 1860", "https://articles.adsabs.harvard.edu/pdf/1860MNRAS..21...32P"),
    (r"MNRAS 8, 192 \(1848\)", "https://articles.adsabs.harvard.edu/pdf/1848MNRAS...8..192."),
    (r"Phil\. Trans\. 151 \(1861\), p\. 711", "https://archive.org/details/philtrans05960159"),
    (r"Harvard Annals 35 \(1894\), p\. 184", "https://archive.org/details/11482356bsb/page/n191"),
    (r"Phil\. Trans\. 6 \(1671\), 2198", "https://archive.org/details/jstor-101081"),
    (r"Tamon-in diary, 1550", "https://dl.ndl.go.jp/pid/1212359/1/200"),
    (r"Tamon-in diary, February 1572", "https://dl.ndl.go.jp/pid/1207457/1/144"),
    (r"Tamon-in diary, 1578", "https://dl.ndl.go.jp/pid/1207471/1/14"),
    (r"Tamon-in diary, 1580", "https://dl.ndl.go.jp/pid/1207471/1/72"),
    (r"Tamon-in diary, 1585", "https://dl.ndl.go.jp/pid/1207471/1/227"),
    (r"Tamon-in diary, 1586", "https://dl.ndl.go.jp/pid/1207483/1/31"),
    (r"Tamon-in diary, 1593", "https://dl.ndl.go.jp/pid/1207483/1/208"),
    (r"Nanroshi, 1700", "https://dl.ndl.go.jp/pid/2553531/1/105"),
    (r"Nanroshi, 1756", "https://dl.ndl.go.jp/pid/2553497/1/41"),
    (r"Dai Nihon shiryo 12-35", "https://dl.ndl.go.jp/pid/3450655/1/89"),
    (r"Shiryo soran 16", "https://dl.ndl.go.jp/pid/2994260/1/27"),
    (r"Mansai jugo nikki, 1421", "https://dl.ndl.go.jp/pid/1287526/1/17"),
    (r"Koyo gunkan 8", "https://dl.ndl.go.jp/pid/899828/1/25"),
    (r"Todaiki, 1577", "https://dl.ndl.go.jp/pid/1912983/1/22"),
    (r"Keicho nikkenroku, 1604", "https://dl.ndl.go.jp/pid/1041785/1/71"),
    (r"Ming Shenzong shilu 8", "https://archive.org/details/nlc-892-cbm0195-367368/page/n152"),
    (r"Ming Shenzong shilu 234", "https://archive.org/details/nlc-892-cbm0195-367387/page/n35"),
    (r"Ming Shenzong shilu 400", "https://archive.org/details/nlc-892-cbm0195-367401/page/n57"),
    (r"Ming Shenzong shilu 404", "https://archive.org/details/nlc-892-cbm0195-367401/page/n78"),
    (r"Ming Shenzong shilu 412", "https://archive.org/details/nlc-892-cbm0195-367402/page/n85"),
    (r"Wenying, Yuhu qinghua", "https://zh.wikisource.org/wiki/%E7%8E%89%E5%A3%BA%E6%B8%85%E8%A9%B1"),
    (r"Lü Tao, Jingde ji 14", "https://zh.wikisource.org/wiki/%E6%B5%84%E5%BE%B3%E9%9B%86_%28%E5%9B%9B%E5%BA%AB%E5%85%A8%E6%9B%B8%E6%9C%AC%29/%E5%8D%B714"),
    (r"Yin Zhu, Henan ji 12", "https://zh.wikisource.org/wiki/%E6%B2%B3%E5%8D%97%E9%9B%86_%28%E5%9B%9B%E5%BA%AB%E5%85%A8%E6%9B%B8%E6%9C%AC%29/%E5%8D%B712"),
    (r"Xu zizhi tongjian changbian 72", "https://zh.wikisource.org/wiki/%E7%BA%8C%E8%B3%87%E6%B2%BB%E9%80%9A%E9%91%91%E9%95%B7%E7%B7%A8/%E5%8D%B7072"),
    (r"Yahya of Antioch \(Patrologia Orientalis 23\), p\. 475", "https://archive.org/details/HistoireDeYahyaDAntioche1Et2/page/n264"),
    (r"Severus, History of the Patriarchs \(Patrologia Orientalis 10\), pp\. 517-518", "https://archive.org/details/20221026_20221026_1520"),
    (r"Kapteyn 1896", "https://ui.adsabs.harvard.edu/abs/1896AN....142...75K/abstract"),
    (r"Innes 1903", "https://archive.org/details/gill-1903-annals-of-the-cape-observatory-volume-9"),
    (r"Morel 2006", "https://ui.adsabs.harvard.edu/abs/2006OEJV...29....1M/abstract"),
    (r"Kepler, De stella nova \(1606\), pp\. 2-3", "https://www.digitale-sammlungen.de/en/view/bsb10873675?page=18"),
    (r"Carteggio inedito di Ticone Brahe \(ed\. Favaro 1886\), p\. 284", "https://archive.org/details/carteggioinedito00favauoft/page/284"),
    (r"Galileo, Opere 10, p\. 136", "https://archive.org/details/agh6462.0010.001.umich.edu/page/136"),
    (r"van Heeck, De nova stella disputatio \(1605\)", "https://archive.org/details/bub_gb_nATMY_iPX6UC/page/n6"),
    (r"Katsurai Soan hikki \(Nanroshi 109-110\)", "https://dl.ndl.go.jp/pid/2553566/1/43"),
    (r"Hayashi Gahō, Kokushikan nichiroku, 1664", "https://dl.ndl.go.jp/pid/2579669/1/29"),
    (r"Hayashi Gahō, Kokushikan nichiroku, 1665", "https://dl.ndl.go.jp/pid/2579670/1/33"),
    (r"Hayashi Gahō, Kokushikan nichiroku, 1669", "https://dl.ndl.go.jp/pid/2579683/1/45"),
    (r"Kinri gosho goyo nikki 40", "https://dl.ndl.go.jp/pid/2592673/1/28"),
    (r"Kinri gosho goyo nikki 138", "https://dl.ndl.go.jp/pid/2592769/1/17"),
    (r"Kinri gosho goyo nikki 145", "https://dl.ndl.go.jp/pid/2592776/1/154"),
    (r"Nanryo nenroku, 1853", "https://dl.ndl.go.jp/pid/2577030/1/15"),
    (r"Nanryo nenroku, 1860", "https://dl.ndl.go.jp/pid/2577048/1/78"),
    (r"Nanryo nenroku, 1861", "https://dl.ndl.go.jp/pid/2577052/1/5"),
    (r"Nanryo nenroku, 1862", "https://dl.ndl.go.jp/pid/2577055/1/116"),
    (r"Nanryo nenroku, 1867", "https://dl.ndl.go.jp/pid/2577075/1/55"),
    (r"Katsuragawa Jizo ki", "https://dl.ndl.go.jp/pid/2533039/1/39"),
    (r"Kokushi 35 \(Takamatsu\)", "https://dl.ndl.go.jp/pid/2562249/1/33"),
    (r"Kanmon nikki, 1421", "https://dl.ndl.go.jp/pid/2591319/1/38"),
    (r"Kanmon nikki, 1423", "https://dl.ndl.go.jp/pid/2591321/1/31"),
    (r"Kanmon nikki, 1431", "https://dl.ndl.go.jp/pid/2591326/1/22"),
    (r"Kanmon nikki, 1433", "https://dl.ndl.go.jp/pid/2591329/1/29"),
    (r"Kanmon nikki, 1436", "https://dl.ndl.go.jp/pid/2591340/1/8"),
    (r"Kanmon nikki, 1438", "https://dl.ndl.go.jp/pid/2591343/1/16"),
    (r"Kanmon nikki, 1441", "https://dl.ndl.go.jp/pid/2591348/1/16"),
    (r"Kanmon nikki, 1443", "https://dl.ndl.go.jp/pid/2591350/1/4"),
    (r"Mitchell 1848, pp?\. [\d-]+", "https://archive.org/details/journalanexpedi00mitcgoog"),
    (r"Campbell 1895", "https://ui.adsabs.harvard.edu/abs/1895AJ.....15Q.100C/abstract"),
    (r"Campbell 1899", "https://ui.adsabs.harvard.edu/abs/1899ApJ.....9..308C/abstract"),
    (r"Hartwig 1899", "https://ui.adsabs.harvard.edu/abs/1899AN....149...29H/abstract"),
    (r"Deichmüller 1900", "https://ui.adsabs.harvard.edu/abs/1900AN....153..281D/abstract"),
    (r"Thome 1896", "https://ui.adsabs.harvard.edu/abs/1896AJ.....16..106T/abstract"),
    (r"Plummer 1870", "https://doi.org/10.1093/mnras/30.6.156"),
    (r"al-Maqdisi, summary of the Tuhfa \(1681\)", "https://wellcomecollection.org/works/su7jva58"),
    (r"Müneccimbaşı, Camiü'd-düvel", "https://archive.org/details/Camiud-DuvelOsmanlnTarihi1299-1481-MuneccimbasmAhmedB.Lutfullah"),
    (r"Iskandar Beg Munshi, Alam-ara-yi Abbasi \(tr\. Savory\) 1, pp\. [\d-]+", "https://archive.org/details/in.ernet.dli.2015.38521"),
    (r"Qi Biaojia, Jiayi rili", "https://zh.wikipedia.org/wiki/祁彪佳"),
    (r"Oprechte Haerlemsche Courant, 3 November 1676", "https://resolver.kb.nl/resolve?urn=ddd:010927144:mpeg21:a0003"),
    (r"Ming Shenzong shilu 6", "https://archive.org/details/nlc-892-cbm0195-367368/page/n116"),
    (r"Maurolico, Super nova stella \(1572\)", "http://www.maurolico.unipi.it/Maurolico/opera.html?path=11.B.6.1"),
    (r"Muñoz, Libro del nuevo cometa \(1573\)", "https://gredos.usal.es/handle/10366/83106"),
    (r"Gemma, De naturae divinis characterismis 2 \(1575\)", "https://archive.org/details/gri_c00033125010714448/page/n366"),
    (r"Tycho Brahe, Progymnasmata, pp?\. [\d, ]+", "https://archive.org/details/bub_gb_CVOItHLenPEC"),
    (r"Walker 1923", "https://adsabs.harvard.edu/full/1933AnHar..84..189W"),
    (r"Kövesligethy 1889", "https://real-eod.mtak.hu/2236/"),
    (r"Injo sillok 46", "https://zh.wikisource.org/wiki/%E6%9C%9D%E9%AE%AE%E7%8E%8B%E6%9C%9D%E5%AF%A6%E9%8C%84/%E4%BB%81%E7%A5%96%E5%AF%A6%E9%8C%84/%E4%BA%8C%E5%8D%81%E4%B8%89%E5%B9%B4"),
    (r"Sukjong sillok, 1705", "https://zh.wikisource.org/wiki/%E6%9C%9D%E9%AE%AE%E7%8E%8B%E6%9C%9D%E5%AF%A6%E9%8C%84/%E8%82%85%E5%AE%97%E5%AF%A6%E9%8C%84/%E4%B8%89%E5%8D%81%E4%B8%80%E5%B9%B4"),
    (r"Seungjeongwon ilgi (?P<id>SJW-[A-Z]\d+-\d+)", "https://sjw.history.go.kr/id/{id}"),
    (r"Seungjeongwon ilgi, 1669", "https://zh.wikisource.org/wiki/%E6%89%BF%E6%94%BF%E9%99%A2%E6%97%A5%E8%A8%98/%E9%A1%AF%E5%AE%97/%E5%8D%81%E5%B9%B4/%E5%85%AB%E6%9C%88"),
    (r"Seungjeongwon ilgi, 1809", "https://zh.wikisource.org/wiki/%E6%89%BF%E6%94%BF%E9%99%A2%E6%97%A5%E8%A8%98/%E7%B4%94%E7%A5%96/%E4%B9%9D%E5%B9%B4/%E5%85%AD%E6%9C%88"),
    (r"Seungjeongwon ilgi, 1652-53", "https://zh.wikisource.org/wiki/%E6%89%BF%E6%94%BF%E9%99%A2%E6%97%A5%E8%A8%98/%E5%AD%9D%E5%AE%97/%E4%B8%89%E5%B9%B4/%E5%8D%81%E4%B8%80%E6%9C%88"),
    (r"Ilseongnok, 1862/7/24", "https://kyudb.snu.ac.kr/series/directView.do?itemcd=ILS&bookcd=GK12815_00&pyear=1862&pmonth=07&pyun=0&pday=24"),
    (r"Ilseongnok, 1843/2/12", "https://kyudb.snu.ac.kr/series/directView.do?itemcd=ILS&bookcd=GK12814_00&pyear=1843&pmonth=02&pyun=0&pday=12"),
    (r"Song et al\. 2025", "https://arxiv.org/abs/2510.24541"),
    (r"Park, Jeon & An 2024", "https://doi.org/10.1002/asna.20240068"),
    (r"Xia Song, Wenzhuang ji 24", "https://zh.wikisource.org/wiki/%E6%96%87%E8%8D%98%E9%9B%86_(%E5%9B%9B%E5%BA%AB%E5%85%A8%E6%9B%B8%E6%9C%AC)/%E5%8D%B724"),
    (r"Wang Shizhen, Yanzhou sibu gao 116", "https://zh.wikisource.org/wiki/%E5%BC%87%E5%B7%9E%E5%9B%9B%E9%83%A8%E7%A8%BF_(%E5%9B%9B%E5%BA%AB%E5%85%A8%E6%9B%B8%E6%9C%AC)/%E5%8D%B7116"),
    (r"al-Jannabi, al-Aylam al-zakhir.*", "https://archive.org/details/M-00080"),
    (r"Silva Leite 1843, p\. 408", "https://archive.org/details/revistatrimensa00brasgoog/page/n417"),
    (r"Silva Leite 1843, pp\..*", "https://archive.org/details/revistatrimensa00brasgoog/page/n228"),
    (r"McClure 1885", "https://archive.org/details/sim_astronomy-and-astro-physics_1885-10_4_8"),
    (r"Pavey 1885", "https://archive.org/details/sim_astronomy-and-astro-physics_1885-11_4_9"),
    (r"Chicago Tribune, 25 May 1866", "https://www.loc.gov/resource/sn82014064/1866-05-25/ed-1/?sp=1"),
    (r"our calculation \(swift_tuttle_1862\.py\)", "https://github.com/guillochon/guest-stars/blob/main/research/swift_tuttle_1862.py"),
    (r"our calculation \((?:planet positions|eclipse at Fez)\)", "https://www.astro.com/swisseph/"),
    (r"Ibn Bishr, Unwan al-majd 2", "https://ar.wikipedia.org/wiki/%D8%B9%D9%86%D9%88%D8%A7%D9%86_%D8%A7%D9%84%D9%85%D8%AC%D8%AF_%D9%81%D9%8A_%D8%AA%D8%A7%D8%B1%D9%8A%D8%AE_%D9%86%D8%AC%D8%AF"),
    (r"Sichuan tongzhi 38", "https://zh.wikisource.org/wiki/%E5%9B%9B%E5%B7%9D%E9%80%9A%E5%BF%97_(%E5%9B%9B%E5%BA%AB%E5%85%A8%E6%9B%B8%E6%9C%AC)/%E5%8D%B738%E4%B9%8B4"),
    (r"Kanmon nikki, Eikyo 7/8/24", "https://dl.ndl.go.jp/pid/2591335/1/12"),
    (r"Perruchon 1893, pp\. 69-72", "https://archive.org/details/leschroniquesdez00perr"),
    (r"Ibn al-Himsi, Hawadith al-zaman, AH 898", "https://shamela.ws/book/30023/235"),
    (r"Ibn Iyas, Bada'i' al-zuhur, AH 928", "https://shamela.ws/book/30059"),
    (r"Kim Ji-nam, Yonggye yugo 1", "https://db.itkc.or.kr/dir/node?dataId=ITKC_MO_0741A_0030_010_0440"),
    (r"Hull, Diaries, pp?\..*", "https://archive.org/details/diariesofjohnhul00hull"),
    (r"Yao Tinglin, Linian ji", "https://github.com/garychowcmu/daizhigev20"),
    (r"Hayashi Gahō, Kokushikan nichiroku, 1668", "https://dl.ndl.go.jp/pid/2579680/1/25"),
    (r"Dai Nam thuc luc tien bien 5", "https://zh.wikisource.org/wiki/%E5%A4%A7%E5%8D%97%E5%AF%94%E9%8C%84/%E5%A4%A7%E5%8D%97%E5%AF%94%E9%8C%84%E5%89%8D%E7%B7%A8/%E5%8D%B705"),
    (r"Mugaburu, Diario de Lima 2, pp\. 125-126", "https://babel.hathitrust.org/cgi/pt?id=njp.32101021634645&seq=145"),
    (r"Mugaburu, Diario de Lima 2, p\. 116", "https://babel.hathitrust.org/cgi/pt?id=njp.32101021634645&seq=136"),
    (r"Zhupi yuzhi 125", "https://zh.wikisource.org/wiki/%E7%A1%83%E6%89%B9%E8%AB%AD%E6%97%A8_(%E5%9B%9B%E5%BA%AB%E5%85%A8%E6%9B%B8%E6%9C%AC)/%E5%8D%B7125%E4%B9%8B14"),
    (r"Ahmad Shalabi, Awdah al-isharat", "https://aljam3.com/ar/51297/89669/1"),
    (r"Tadhkirat al-nisyan \(tr\. Houdas 1901\).*", "https://archive.org/details/in.ernet.dli.2015.340470"),
    (r"Vargas Jurado, Tiempos coloniales", "https://archive.org/details/vargas-jurado.-la-patria-boba.-tiempos-coloniales-dias-de-independencia.-santa-fe-cautiva"),
    (r"Gazeta de Lima, 17(?:44|59)", "https://archive.org/details/gazetadelima00tern"),
    (r"Stiles, Literary Diary (?P<n>\d)(?:, pp?\..*)?", "https://archive.org/details/literarydiaryofe0{n}stil"),
    (r"Records of the Moravians (?P<n>\d)", "https://archive.org/details/recordsofthemora0{n}frie"),
    (r"Shinkyo hiji dan", "https://dl.ndl.go.jp/pid/1212322/1/377"),
    (r"Oshuku zakki", "https://dl.ndl.go.jp/pid/10303799/1/27"),
    (r"Bentley, Diary 1(?:, pp?\..*)?", "https://archive.org/details/diaryofwilliambe01bentl"),
    (r"Bentley, Diary 4", "https://archive.org/details/diaryofwilliambe04bent"),
    (r"Mercurio Peruano 5", "https://archive.org/details/mercurioperuanod05cale"),
    (r"MacMichael 1922, vol\. 2, p\. 397", "https://archive.org/details/historyofarabsi02macm"),
    (r"al-Ghazi, Ifadat al-anam 2", "https://aljam3.com/ar/50957/89254/437"),
    (r"al-Wasi'i, Tarikh al-Yaman", "https://ar.lib.eshia.ir/12969/1/150"),
    (r"al-Biqa'i, Izhar al-asr 2", "https://search.worldcat.org/search?q=%D8%A5%D8%B8%D9%87%D8%A7%D8%B1%20%D8%A7%D9%84%D8%B9%D8%B5%D8%B1%20%D9%84%D8%A3%D8%B3%D8%B1%D8%A7%D8%B1%20%D8%A3%D9%87%D9%84%20%D8%A7%D9%84%D8%B9%D8%B5%D8%B1"),
    (r"al-Budayri, Hawadith Dimashq", "https://search.worldcat.org/search?q=%D8%AD%D9%88%D8%A7%D8%AF%D8%AB%20%D8%AF%D9%85%D8%B4%D9%82%20%D8%A7%D9%84%D9%8A%D9%88%D9%85%D9%8A%D8%A9%20%D8%A7%D9%84%D8%A8%D8%AF%D9%8A%D8%B1%D9%8A"),
    (r"al-Fakhiri, Tarikh", "https://search.worldcat.org/search?q=%D8%AA%D8%A7%D8%B1%D9%8A%D8%AE%20%D8%A7%D9%84%D9%81%D8%A7%D8%AE%D8%B1%D9%8A"),
    (r"Cui Jiaxiang, Cui Mingwu jishi", "https://zh.wikisource.org/wiki/%E5%B4%94%E9%B3%B4%E5%90%BE%E7%B4%80%E4%BA%8B"),
    (r"Manwen laodang", "https://en.wikipedia.org/wiki/Old_Manchu_Archives"),
    (r"Nanhai xianzhi 1642", "https://huggingface.co/datasets/beibeifeng/openguji-rare-gazetteers-ocr"),
    (r"Páez, Historia Aethiopiae 4", "https://archive.org/details/rerumaethiopica01beccgoog"),
    (r"Guijo, Diario", "https://archive.org/details/documentos-para-la-historia-de-mejico-i"),
    (r"Rivera, Diario curioso 1", "https://archive.org/details/diariocuriosodel01rive"),
    (r"Sewall, Diary 1", "https://archive.org/details/diasam05sewa"),
    (r"Sewall, Diary 2", "https://archive.org/details/samuel06sewa"),
    (r"Qianlong, Yuzhi shiji", "https://github.com/garychowcmu/daizhigev20"),
    (r"Odriozola, Documentos literarios 7", "https://archive.org/details/coleccindedocume07odri"),
    (r"Xu Zonggan, Siweixinzhai zalu", "https://github.com/garychowcmu/daizhigev20"),
    (r"Jinzanshu", "https://dl.ndl.go.jp/pid/992627/1/69"),
    (r"al-Suyuti, Tarikh al-khulafa", "https://shamela.ws/book/11997"),
]
PATTERNS = [(re.compile(pat), tmpl) for pat, tmpl in CITATIONS]


@functools.cache
def citation_url(part: str) -> str:
    """The link for one citation: a remnant paper's, or the first pattern in CITATIONS that fits all of it."""
    if part in REF_URLS:
        return REF_URLS[part]
    for pat, tmpl in PATTERNS:
        if m := pat.fullmatch(part):
            return tmpl.format(**{k: int(v) if v.isdigit() else v for k, v in m.groupdict().items()})
    print(f"no link for citation: {part}")
    return ""


def cite(source: str, own: dict[str, str] = {}) -> list[dict]:
    """Split a source field on ';' and attach a link to each citation: that of `own`, else of CITATIONS."""
    return [{"text": part, "url": own.get(part) or citation_url(part)} for x in source.split(";") if (part := x.strip())]


def excerpt_links() -> dict[tuple, dict[str, str]]:
    """The citations of the originals that the excerpts quote, by entry, with the page that each excerpt links to."""
    links = {}
    for path in sorted((DATA / "excerpts").glob("*.json")):
        for e in json.loads(path.read_text(encoding="utf-8")):
            if "cite" in e:
                links.setdefault((e["year"], e["when"], e["title"]), {}).setdefault(e["cite"], e["url"])
    return links


SITE = "https://guillochon.github.io/guest-stars/"
# Region and lane names, and the type names, are defined here once; the page receives them as data.
REGIONS = {"meso": "Near East, Africa and India", "china": "China and Southeast Asia", "korea": "Korea",
           "japan": "Japan", "rome": "Europe", "americas": "The Americas", "oceania": "Oceania"}
LANE_KEY = {"near": "meso", "china": "china", "korea": "korea", "japan": "japan", "west": "rome", "oceania": "oceania"}
LANES = [["meso", "Near East, Africa & India"], ["china", "China & Southeast Asia"], ["korea", "Korea"],
         ["japan", "Japan"], ["rome", "Europe, Americas & Oceania"]]
LANES = [[k, label, [c for c, g in LANE.items() if LANE_KEY[g] == k]] for k, label in LANES]
OCEANIA = [c for c, g in LANE.items() if g == "oceania"]


def region(culture: str) -> str:
    return LANE_KEY.get(LANE.get(culture), "americas")
TYPE_LABEL = {"comet": "Comet", "nova": "Guest star (nova candidate)", "supernova": "Supernova", "variable": "Variable star",
              "meteor": "Meteor or fireball", "sky": "Sky glow or dimming", "sunspot": "Spot on the Sun", "planet": "Planet by day or planets together",
              "uncertain": "Comet or nova, unclear"}
CSV_FIELDS = ["year", "year_label", "date", "type", "type_label", "event", "common_name", "recorded_in", "regions",
              "trust", "description", "sources", "source_urls", "sources_markdown", "source_pages", "source_checks"]
LD = {"@context": "https://schema.org", "@type": "Dataset", "name": "Guest stars: annals of the sky, from antiquity to 1900",
      "description": "Comets, guest stars (novae and supernovae), variable stars, meteors and fireballs, aurorae, sunspots and other sky events "
                     "recorded in the histories, catalogs and oral traditions of Asia, the Near East, India, Africa, "
                     "Europe, the Americas and Oceania, with a citation and a link for every source.",
      "url": SITE, "temporalCoverage": "-2164/1900", "creator": {"@type": "Person", "name": "James Guillochon"},
      "distribution": [{"@type": "DataDownload", "encodingFormat": "text/csv", "contentUrl": SITE + "guest-stars.csv"}]}
LLMS = f"""# Guest stars

> A timeline of comets, guest stars, meteors, aurorae and other sky events recorded from antiquity to 1900 in the
> histories, catalogs and oral traditions of Asia, the Near East, India, Africa, Europe, the Americas and Oceania.

The data, one row per recorded event, with every source cited and linked:

- [guest-stars.csv]({SITE}guest-stars.csv): UTF-8 CSV with a header row.

Columns:
- year: integer year; negative is BCE (-687 is 687 BCE; there is no year 0).
- year_label: the year as read, e.g. "687 BCE" or "1054 CE".
- date: month and day or season when known (Julian before 1582, Gregorian after), else empty.
- type: comet, nova, supernova, variable (a star whose brightness rises and falls, such as Mira), meteor, sky (aurora, red or dark sky), sunspot (a dark spot seen on the Sun by eye), planet (seen by day, or all five gathered), or uncertain.
- type_label: the type in words.
- event: a short title. common_name: the modern name, if any (e.g. Halley's comet, SN 1054).
- recorded_in: the cultures that recorded it, separated by "; ".
- regions: the regions of those cultures, separated by "; ".
- trust: confirmed (seen in more than one region or tied to a known object), record, uncertain, or story.
- description: what the sources say, with dates worked out.
- sources: the citations, separated by "; ". source_urls: one URL per citation, in the same order, separated by
  " ; ". sources_markdown: the same pairs as Markdown links.
- source_pages: the page of each citation, in the same order, separated by " ; "; empty where we have not recorded it.
  "PDF p. N" counts the pages of the file and not the printed numbers.
- source_checks: how each citation was checked, in the same order: "checked" (the finished entry was read against the
  text of the source), "used" (the source was read for the entry), "matched" (a script matched the date with the record in
  the source), "trusted" (a modern catalog of old records, from which the entry was taken over), or empty (no record kept). An AI model did the reading, not a specialist.

Notes: the first row with a firm date is 687 BCE; earlier ones are legends, omens told later or undated finds, with a
nominal year explained in the description. A record seen in several cultures is one row. Events computed from orbits, remnants and tree
rings, shown on the page, are not in the CSV. Counts follow what survives and what has been read, not how often the sky changed.
"""


def csv_row(e: dict) -> dict:
    """One record as the CSV has it. The page's register shows the same fields."""
    return {"year": e["year"], "year_label": e["year_label"], "date": e["when"], "type": e["type"],
            "type_label": e["type_label"], "event": e["title"], "common_name": e["name"],
            "recorded_in": "; ".join(e["cultures"]),
            "regions": "; ".join(dict.fromkeys(REGIONS[region(c)] for c in e["cultures"])),
            "trust": e["grade"], "description": e["detail"],
            "sources": "; ".join(c["text"] for c in e["cites"]),
            "source_urls": " ; ".join(c["url"] for c in e["cites"]),
            "sources_markdown": "; ".join(f"[{c['text']}]({c['url']})" if c["url"] else c["text"] for c in e["cites"]),
            "source_pages": " ; ".join(c.get("where", "") for c in e["cites"]),
            "source_checks": " ; ".join(c.get("level", "") for c in e["cites"])}


def write_csv(events: list[dict], path: Path) -> None:
    with path.open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, CSV_FIELDS)
        w.writeheader()
        w.writerows(csv_row(e) for e in events if not e.get("computed"))


def requests_html() -> str:
    """The works we ask readers for, from data/requests.csv: a folded list each for articles and books."""
    with (DATA / "requests.csv").open(encoding="utf-8", newline="") as f:
        rows = list(csv.DictReader(f))
    esc, out = html.escape, []
    for kind, label in (("article", "Articles"), ("book", "Books and chapters")):
        items = []
        for r in (r for r in rows if r["kind"] == kind):
            # A title in square brackets is our description, where we do not have the exact title.
            t = r["title"]
            title = esc(t[1:-1]) if t.startswith("[") else f"<cite>{esc(t)}</cite>"
            if r["url"]:
                title = f'<a href="{esc(r["url"])}">{title}</a>'
            where = f", {esc(r['where'])}" if r["where"] else ""
            items.append(f"<li>{', '.join(x for x in (esc(' '.join(filter(None, (r['author'], r['year'])))), title) if x)}{where}. "
                         f"<span>Needed: {esc(r['need'])}.</span></li>")
        out.append(f"    <details><summary>{label} ({len(items)})</summary><ul>\n" + "\n".join(items) + "\n</ul></details>")
    return "\n".join(out)


# Fields that are often empty: the page fills them in when they are missing.
BLANK = {"when": "", "name": "", "status": "", "detail": ""}


def pack(events: list[dict]) -> dict:
    """The events as the page stores them: shared citations, trust notes and sky places once each,
    and no field that is empty or follows from another."""
    cites, whys, skies = {}, {}, {}
    key = lambda table, v: table.setdefault(json.dumps(v, ensure_ascii=False), len(table))
    out = []
    for e in events:
        r = {k: v for k, v in e.items() if k not in ("source", "year_label", "type_label", "sky") and not (v == "" and k in BLANK)}
        r["cites"] = [key(cites, [c["text"], c["url"]] + ([c["where"], c["level"]] if c.get("where") or c.get("level") else [])) for c in e["cites"]]
        if e["sky"]:
            r["sky"] = [key(skies, s) for s in e["sky"]]
        if "why" in r:
            r["why"] = key(whys, e["why"])
        out.append(r)
    return {"events": out} | {n: [json.loads(k) for k in table] for n, table in (("cites", cites), ("whys", whys), ("skies", skies))}


def unpack(d: dict) -> list[dict]:
    """Undo pack(), as the script on the page does."""
    out = []
    for r in d["events"]:
        e = BLANK | r
        e["cites"] = [dict(zip(("text", "url", "where", "level"), d["cites"][k])) for k in r["cites"]]
        e["sky"] = [d["skies"][k] for k in r.get("sky", [])]
        if "why" in r:
            e["why"] = d["whys"][r["why"]]
        e["source"] = "; ".join(c["text"] for c in e["cites"])
        e["year_label"], e["type_label"] = yr(e["year"]), TYPE_LABEL[e["type"]]
        out.append(e)
    return out


OPEN = 30  # years drawn for a date range with no known end


def to_tracks(events: list[dict], arcs: list[dict], first: int) -> None:
    """Give each computed marker on track `first` or below it the first track where its whole range of dates is free."""
    def room(e: dict) -> tuple[float, float]:
        lo = e["year"] if e.get("lo") is None else e["lo"]
        hi = e["year"] if e.get("lo") is None else lo + OPEN if e["hi"] is None else e["hi"]
        icon = 20 if e["year"] < -1100 else 15 if e["year"] < -250 else 3  # half an icon, in years on the axis
        return min(lo, e["year"] - icon), max(hi, e["year"] + icon)
    ends = []
    for e in sorted((e for e in events if e.get("computed") and e["track"] >= first), key=room):
        lo, hi = room(e)
        k = next((k for k, end in enumerate(ends) if lo > end + 2), len(ends))
        ends[k:k + 1] = [hi]
        e["track"] = first + k
    for a in arcs:
        if a["track"] >= first:
            a["track"] = next((events[p["i"]]["track"] for p in a["pts"] if events[p["i"]].get("computed")), first)


def build() -> Path:
    events = []
    over, checks, own = overrides(DATA / "grades.csv"), citations.load(), excerpt_links()
    with (DATA / "timeline.csv").open(encoding="utf-8") as f:
        for r in csv.DictReader(f):
            r["year"] = int(r["year"])
            r["cultures"] = r["cultures"].split("|")
            r["cites"] = [c | citations.check(r, c["text"], checks)
                          for c in cite(r["source"], own.get((r["year"], r["when"], r["title"]), {}))]
            r["sky"] = sky(r)
            r["grade"], r["why"] = grade(r, over)
            events.append(r)
    events.sort(key=lambda r: r["year"])
    arcs = periodic(events)
    arcs += remnants(events, 5)
    arcs += recurrent(events, 4)
    arcs += visits(events, 5)
    arcs += storms(events, 5)
    arcs += craters(events, 5)
    to_tracks(events, arcs, 5)
    # Common names: those in data/names.csv, and the periodic comet of each recorded return.
    with (DATA / "names.csv").open(encoding="utf-8") as f:
        names = {(int(r["year"]), r["when"], r["title"]): r["name"] for r in csv.DictReader(f)}
    seen_by, by_hand = observers(), arrangements()
    for e in events:
        if not e.get("computed") and (rows := seen_by.get((e["year"], e["when"], e["title"]))):
            e["obs"] = packed(rows)
        hand = by_hand.get((e["year"], e["when"], e["title"]), {})
        if not e.get("computed") and (paras := paragraphs(e["detail"], hand)):
            e["paras"], e["gist"] = paras, hand.get("summary", "")
    for e in events:
        e["name"] = names.pop((e["year"], e["when"], e["title"]), "")
    assert not names, f"names.csv rows that match no event: {list(names)}"
    flat = lambda t: t.replace("\u2013", "-").lower()
    for a in arcs:
        if a["kind"] == "comet":
            for p in a["pts"]:
                e = events[p["i"]]
                if not e.get("computed") and not e["name"] and flat(a["label"]) not in flat(e["title"]):
                    e["name"] = a["label"]
    for e in events:
        e["year_label"], e["type_label"] = yr(e["year"]), TYPE_LABEL[e["type"]]
    stars = json.loads((DATA / "sky.json").read_text(encoding="utf-8"))
    dest = OUT / "timeline" / "index.html"
    dest.parent.mkdir(parents=True, exist_ok=True)
    shown = excerpts.build(events, dest.parent)
    measured = lightcurves.build(events, cite, region)
    page = (PAGE.replace("__DATA__", json.dumps(pack(events), ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/"))
            .replace("__SKY__", json.dumps({"stars": stars["stars"], "lines": stars["lines"]}, separators=(",", ":")))
            .replace("__ARCS__", json.dumps(arcs))
            .replace("__TYPES__", json.dumps(TYPE_LABEL)).replace("__OPEN__", str(OPEN)).replace("__LANES__", json.dumps(LANES, ensure_ascii=False))
            .replace("__OCEANIA__", json.dumps(OCEANIA, ensure_ascii=False))
            .replace("__REGIONS__", json.dumps(REGIONS))
            .replace("__PLACES__", json.dumps(places(), ensure_ascii=False, separators=(",", ":"))).replace("__LAND__", land())
            .replace("__GROUPS__", json.dumps(list(GROUPS.values())))
            .replace("__REQUESTS__", requests_html())
)
    page = page.replace("__LD__", json.dumps(LD, ensure_ascii=False).replace("</", "<\\/"))
    dest.write_text(page, encoding="utf-8", newline="\n")
    write_csv(events, dest.parent / "guest-stars.csv")
    (dest.parent / "llms.txt").write_text(LLMS, encoding="utf-8", newline="\n")
    for f in (ROOT / "assets").glob("*"):
        shutil.copyfile(f, dest.parent / f.name)
    print(shown, "excerpts,", measured, "points of light curves")
    print(f"{sum(not e.get('computed') for e in events)} events and "
          f"{sum(bool(e.get('computed')) for e in events)} computed markers -> {dest}")
    return dest
