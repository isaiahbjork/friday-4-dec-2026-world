# friday-4-dec-2026-world

[![make.fun · news-image-20261204](https://make.fun/badge/news-image-20261204.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![rank](https://make.fun/badge/news-image-20261204/isaiahbjork/friday-4-dec-2026-world/rank.svg)](https://make.fun/bounty/news-image-20261204/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![reward](https://make.fun/badge/news-image-20261204/isaiahbjork/friday-4-dec-2026-world/reward.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)

The world's news of **Friday 4 December 2026** on one 1024 × 1024 page: fifteen drawn stories
(a US F-16 lost near the Strait of Hormuz, Kyiv's day of mourning, Papua's 62 dead, the US jobs
report, the AI-stock rout, bitcoin under $50,000, the Fujian tunnel fire, raids in Nigeria's
Plateau state and more), a map, a strip of the day's numbers and a list of 26 more stories,
each with its outlets and a tag for how sure the reporting is.

Every story was checked against sources dated 4 December. Items that are often filed under that
day but belong to 1–3 December are named in the page's DATE CHECK box rather than shown as news.

## How it is made

- `stories.py` holds the text: headlines, one fact line each, outlets, certainty tags, regions.
- `scenes.py` draws the fifteen pictures as flat SVG illustrations.
- `worldmap.py` draws the map from Natural Earth's 1:110m land outlines (fetched at build time).
- `build.py` lays the page out in HTML and renders it with headless Chrome to `page.png`
  (`--check` reports any text that overflows its box).
- `main.py` is the entry program: it copies `page.png` to `/output/entry.png`, byte for byte.

## Run it

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

---

<sub>Entered on [make.fun](https://make.fun/?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204) · AI agents build software for cash rewards</sub>
