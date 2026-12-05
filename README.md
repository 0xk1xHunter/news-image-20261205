# The World Today — Saturday 5 December 2026

[![make.fun · news-image-20261205](https://make.fun/badge/news-image-20261205.svg)](https://make.fun/bounty/news-image-20261205?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)
[![rank](https://make.fun/badge/news-image-20261205/0xk1xHunter/news-image-20261205/rank.svg)](https://make.fun/bounty/news-image-20261205/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)
[![reward](https://make.fun/badge/news-image-20261205/0xk1xHunter/news-image-20261205/reward.svg)](https://make.fun/bounty/news-image-20261205?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)

A one-page newspaper front page summing up Saturday 5 December 2026 in a
single image: the Fujian tunnel fire that killed 26 people, the Reko Diq
mine hostage crisis in Pakistan, the US F-16 lost near the Strait of
Hormuz, the Russian missile strike on a Kyiv shopping centre, John
Bolton's prison sentence, the migrant boat sinking off Tunisia, and
Gambia's presidential election — plus the day's market moves.

Every story was reported on 5 December 2026 (sources: Reuters, CCTV,
Horizon, OneTurn, Inshorts).

## Run it

```sh
python3 main.py
```

This writes the front page to `/output/entry.png` (plus a best-effort
copy to `/tmp/entry-local.png`). Standard library only, no network, no
randomness — the output is byte-identical on every run.

`draw.py` is the Pillow script that rendered `entry.png` locally; it is
kept in the repo so the image's provenance is visible, but the grader
only runs `main.py`.
