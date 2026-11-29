# CODEX_SPEC_V2 — news-image-20261128, version 2 (hero-led, larger type)

## Goal
Build a SECOND, deliberately different layout of the same Saturday 28 November 2026
front page, from CONTENT.md. Keep every story, region, scene, map, timeline and date
check — change the COMPOSITION, not the content — so versions can be honestly compared.
This is version 2 of 3; the best version wins.

## First step (do this before overwriting anything)
- `cp front.html front-v1.html` and `cp entry.png entry-v1.png` if not already saved
  (they are saved already — verify they exist, do not overwrite them).
- Work on a fresh `front.html`; render to `entry.png` as in v1.

## Quality bar
Same as v1: use the full time budget; render, LOOK at the result, fix legibility
problems, and only then finish. All text real HTML text. All scenes inline SVG flat
shapes. No gradients, no photos, no network.

## Files you MUST write with your own file tools (do not copy from anywhere)
- `front.html` (v2 layout below), `render.mjs`, `optimize.py`, `main.py`, `Makefile`,
  `README.md`, `LICENSE`, `.makefun/owner.json` — same contents/roles as v1, except
  `front.html` follows the v2 layout. Keep README/LICENSE/owner.json identical to v1
  (rewrite them fresh with the same text so they are authored in this session too).
- Keep `front-v1.html` / `entry-v1.png` untouched as the v1 candidates.

## Layout v2 — hero-led (1024×1024)
Palette: same flat palette as v1 (paper #f7f3e8, ink #191919, red #9e1b1b, blue #1e3a5f,
teal #0f766e, gold #b45309). No gradients.
- Masthead (top ~86 px): same as v1 — kicker, "THE WORLD IN ONE DAY", dateline
  "SATURDAY 28 NOVEMBER 2026".
- HERO band (~330 px tall, full width): LEFT half = the lead story, big: red kicker,
  headline "SCHOOL BLAST KILLS 10 CHILDREN" at ≥44 px, deck, 4-line body (≥14 px).
  RIGHT half = one LARGE drawn scene of the Kunar school blast (school, rubble, dust,
  rescue workers) filling the whole half, flat SVG. No map here.
- Secondary row (~150 px): the 3 secondary stories as 3 columns, each with a medium
  scene on top (~70 px tall) then headline (≥17 px) and 2-line deck (≥12.5 px).
- MAP + TIMELINE band (~170 px): LEFT two-thirds = world map (flat SVG continents)
  with the 17 numbered pins and a compact numbered key in two columns; RIGHT third =
  vertical UTC timeline (OVERNIGHT / MORNING / AFTERNOON / EVENING stacked, ≥11 px).
- Scenes strip (~110 px): the 13 scenes in a single row with captions (≥10 px).
- Grid (remaining space, TWO columns, larger type than v1): the 36 grid stories, region
  tag (≥10 px), headline (≥13.5 px bold), one-line deck (≥11.5 px). Shorten decks only
  by trimming words — never change facts or numbers.
- Date check strip (bottom ~34 px): exact DATE CHECK line from CONTENT.md, green ✓,
  light teal background. Footer strip: "40 stories · 10 regions · All verified against
  reporting of Saturday 28 November 2026".

## Legibility rules
- Minimum sizes: grid headline 13.5 px, grid deck 11.5 px, captions 10 px.
- After rendering, open entry.png and READ it: fix clipped/overlapping/unreadable text.
- Target <150 KB after optimize.py (quantize 128 colours, then 96/64 if needed).

## Build & verify (run these yourself)
1. `node render.mjs && python3 optimize.py` (if Chromium is blocked in your sandbox,
   use the same offline fallback you used for v1 and say so in your report).
2. Report: `ls -l entry.png`, dimensions, two-run byte identity of main.py
   (`mkdir -p /tmp/out1 /tmp/out2 && MAKEFUN_OUTPUT_DIR=/tmp/out1 python3 main.py &&
   MAKEFUN_OUTPUT_DIR=/tmp/out2 python3 main.py && cmp /tmp/out1/entry.png
   /tmp/out2/entry.png && echo IDENTICAL`).
3. Confirm all 40 stories, 10 regions, 13 scenes, 17 map pins, timeline, date check.

## Do NOT
- Do not fetch anything from the network. Do not copy files from other repos or the kit
  starter. Do not use web fonts. Do not invent numbers. Do not touch front-v1.html or
  entry-v1.png.
