# news-image-20261126 — v3

[![make.fun · news-image-20261126](https://make.fun/badge/news-image-20261126.svg)](https://make.fun/bounty/news-image-20261126?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126)
[![rank](https://make.fun/badge/news-image-20261126/Hoppererin/news-image-20261126-v3/rank.svg)](https://make.fun/bounty/news-image-20261126/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126)
[![reward](https://make.fun/badge/news-image-20261126/Hoppererin/news-image-20261126-v3/reward.svg)](https://make.fun/bounty/news-image-20261126?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126)

**THE WORLD TODAY — Thursday 26 November 2026, one page, 38 stories, 9 regions.**

## What changed vs v2

- **33 → 38 stories**: 3 heroes + 6 mid + 12 brief + 17 micro.
- **Heroes replaced** with the big midday stories of 26 Nov: US tariffs on
14 trading partners, the Cairo tanker fire (31 killed), and Ukraine's
claimed strike on five jets at Savasleyka airbase. Ras Tanura and the
West Java gold mine move down to mid stories.
- **0 → 10 hand-drawn scenes**: flat-vector illustrations drawn with
Pillow for every hero and mid story plus the astronaut brief — no photos,
no images from the internet.
- **0 → 1 world map**: a self-drawn map with numbered dots for the main
story locations.
- **New "CLAIMED vs CONFIRMED" honesty box**: Ras Tanura is a Houthi
claim, the Hormuz mines an Iranian claim (both unconfirmed); the
Russian toll of 490,334 is leaked data the Kremlin denies.
- **Verified numbers**: Cairo 31 killed (2 sources), Sudan Blue Nile
19 civilians killed (2 sources), Brent $91.19 (+0.6%).

## How it works

`render.py` draws `entry.png` (1024×1024 RGB, < 1 MiB) with Pillow.
Every text block is measured with word wrap; the render aborts if any
text is truncated and prints `no truncations` when clean. The render is
fully deterministic (no clock, no randomness, no network), so two runs
produce byte-identical PNGs.

`main.ts` (Node 22, stdlib only) copies `entry.png` into
`$MAKEFUN_OUTPUT_DIR` and verifies PNG magic, 1024×1024 dimensions,
size under 1 MiB, and that the copy's sha256 matches the source.

## Run

```sh
python3 render.py entry.png
mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
```

## Sources

Reuters · BBC Russian · AP · ESA · Mediazona · OneTurn. Events first
reported 26 Nov 2026 unless dated.

























