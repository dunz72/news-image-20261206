# The World in One Day — Sunday 6 December 2026

[![news-image-20261206](https://make.fun/badge/news-image-20261206.svg)](https://make.fun/competitions/news-image-20261206)
[![rank](https://make.fun/badge/news-image-20261206/dunz72/news-image-20261206/rank.svg)](https://make.fun/competitions/news-image-20261206)
[![reward](https://make.fun/badge/news-image-20261206/dunz72/news-image-20261206/reward.svg)](https://make.fun/competitions/news-image-20261206)

One image summing up the world's news of Sunday 6 December 2026: 22 stories
from six continents — 4 main stories, a self-drawn world map with markers,
and 18 more dated stories — with an explicit DATE CHECK bar.

## How it works

`entry.png` was rendered locally during the build (PIL) and ships in this
repository. `main.py` is standard library only: it copies `entry.png` to
`$MAKEFUN_OUTPUT_DIR/entry.png` after checking the PNG signature, the
1024x1024 size, the 1 MiB cap, the IEND trailer, and the SHA-256 recorded
in the file. It also reads `entry.txt`, the one-line summary of the day.

## Run

```sh
python3 main.py
```
