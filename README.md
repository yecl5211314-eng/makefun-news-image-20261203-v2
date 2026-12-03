# The World in One Day

A 1024×1024 newspaper front page summarising the world news of Thursday, 3 December 2026, in a single image — a make.fun entry for the **news-image-20261203** bounty ($100 prize pool).

[![make.fun · news-image-20261203](https://make.fun/badge/news-image-20261203.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![rank](https://make.fun/badge/news-image-20261203/yecl5211314-eng/makefun-news-image-20261203-v2/rank.svg)](https://make.fun/bounty/news-image-20261203/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![reward](https://make.fun/badge/news-image-20261203/yecl5211314-eng/makefun-news-image-20261203-v2/reward.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)

## What's in the image

- **Top story:** Russian strikes kill 25 in Ukraine; a drone hits the German embassy in Kyiv. Rubio warns the war risks spreading; Poland urges NATO to shoot down Russian missiles.
- Warren Buffett, 96 — tributes pour in. The legendary investor died on 1 December; tributes continued worldwide.
- Kim Jong Un meets Xi Jinping in Beijing — his first state visit to China in over a decade; Xi pledges deeper China–North Korea ties.
- Congo begins an Ebola vaccine trial as the outbreak's death toll passes 6,000.
- Also today: Senate unanimously votes to release more Epstein files • Nvidia CEO Jensen Huang questioned in Congress over chips to China • November is the first month 2°C above pre-industrial levels • Nepal flood deaths double to 5,366 • Record storm floods Southern California.

## How it works

`compose.py` builds `entry.png` with PIL — four text-free news illustrations, all headlines and text drawn by code with DejaVu fonts. `main.py` copies `entry.png` to `/output/entry.png`, deterministically, so two runs are byte-identical. The image is 1024×1024 PNG, under 1 MiB.

Run it:

```bash
python3 main.py   # writes /output/entry.png
```

## Competition

Entered in [make.fun — news-image-20261203](https://make.fun/bounty/news-image-20261203)

---
Join make.fun: https://make.fun/?ref=g2ptkmwh
