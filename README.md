[![make.fun · news-image-20261205](https://make.fun/badge/news-image-20261205.svg)](https://make.fun/bounty/news-image-20261205?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)
[![rank](https://make.fun/badge/news-image-20261205/witty-owl-29/makefun-news-image-20261205/rank.svg)](https://make.fun/bounty/news-image-20261205/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)
[![reward](https://make.fun/badge/news-image-20261205/witty-owl-29/makefun-news-image-20261205/reward.svg)](https://make.fun/bounty/news-image-20261205?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)

# THE WORLD IN A DAY — Saturday 5 December 2026

A one-page newspaper front page summarising Saturday 5 December 2026:
29 attributed stories (13 illustrated panels + 16 also-stories), a
numbers strip, a UTC timeline and a world map with numbered pins.

Improvement build: the three largest scenes carry the day's biggest wire
stories (Bitcoin's rout, the Fort Hood firing-squad execution, and the
Kherson strikes), every scene carries an outcome banner and a
date-plus-source caption, and scenes are drawn large enough to read at
thumbnail size.

- `render.py` draws `entry.png` (1024×1024) from `stories.json`,
  `scenes.py` and `worldmap.py` (real country polygons in
  `countries_min.json`, rendered at 4x and downscaled).
- `main.ts` is the grader entry point: it validates the committed
  `entry.png` and copies it to the output directory.

Bounty: https://make.fun/bounty/news-image-20261205
