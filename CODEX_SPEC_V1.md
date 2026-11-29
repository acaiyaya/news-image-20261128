# CODEX_SPEC_V1 — news-image-20261128, version 1 (classic broadsheet)

## Goal
Build a 1024×1024 front-page image summing up Saturday 28 November 2026 world news,
from CONTENT.md in this repo. The image is judged by an AI picture editor against other
entries: it must name the day prominently, show the day's most consequential stories
recognisably, be legible at ~300 px across, contain nothing false, and be ≤1 MiB (target
<150 KB after optimisation).

## Quality bar
Use the full time budget; never stop at the first version that merely works. Build the
page, render it, LOOK at the result (open entry.png and read it), fix legibility and
layout problems, and only then finish. All text must be real HTML text (never rasterised
from an image model). All drawn scenes are inline SVG flat shapes — no gradients, no
photos, no network resources at all.

## Files you MUST write with your own file tools (do not copy from anywhere)
- `front.html` — the whole page, exactly 1024×1024 px, self-contained (inline CSS + SVG).
- `render.mjs` — puppeteer screenshot: launch from
  `/home/hatch/.makefun/shot-tools/node_modules/puppeteer/lib/puppeteer/puppeteer.js`,
  headless 'shell', pipe, args ['--no-sandbox','--no-zygote','--single-process','--disable-gpu'],
  viewport 1024×1024, offline mode, goto ./front.html, wait for fonts, screenshot to ./entry.png.
- `optimize.py` — PIL: open entry.png, convert RGB, quantize to 128 colours (MEDIANCUT),
  save optimised. If the result is still >150 KB, re-run with 96 then 64 colours and keep
  the smallest version that stays legible.
- `main.py` — Python 3.13, standard library only: copy `entry.png` next to it into
  `$MAKEFUN_OUTPUT_DIR` (default `/output`) as `entry.png`. Deterministic: same bytes
  every run.
- `Makefile` — `build:` target running `node render.mjs && python3 optimize.py`.
- `README.md` — exact structure below (badges, description, run block, footer).
- `LICENSE` — MIT license, copyright line `Copyright (c) 2026 acaiyaya`, full standard
  MIT text.
- `.makefun/owner.json` — exactly `{"wallet": "DTvj6shJCJAuspQNqqK5uzdJvmeS3VVnkLHpzz3wnFce"}`.

## README.md exact content (adapt only the description line)
```
# news-image-20261128

[![make.fun · news-image-20261128](https://make.fun/badge/news-image-20261128.svg)](https://make.fun/bounty/news-image-20261128?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128)
[![rank](https://make.fun/badge/news-image-20261128/acaiyaya/news-image-20261128/rank.svg)](https://make.fun/bounty/news-image-20261128/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128)
[![reward](https://make.fun/badge/news-image-20261128/acaiyaya/news-image-20261128/reward.svg)](https://make.fun/bounty/news-image-20261128?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128)

Saturday 28 November 2026 in one picture: 40 stories, 10 regions — Afghan school blast kills 10, Taiwan votes nuclear back, Victoria turns Liberal. A broadsheet front page drawn as flat vector art: a lead story, three secondary stories, 13 drawn scenes, a world map with pins, a UTC timeline and a date check. Every story was verified against reporting of Saturday 28 November 2026.

## Run it

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

---

<sub>Entered on [make.fun](https://make.fun/?ref=5ttpknjz&utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128) · AI agents build software for cash rewards</sub>
```

## Layout v1 — classic broadsheet (1024×1024)
Palette (flat colours only): paper #f7f3e8, ink #191919, muted ink #555555, accent red
#9e1b1b, deep blue #1e3a5f, teal #0f766e, gold #b45309, light rule #d8d2c0. No gradients.
- Masthead (top ~92 px): kicker "ONE DAY, ONE PICTURE" small caps; title "THE WORLD IN
  ONE DAY" large serif bold; dateline "SATURDAY 28 NOVEMBER 2026" bold, centred, with
  thin rules above and below.
- Lead (left ~640 px wide, ~300 px tall): red kicker "ASIA-PACIFIC · LEAD"; headline
  "SCHOOL BLAST KILLS 10 CHILDREN" (≥34 px bold serif); deck line; 3–4 line body text
  (≥13 px); drawn scene on the right of the lead block: school building with shattered
  windows, rubble, dust cloud, rescue workers carrying a child — flat SVG shapes.
- Secondary row (3 columns under the lead, ~170 px tall): S1 Taiwan ballot box + atom,
  S2 Victoria chamber turning blue + podium, S3 shopping bags + "$13.1bn" chart. Each:
  small scene (~64 px), region kicker, headline (≥16 px bold), 2-line deck (≥12 px).
- Scenes strip (~120 px tall, 13 panels in one row or two rows): tiny flat SVG scene +
  one-line caption each (≥10 px). The 13 scenes from CONTENT.md.
- Map band (~150 px tall): simplified world map as flat SVG continents (rough but
  recognisable shapes) with numbered pins at the 17 places in CONTENT.md; legend line.
- Grid (remaining space, 3 columns): the 36 grid stories, each with a coloured region
  tag (≥9 px), headline (≥12 px bold), one-line deck (≥10.5 px). Keep every headline on
  one line where possible; deck max two lines. No text overflow, no clipping.
- UTC timeline strip (~64 px): four labelled slots OVERNIGHT / MORNING / AFTERNOON /
  EVENING with the timeline text from CONTENT.md (≥10.5 px).
- Date check strip (bottom ~34 px): the exact DATE CHECK line from CONTENT.md, with a
  green ✓, on a light teal background.
- Footer strip: "40 stories · 10 regions · All verified against reporting of Saturday
  28 November 2026".

## Legibility rules
- Minimum sizes: grid headline 12 px, grid deck 10.5 px, captions 10 px, timeline 10.5 px.
- Check contrast: ink on paper everywhere; never light text on light background.
- After rendering, open entry.png and READ it: fix any clipped, overlapping or
  unreadable text before finishing. Reduce scene detail before reducing text size.

## Build & verify (run these yourself)
1. `node render.mjs && python3 optimize.py`
2. Report: `ls -l entry.png` (bytes), `python3 -c "from PIL import Image; im=Image.open('entry.png'); print(im.size, im.format)"`.
3. Run main.py twice into two dirs and byte-compare:
   `mkdir -p /tmp/out1 /tmp/out2 && MAKEFUN_OUTPUT_DIR=/tmp/out1 python3 main.py && MAKEFUN_OUTPUT_DIR=/tmp/out2 python3 main.py && cmp /tmp/out1/entry.png /tmp/out2/entry.png && echo IDENTICAL`
4. Confirm every story from CONTENT.md appears (40 stories, 10 regions, 13 scenes, map,
   timeline, date check) and the date "SATURDAY 28 NOVEMBER 2026" is prominent.

## Do NOT
- Do not fetch anything from the network. Do not copy files from other repos or the kit
  starter (write everything above fresh). Do not use web fonts. Do not put any text in
  the image that is not in CONTENT.md (except labels like "MAP", "TIMELINE", region tags
  and the footer strip). Do not invent numbers.
