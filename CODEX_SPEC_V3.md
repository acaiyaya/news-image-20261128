# CODEX_SPEC_V3 — news-image-20261128, version 3 (map-forward)

## Goal
Build a THIRD, deliberately different layout of the same Saturday 28 November 2026
front page, from CONTENT.md. Same content (40 stories, 10 regions, 13 scenes, map,
timeline, date check) — different COMPOSITION. This is version 3 of 3; the best of
v1/v2/v3 wins.

## First step
- Verify `entry-v1.png`/`front-v1.html` and `entry-v2.png`/`front-v2.html` exist and
  are untouched. Do not overwrite them.
- Work on a fresh `front.html`; render to `entry.png` as in v1/v2.

## Quality bar
Same as v1/v2: render, LOOK at the result, fix legibility problems, then finish. All
text real HTML text. All scenes inline SVG flat shapes. No gradients, no photos, no
network.

## Files you MUST write with your own file tools
- `front.html` (v3 layout below), `render.mjs`, `optimize.py`, `main.py`, `Makefile`,
  `README.md`, `LICENSE`, `.makefun/owner.json` — same roles as v1/v2. Keep
  README/LICENSE/owner.json identical to v1/v2 (rewrite them fresh with the same text
  so they are authored in this session too).

## Layout v3 — map-forward (1024×1024)
Palette: same flat palette (paper #f7f3e8, ink #191919, red #9e1b1b, blue #1e3a5f,
teal #0f766e, gold #b45309). No gradients.
- Masthead (top ~80 px): kicker, "THE WORLD IN ONE DAY", dateline "SATURDAY 28
  NOVEMBER 2026" — same as v1/v2.
- MAP band (~250 px tall, full width): a LARGE world map (flat SVG continents) as the
  dominant element, with the 17 numbered pins and callout labels next to the biggest
  pins (Asadabad "10 killed", Taipei "votes", Melbourne "Liberal win", Riyadh
  "missile intercepted"). Numbered key in two compact columns at the map's right edge
  or below the map. Legend: "Pins mark where Saturday's news happened."
- Lead row (~210 px): LEFT ~60% = lead story (kicker, headline "SCHOOL BLAST KILLS 10
  CHILDREN" ≥32 px, deck, 3-line body ≥13 px); RIGHT ~40% = medium drawn scene of the
  Kunar school blast.
- Secondary row (~150 px): 3 columns, each with a small scene on top, headline
  (≥16 px), 2-line deck (≥12 px).
- Scenes strip (~100 px): 13 scenes in one row with captions (≥10 px).
- Grid (remaining space, 3 columns): 36 grid stories, region tag (≥9 px), headline
  (≥12 px bold), one-line deck (≥10.5 px).
- UTC timeline strip (~56 px): four slots OVERNIGHT / MORNING / AFTERNOON / EVENING
  (≥10.5 px).
- Date check strip (bottom ~34 px): exact DATE CHECK line from CONTENT.md, green ✓,
  light teal background. Footer: "40 stories · 10 regions · All verified against
  reporting of Saturday 28 November 2026".

## Legibility rules
- Minimum sizes: grid headline 12 px, grid deck 10.5 px, captions 10 px.
- After rendering, open entry.png and READ it: fix clipped/overlapping/unreadable text.
- Target <150 KB after optimize.py (quantize 128 colours, then 96/64 if needed).

## Build & verify (run these yourself)
1. `node render.mjs && python3 optimize.py` (if Chromium is blocked in your sandbox,
   use the same offline fallback as v1/v2 and say so in your report).
2. Report: `ls -l entry.png`, dimensions, two-run byte identity of main.py.
3. Confirm all 40 stories, 10 regions, 13 scenes, 17 map pins, timeline, date check.

## Do NOT
- Do not fetch anything from the network. Do not copy files from other repos or the kit
  starter. Do not use web fonts. Do not invent numbers. Do not touch entry-v1.png,
  entry-v2.png, front-v1.html or front-v2.html.
