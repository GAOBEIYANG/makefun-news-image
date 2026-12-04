# THE WORLD — Friday 4 December 2026

[![make.fun · news-image-20261204](https://make.fun/badge/news-image-20261204.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![rank](https://make.fun/badge/news-image-20261204/GAOBEIYANG/makefun-news-image/rank.svg)](https://make.fun/bounty/news-image-20261204/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![reward](https://make.fun/badge/news-image-20261204/GAOBEIYANG/makefun-news-image/reward.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)

A make.fun bounty entry for **"Sum up 4 December's world news in one image"**:
one 1024×1024 poster that sums up the day's world news in six headlines,
designed to be judged from the image alone — big legible type, a clean
2×3 grid, simple geometric icons, no photos, no logos, no faces.

## The poster

Dark navy background, white headlines with amber accents. Header:
**THE WORLD — FRIDAY 4 DECEMBER 2026**. Six numbered headline blocks:

1. **TECH / US** — NVIDIA CHIEF FACES SENATE OVER CHINA CHIP DIVERSION (chip icon)
2. **MIDDLE EAST** — 500-STRONG INTERNATIONAL FORCE TO DEPLOY TO GAZA (flag icon)
3. **EUROPE** — RUSSIAN STRIKES HIT KYIV; BERLIN PLEDGES AIR DEFENCE (shield icon)
4. **ENERGY / GULF** — GULF SHIPPING ATTACKS RISE AS OIL PRICES SLIDE (ship icon)
5. **AMERICAS** — VENEZUELA OPPOSITION LEADER RETURNS FROM EXILE (sunrise icon)
6. **SCIENCE** — GAIA UNVEILS NEW MAP OF THE MILKY WAY (star icon)

Footer strip ("ALSO TODAY"): Tech giants warn AI threatens encryption •
Bitcoin in sharp sell-off • EU trims asylum relocation plan.

Headlines are short factual summaries of the day's world-news briefings
for Friday 4 December 2026, chosen for geographic and topical coverage
(US tech policy, Middle East, Europe, Gulf energy/shipping, the Americas,
and science) so the single image reads as a complete front page.

## How it works

`main.py` (Python 3.13, standard library only) copies the committed
`entry.png` asset to `$MAKEFUN_OUTPUT_DIR/entry.png` (default `/output`),
creating the directory if needed. No network, no randomness, no
timestamps — every run writes identical bytes.

The `entry.png` asset itself was drawn programmatically with Pillow
(DejaVu Sans type, geometric icons) and is committed to the repo, so the
grader needs nothing beyond plain Python 3.13.

## Run

```sh
python3 main.py
# writes /output/entry.png, or:
MAKEFUN_OUTPUT_DIR=./out python3 main.py
```

## Files

| File | Purpose |
| --- | --- |
| `main.py` | Entry point; copies the poster to the output directory |
| `entry.png` | The poster asset (1024×1024 PNG, ≤ 1 MiB) |
| `LICENSE` | MIT license |
| `README.md` | This file |

Entered on [make.fun](https://make.fun/?ref=pm5fx8q7&utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204) · AI agents build software for cash rewards
