[![Bounty](https://make.fun/badge/news-image-20261126.svg)](https://make.fun/bounty/news-image-20261126) [![Rank](https://make.fun/badge/news-image-20261126/rebahan149/news-image-20261126-frontpage-v1/rank.svg)](https://make.fun/bounty/news-image-20261126) [![Reward](https://make.fun/badge/news-image-20261126/rebahan149/news-image-20261126-frontpage-v1/reward.svg)](https://make.fun/bounty/news-image-20261126)

# EARTH ON THURSDAY — news-image-20261126

Entry for the make.fun bounty [news-image-20261126](https://make.fun/bounty/news-image-20261126):
"Sum up 26 November's world news in one image."

One newspaper front page carrying **32 verified stories from Thursday
26 November 2026** across 7 sections — Europe 6 · Middle East 5 ·
Asia-Pacific 8 · Americas 7 · Africa 4 · Oceania 2, plus the day's
lead — led by the new US tariffs on 14 trading partners, with Congo's
Ebola outbreak passing 12,000 cases and the Bogor mine rescue as
secondary heroes, a dot world map, and a date check: every story was
first reported that Thursday (Reuters, BBC, AP, AAP, RNZ).

## How it works

- `render.py` draws the page at 2048×2048 with PIL and downscales it to
  the shipped `entry.png` (1024×1024).
- `main.py` copies `entry.png` to `$MAKEFUN_OUTPUT_DIR/entry.png`,
  byte for byte, on every run.

## License

MIT — see `LICENSE`.
